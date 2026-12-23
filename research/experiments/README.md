# Experiments

Start from a [research question](../QUESTIONS.md) and a testable [hypothesis](../HYPOTHESES.md). Agree on the baseline, protocol, and primary measure before gathering results. Preserve observations and record what the evidence leaves open.

- [EXP001 — A perceptron and its frozen baseline](EXP001-perceptron/README.md) preserves the reviewed fixture, learning rule, and evaluation protocol.
- [SQL-first perceptron](sql-perceptron/README.md) reuses the EXP001 fixture and records a relational training trace.
- [SQLite causal attention](sql-attention/README.md) checks a single-head forward pass, next-token readout, and one audited output-layer update.
- [Experiment template](TEMPLATE.md) for recording a substantial experiment.

## Run and test

From the repository root, use Python 3.9 or later with its standard-library SQLite module. The attention runner requires SQLite's built-in math functions. Use fresh database paths.

```sh
python3 -m unittest discover -s research/experiments/tests -v
out=$(mktemp -d)
python3 research/experiments/sql-attention/run.py "$out/attention.sqlite"
python3 research/experiments/sql-perceptron/run.py "$out/perceptron.sqlite"
python3 research/experiments/sql-perceptron/report.py "$out/perceptron.sqlite" "$out/index.html"
```

Open `index.html` to replay the training events and inspect SQL trace rows. See the [replay deployment guide](DEPLOY.md) for offline or hosted use. The [story catalog](../../story/en.md) links to the fixed chapter snapshots.
