"""EXP-002 D. Python orchestrates SQLite, validates, times and exports."""

import argparse
from contextlib import closing
import csv
import hashlib
import json
import math
from pathlib import Path
import platform
import re
import sqlite3
import statistics
import time

from reference import Reference

HERE = Path(__file__).resolve().parent
BASELINE = "f98c6657f4e39ea37b47d145fe2b51b1831551e0"
SEQUENCES = ("ABC", "ABA")
ROUNDS = 128
CHECKPOINTS = (1, 2, 4, 8, 16, 32, 64, 128)
TOL = 1e-12
WARMUP = 5
REPEATS = 21
FROZEN = ("token_embedding", "position_embedding", "weight", "bias",
          "norm_parameter", "block_parameter")
ATTENTION_FIELDS = ("dot", "score", "numerator", "weight")
PAIRS = {(q, k) for q in range(3) for k in range(q + 1)}
FEEDBACK = """
DELETE FROM temp.embedded;
INSERT INTO temp.embedded SELECT pos, feature, value FROM temp.block_output
ORDER BY pos, feature;
"""


def digest(content):
    return hashlib.sha256(content).hexdigest()


def snapshot(db):
    return {name: list(db.execute(f"SELECT * FROM {name} ORDER BY 1, 2"))
            for name in FROZEN}


def freeze(action, first, second, database, source):
    if action in (sqlite3.SQLITE_INSERT, sqlite3.SQLITE_UPDATE, sqlite3.SQLITE_DELETE,
                  sqlite3.SQLITE_DROP_TABLE) and first in FROZEN:
        return sqlite3.SQLITE_DENY
    if action == sqlite3.SQLITE_ALTER_TABLE and second in FROZEN:
        return sqlite3.SQLITE_DENY
    return sqlite3.SQLITE_OK


def cells(rows):
    return {(i, j): value for i, row in enumerate(rows) for j, value in enumerate(row)}


def read_stage(db, stage):
    if stage in ("q", "k", "v"):
        cursor = db.execute("SELECT pos, feature, value FROM qkv WHERE layer=?", (stage,))
    elif stage in ATTENTION_FIELDS:
        cursor = db.execute(f"SELECT query_pos, key_pos, {stage} FROM attention")
    else:
        cursor = db.execute(f"SELECT pos, feature, value FROM {stage}")
    rows = cursor.fetchall()
    result = {(i, j): value for i, j, value in rows}
    if len(result) != len(rows) or any(v is None or not math.isfinite(v) for v in result.values()):
        raise AssertionError(f"{stage} has duplicate coordinates or nonfinite cells")
    return result


def error(actual, expected):
    if actual.keys() != expected.keys():
        raise AssertionError(f"Unexpected coordinates: {actual.keys() ^ expected.keys()}")
    return max(abs(actual[key] - expected[key]) for key in actual)


def begin(db, sequence, embed_sql):
    db.execute("UPDATE input_token SET token=? WHERE pos=2", (sequence[-1],))
    db.executescript("DROP TABLE IF EXISTS temp.embedded;\n" + embed_sql)


