# Experiments

Start from a [research question](../research/QUESTIONS.md) and a testable [hypothesis](../research/HYPOTHESES.md). Agree on the baseline, protocol, and primary measure before gathering results. Preserve observations and record what the evidence leaves open.

- [EXP001 — A perceptron and its frozen baseline](EXP001-perceptron/README.md) preserves the reviewed fixture, learning rule, and evaluation protocol.
- [SQL-first perceptron](sql-perceptron/README.md) reuses the EXP001 fixture and records a relational training trace.
- [SQLite causal attention](sql-attention/README.md) checks a single-head forward pass, next-token readout, and one audited output-layer update.
- [Experiment template](TEMPLATE.md) for recording a substantial experiment.
