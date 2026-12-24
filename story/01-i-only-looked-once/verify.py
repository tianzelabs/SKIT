"""Run the SQL block and compare each relation with a dense Python reference."""

import math
from pathlib import Path
import platform
import sqlite3

HERE = Path(__file__).resolve().parent
TOL = 1e-12


def reference(db):
    """Read only inputs and parameters, then compute in dense positional order."""
    tokens = [token for (token,) in db.execute(
        "SELECT token FROM input_token ORDER BY pos"
    )]
    embeddings = {(token, i): v for token, i, v in db.execute(
        "SELECT * FROM token_embedding"
    )}
    positions = {(pos, i): v for pos, i, v in db.execute(
        "SELECT * FROM position_embedding"
    )}
    weights = {(layer, i, j): v for layer, i, j, v in db.execute(
        "SELECT * FROM weight"
    )}
    biases = {(layer, i): v for layer, i, v in db.execute("SELECT * FROM bias")}
    gains = {(stage, i): (g, b) for stage, i, g, b in db.execute(
        "SELECT * FROM norm_parameter"
    )}
    width, epsilon = db.execute("SELECT * FROM block_parameter").fetchone()

    def linear(rows, layer, out_features):
        return [
            [
                math.fsum(v * weights.get((layer, i, j), 0.0) for i, v in enumerate(row))
                + biases.get((layer, j), 0.0)
                for j in range(out_features)
            ]
            for row in rows
        ]

    def add(left, right):
        return [[a + b for a, b in zip(x, y)] for x, y in zip(left, right)]

    def normalize(rows, stage):
        normalized = []
        for row in rows:
            mean = math.fsum(row) / len(row)
            variance = math.fsum((v - mean) ** 2 for v in row) / len(row)
            standardized = [(v - mean) / math.sqrt(variance + epsilon) for v in row]
            normalized.append([
                v * gains[stage, i][0] + gains[stage, i][1]
                for i, v in enumerate(standardized)
            ])
        return normalized

    x = [[embeddings[token, i] + positions[pos, i] for i in range(width)]
         for pos, token in enumerate(tokens)]
    q, k, v = (linear(x, layer, width) for layer in ("q", "k", "v"))
    dots = [[math.fsum(a * b for a, b in zip(query, key)) for key in k[:pos + 1]]
            for pos, query in enumerate(q)]
    scores = [[dot / math.sqrt(width) for dot in row] for row in dots]
    numerators = [[math.exp(s - max(row)) for s in row] for row in scores]
    attention = [[n / math.fsum(row) for n in row] for row in numerators]
    context = [[math.fsum(w * v[j][i] for j, w in enumerate(row))
                for i in range(width)] for row in attention]

    projected = linear(context, "o", width)
    residual1 = add(x, projected)
    norm1 = normalize(residual1, 1)
    ff_up = linear(norm1, "up", 5)
    ff_relu = [[max(0.0, value) for value in row] for row in ff_up]
    ff_down = linear(ff_relu, "down", width)
    residual2 = add(norm1, ff_down)
    return {
        "embedded": x, "q": q, "k": k, "v": v,
        "dot": dots, "score": scores, "numerator": numerators, "weight": attention,
        "context": context, "projected": projected, "residual1": residual1,
        "norm1": norm1, "ff_up": ff_up, "ff_relu": ff_relu, "ff_down": ff_down,
        "residual2": residual2, "block_output": normalize(residual2, 2),
    }


def sql_rows(db, stage):
    if stage in ("q", "k", "v"):
        return db.execute("SELECT pos, feature, value FROM qkv WHERE layer = ?", (stage,))
    if stage in ("dot", "score", "numerator", "weight"):
        return db.execute(f"SELECT query_pos, key_pos, {stage} FROM attention")
    return db.execute(f"SELECT pos, feature, value FROM {stage}")


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def largest_error(actual, expected):
    return max(abs(a - b) for a, b in zip(actual, expected))


def run(last):
    with sqlite3.connect(":memory:") as db:
        try:
            db.execute("SELECT exp(0), sqrt(4)").fetchone()
        except sqlite3.OperationalError as exc:
            raise SystemExit("SQLite must provide built-in exp() and sqrt().") from exc
        db.executescript((HERE / "fixture.sql").read_text(encoding="utf-8"))
        if last == "A":
            db.execute("UPDATE input_token SET token = ? WHERE pos = 2", (last,))
        expected = reference(db)
        db.executescript((HERE / "block.sql").read_text(encoding="utf-8"))
        print(f"\nA B {last}: stage | row lengths | max absolute error")
        for stage, dense in expected.items():
            cells = {(i, j): v for i, row in enumerate(dense) for j, v in enumerate(row)}
            rows = list(sql_rows(db, stage))
            actual = {(i, j): v for i, j, v in rows}
            require(len(rows) == len(actual) and actual.keys() == cells.keys(),
                    f"{stage}: wrong coordinates or duplicate cells")
            require(all(v is not None and math.isfinite(v) for v in actual.values()),
                    f"{stage}: nonfinite cell")
            error = largest_error([actual[key] for key in cells], list(cells.values()))
            require(error <= TOL, f"{stage}: max absolute error {error}")
            print(f"{stage:12} {','.join(str(len(row)) for row in dense):5} {error:.3g}")

        pairs = set(db.execute("SELECT query_pos, key_pos FROM attention"))
        require(pairs == {(0, 0), (1, 0), (1, 1), (2, 0), (2, 1), (2, 2)}, "causal mask")
        row_sums = [total for _, total in db.execute(
            "SELECT query_pos, SUM(weight) FROM attention GROUP BY query_pos ORDER BY query_pos"
        )]
        require(largest_error(row_sums, [1.0] * 3) <= TOL, "attention row sums")
        print("attention row sums:", row_sums)

        if last == "C":
            # Use the exact expressions in the chapter's handwritten example.
            a = 1 / (1 + math.exp(-0.5))
            b = 1 - a
            row = list(db.execute(
                "SELECT key_pos, dot, score, weight FROM attention "
                "WHERE query_pos = 1 ORDER BY key_pos"
            ))
            mixed = [v for (v,) in db.execute(
                "SELECT value FROM context WHERE pos = 1 ORDER BY feature"
            )]
            require(row[0][:3] == (0, 3.0, 1.5) and row[1][:3] == (1, 2.0, 1.0),
                    "worked example scores")
            require(largest_error([row[0][3], row[1][3]], [a, b]) <= TOL,
                    "worked example weights")
            require(largest_error(mixed, [a, 2 * b, a, b - a]) <= TOL,
                    "worked example weighted sum")
            print("position 1 (key, dot, score, weight):", row)
            print("position 1 weighted sum:", mixed)

        output = [v for (v,) in db.execute(
            "SELECT value FROM block_output ORDER BY pos, feature"
        )]
        for pos in range(3):
            print(f"output[{pos}]:", output[pos * 4:(pos + 1) * 4])
        return output


def main():
    print(f"Python {platform.python_version()}, SQLite {sqlite3.sqlite_version}, "
          f"{platform.system()} {platform.machine()}")
    original = run("C")
    changed = run("A")
    prefix_error = largest_error(original[:8], changed[:8])
    last_change = largest_error(original[8:], changed[8:])
    require(prefix_error <= TOL, f"prefix changed: {prefix_error}")
    require(last_change > 1e-6, f"last output barely changed: {last_change}")
    print(f"\nPrefix max absolute change: {prefix_error:.3g}")
    print(f"Last output max absolute change: {last_change:.12g}")
    print("All checks passed.")


if __name__ == "__main__":
    main()