def capture(db, fixture, original, embed_sql, forward_sql):
    before = snapshot(db)
    reference = Reference(db)
    db.set_authorizer(freeze)
    trajectories = {}
    checks = []
    baseline_errors = {}
    for sequence in SEQUENCES:
        begin(db, sequence, embed_sql)
        dense = reference.initial(sequence)
        initial = read_stage(db, "embedded")
        checks.append((sequence, 0, "reference", "embedded", error(initial, cells(dense))))
        states, attentions = [initial], {}
        with closing(sqlite3.connect(":memory:", isolation_level=None)) as baseline:
            baseline.executescript(fixture)
            baseline.execute("UPDATE input_token SET token=? WHERE pos=2", (sequence[-1],))
            baseline.executescript(original)
            first_round = {stage: read_stage(baseline, stage) for stage in reference.block(dense)}

        for depth in range(1, ROUNDS + 1):
            db.executescript(forward_sql)
            expected = reference.block(dense)
            dense = expected["block_output"]
            actual = {stage: read_stage(db, stage) for stage in expected}
            for stage in expected:
                checks.append((sequence, depth, "reference", stage,
                               error(actual[stage], cells(expected[stage]))))
            if depth == 1:
                baseline_errors[sequence] = max(error(actual[k], first_round[k]) for k in actual)
                checks.extend((sequence, depth, "chapter1_sql", stage,
                               error(actual[stage], first_round[stage])) for stage in actual)

            if actual["weight"].keys() != PAIRS:
                raise AssertionError(f"{sequence} round {depth}: causal mask failed")
            for query in range(3):
                row = [actual["weight"][query, key] for key in range(query + 1)]
                if any(weight < 0 or weight > 1 for weight in row):
                    raise AssertionError(f"{sequence} round {depth}: invalid attention weight")
                checks.append((sequence, depth, "attention_row_sum", query,
                               abs(math.fsum(row) - 1.0)))
            if snapshot(db) != before:
                raise AssertionError(f"{sequence} round {depth}: fixture changed")

            states.append(actual["block_output"])
            attentions[depth] = {field: actual[field] for field in ATTENTION_FIELDS}
            db.executescript(FEEDBACK)
            if read_stage(db, "embedded") != states[-1]:
                raise AssertionError(f"{sequence} round {depth}: feedback changed the state")
        trajectories[sequence] = (states, attentions)

    abc, aba = trajectories["ABC"], trajectories["ABA"]
    for depth in range(ROUNDS + 1):
        prefix = [{(p, f): v for (p, f), v in states[depth].items() if p < 2}
                  for states, _ in (abc, aba)]
        checks.append(("ABC/ABA", depth, "prefix_state", "state", error(*prefix)))
        if depth:
            for field in ATTENTION_FIELDS:
                prefix = [{(q, k): v for (q, k), v in attention[depth][field].items() if q < 2}
                          for _, attention in (abc, aba)]
                checks.append(("ABC/ABA", depth, "prefix_attention", field, error(*prefix)))

    info = {
        "protected_table_rows": {k: len(v) for k, v in before.items()},
        "fixture_snapshot_before_sha256": digest(json.dumps(before, sort_keys=True).encode()),
        "max_first_round_error_by_sequence": baseline_errors,
        "validation_tolerance": TOL,
    }
    return trajectories, checks, info


def benchmark(db, embed_sql, forward_sql):
    samples = []
    for trial in range(WARMUP + REPEATS):
        order = SEQUENCES if trial % 2 == 0 else SEQUENCES[::-1]
        for position, sequence in enumerate(order, 1):
            begin(db, sequence, embed_sql)
            marks = []
            start = time.perf_counter_ns()
            for depth in range(1, ROUNDS + 1):
                db.executescript(forward_sql)
                db.executescript(FEEDBACK)
                if depth in CHECKPOINTS:
                    marks.append(time.perf_counter_ns())
            samples.extend((trial + 1, int(trial < WARMUP), position, sequence, depth, end - start)
                           for depth, end in zip(CHECKPOINTS, marks))
    budget = {(seq, depth): [] for seq in SEQUENCES for depth in CHECKPOINTS}
    for _, warmup, _, sequence, depth, elapsed in samples:
        if not warmup:
            budget[sequence, depth].append(elapsed)
    return samples, {key: statistics.median(values) for key, values in budget.items()}


