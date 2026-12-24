# SKIT EXP-002 Group D

[中文](README.md) · [Episode Two](../README.md)

Apply the single-head, four-dimensional causal Transformer block from Episode One 128 times in SQLite. ABC and ABA share the same frozen parameters. Add the token and position embeddings to make H₀, then feed the entire block output into the next round. The baseline uses [Episode One’s unmodified fixture](../../01-i-only-looked-once/fixture.sql) and [SQL block](../../01-i-only-looked-once/block.sql) from `f98c6657f4e39ea37b47d145fe2b51b1831551e0`. The [pre-run protocol](protocol.md) gives the prediction and checks.

## Reproduce

From the repository root, use Python 3.9 or later with a linked SQLite library that provides `exp` and `sqrt`. Choose a fresh directory for the output.

```sh
PYTHONDONTWRITEBYTECODE=1 python3 story/02-let-me-think-again/experiment/run.py --out /tmp/skit-exp002-reproduction
```

The runner compares round one with the original Episode One SQL and every recurrent round with a separately rolled dense Python reference. It checks all intermediate stages, the legal causal key pairs, attention row sums, the unchanged first two positions across inputs, and the frozen fixture. Use `--baseline-dir` to point to a different directory containing the Episode One fixture and block.

## Recorded results

| Comparison, maximum absolute component difference | First round within 1e-8 through round 128 | First round within 1e-12 through round 128 |
| --- | ---: | ---: |
| Full state versus one round earlier, both inputs | 79 | 123 |
| Full state versus two rounds earlier, both inputs | 83 | 127 |
| ABC versus ABA at the last position in the same round | 18 | 25 |

The last-position difference is approximately 0.26005 at round one. It first reads as zero at round 34 in the archived SQLite run and stays zero through round 128. Both full states keep changing through round 128. The largest error against the Python reference is 4.44e-15 across the checked stages. The output itself differs by at most 8.88e-16 and the one-round comparison to Episode One SQL is exact in this run.

The archived run used binary64 on macOS arm64 with Python 3.14.3 and SQLite 3.50.4. Equality here is between stored numbers. The round of first equality can vary with platform and evaluation order. The test covers two inputs and a finite window. It measures numerical trajectories and elapsed computation. Reading out cards, training, task scores, and mathematical convergence lie outside this protocol.

The recorded median cumulative elapsed times at round 128 were 88.63 ms for ABC and 87.79 ms for ABA, with five warmups and 21 measured trials per input in alternating order. This includes the Python loop, SQLite calls, temporary-stage work, the block computation and state writeback. H₀ initialization, reference checks and export were outside the timed interval. Treat these numbers as measurements of the archived implementation and environment.

## Evidence

| File | Contents |
| --- | --- |
| [states.csv](evidence/states.csv) | State vectors for both deals, three positions, and rounds 0–128. |
| [attention.csv](evidence/attention.csv) | Attention by query and key position at each round, including masked positions. |
| [round_metrics.csv](evidence/round_metrics.csv) | Every round’s lag differences and same-round last-position gap. |
| [checkpoints.csv](evidence/checkpoints.csv) | Eight checkpoint summaries with elapsed time medians. |
| [validation.csv](evidence/validation.csv) | Per-stage comparisons and checks. |
| [timing_samples.csv](evidence/timing_samples.csv) | Cumulative nanoseconds per sample, including warmups and run order. |
| [run.json](evidence/run.json) | Runtime versions, fixture hashes, verification errors, and threshold rounds. |
