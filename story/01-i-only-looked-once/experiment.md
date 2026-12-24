# Chapter 1 experiment · Transformer forward pass in SQLite

**Question.** Given the same inputs and fixed parameters, can SQLite reproduce every forward stage of a complete, single-head causal Transformer block?

**Prediction and baseline.** On `A B C` and `A B A`, a SQL forward pass will agree with a separate dense Python implementation using only the same fixture tables. The reference reads the fixture before the SQL forward pass and independently computes each stage with the standard library. The fixed fixture gives nonuniform attention at position 1, distinct values, and both active and inactive ReLU units.

**Evaluation.** Compare exact coordinate sets and finite scalar values at every listed stage for both sequences, with maximum absolute error ≤ 1e-12. Verify the allowed attention pairs `0 ≤ key ≤ query < 3` and each row's weight sum within 1e-12 of one. Replacing only the last symbol must leave both prefix outputs unchanged within 1e-12 and change the last output by more than 1e-6 in at least one component. Check the worked example against the SQL rows. A failed check rejects the prediction for this fixture.

**Reproduction.** From the repository root, run `cd story/01-i-only-looked-once` followed by `python3 verify.py`. Python uses its bundled SQLite library with built-in `exp` and `sqrt` (the `ENABLE_MATH_FUNCTIONS` build option). With a compatible standalone SQLite CLI, run `sqlite3 :memory: < inspect.sql` to see the worked attention row directly.

**Evidence.** [Observed values and errors](evidence.txt) are the verifier's stdout. [English chapter](README.md) · [中文第一话](zh.md).