def export(out, traces, checks, info, samples, budget):
    def write(name, columns, rows):
        with (out / name).open("w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file, lineterminator="\n")
            writer.writerow(columns)
            writer.writerows(rows)

    write("states.csv", ("sequence", "round", "position", "token", "h0", "h1", "h2", "h3"),
          ((seq, depth, pos, seq[pos], *(state[pos, f] for f in range(4)))
           for seq, (states, _) in traces.items() for depth, state in enumerate(states)
           for pos in range(3)))
    write("attention.csv", ("sequence", "round", "query_pos", "key_pos", "query_token",
                            "key_token", "allowed", *ATTENTION_FIELDS),
          ((seq, depth, q, k, seq[q], seq[k], int((q, k) in PAIRS),
            *(fields[field].get((q, k), 0.0 if field == "weight" else None)
              for field in ATTENTION_FIELDS))
           for seq, (_, attention) in traces.items() for depth, fields in attention.items()
           for q in range(3) for k in range(3)))
    write("validation.csv", ("sequence", "round", "check", "stage_or_query", "max_abs_error"),
          checks)
    write("timing_samples.csv", ("trial", "warmup", "order_in_trial", "sequence", "round",
                                 "cumulative_ns"), samples)

    def lag(seq, depth, step):
        states = traces[seq][0]
        return error(states[depth], states[depth - step]) if depth >= step else None

    def tail_round(values, threshold):
        for index, value in reversed(list(enumerate(values))):
            if value is not None and value > threshold:
                return index + 1 if index < ROUNDS else None
        return next(index for index, value in enumerate(values) if value is not None)

    metrics = []
    for depth in range(ROUNDS + 1):
        last = [{f: state for (p, f), state in traces[seq][0][depth].items() if p == 2}
                for seq in SEQUENCES]
        metrics.append((depth, *(lag(seq, depth, 1) for seq in SEQUENCES),
                        *(lag(seq, depth, 2) for seq in SEQUENCES), error(*last),
                        *(traces[seq][1][depth]["weight"][2, key] if depth else None
                          for seq in SEQUENCES for key in range(3))))
    columns = ("round", "abc_lag1", "aba_lag1", "abc_lag2", "aba_lag2", "last_input_gap",
               "abc_w0", "abc_w1", "abc_w2", "aba_w0", "aba_w1", "aba_w2")
    write("round_metrics.csv", columns, metrics)
    write("checkpoints.csv", (*columns, "abc_median_cumulative_ns", "aba_median_cumulative_ns"),
          ((*metrics[depth], *(budget[seq, depth] for seq in SEQUENCES))
           for depth in CHECKPOINTS))
    info["max_error_by_check"] = {
        key: max(value for _, _, check, _, value in checks if check == key)
        for key in sorted({row[2] for row in checks})
    }
    info["odd_even_lag_max"] = {
        f"{seq.lower()}_lag{step}": {
            parity: max(lag(seq, depth, step) for depth in range(step, ROUNDS + 1)
                        if depth % 2 == rem)
            for parity, rem in (("odd", 1), ("even", 0))
        } for seq in SEQUENCES for step in (1, 2)
    }
    info["first_round_staying_at_or_below_through_128"] = {
        f"{seq.lower()}_lag{step}": {
            str(threshold): tail_round([lag(seq, d, step) for d in range(ROUNDS + 1)], threshold)
            for threshold in (1e-8, TOL, 0.0)
        } for seq in SEQUENCES for step in (1, 2)
    }
    (out / "run.json").write_text(json.dumps(info, indent=2, ensure_ascii=False) + "\n",
                                 encoding="utf-8")
    print(json.dumps(info, indent=2, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline-dir", type=Path, default=HERE.parent.parent / "01-i-only-looked-once")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    fixture_path, block_path = (args.baseline_dir / name for name in ("fixture.sql", "block.sql"))
    fixture, original = (path.read_text(encoding="utf-8") for path in (fixture_path, block_path))
    embed_sql, core_sql = original.split("CREATE TEMP TABLE qkv AS", 1)
    core_sql = "CREATE TEMP TABLE qkv AS" + core_sql
    stage_tables = re.findall(r"^CREATE TEMP TABLE (\w+) AS", core_sql, re.MULTILINE)
    forward_sql = "\n".join(f"DROP TABLE IF EXISTS temp.{name};" for name in reversed(stage_tables))
    forward_sql += "\n" + core_sql
    args.out.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(":memory:", isolation_level=None)) as db:
        db.execute("SELECT exp(0), sqrt(4)").fetchone()
        db.executescript(fixture)
        traces, checks, info = capture(db, fixture, original, embed_sql, forward_sql)
        samples, budget = benchmark(db, embed_sql, forward_sql)
        info["fixture_snapshot_after_sha256"] = digest(json.dumps(snapshot(db), sort_keys=True).encode())
    info.update(
        baseline_commit=BASELINE,
        baseline_file_sha256={path.name: digest(path.read_bytes()) for path in (fixture_path, block_path)},
        python=platform.python_version(), sqlite=sqlite3.sqlite_version, platform=platform.platform(),
        binary64_mantissa_bits=53, ulp_at_one=math.ulp(1.0), clock="perf_counter_ns",
        benchmark_warmups=WARMUP, benchmark_repeats=REPEATS,
    )
    export(args.out, traces, checks, info, samples, budget)
    if (max(info["max_error_by_check"].values()) > TOL or
            info["fixture_snapshot_before_sha256"] != info["fixture_snapshot_after_sha256"]):
        raise SystemExit("Validation failed. See evidence.")


if __name__ == "__main__":
    main()
