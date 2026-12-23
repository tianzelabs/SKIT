# SQL-first perceptron

This prototype asks whether a small learning loop can be expressed as inspectable relational data and SQL. It reuses the [EXP001 fixture and rules](../EXP001-perceptron/README.md). Python opens the database and sequences the steps. SQL scores, classifies, records, and applies each update. The implementation is original and follows the step-by-step teaching approach of [Karpathy's build-nanogpt](https://github.com/karpathy/build-nanogpt).

## Run and inspect

Use Python 3 with its standard-library SQLite module. From the repository root, choose a fresh directory for a fresh run.

```sh
db_dir=$(mktemp -d)
python3 research/experiments/sql-perceptron/run.py "$db_dir/skit.sqlite"
python3 research/experiments/sql-perceptron/run.py "$db_dir/skit.sqlite"
```

The command closes the writer and reopens the database read-only to report each held-out prediction, both correct counts, and the accuracy gap. The second command reports zero new training events. Use a new file to replay from zero.

## Grain and lineage

| Relation | Grain and key |
| --- | --- |
| `example` | One labeled input per ID. The split and position form a unique ordered slot. |
| `feature` and `example_feature` | One feature per name and one value per example ID and feature name. |
| `neuron` and `connection` | One neuron per condition ID with its bias, and one weight per neuron ID and feature name. |
| `training_event` | One presentation per neuron ID and training example ID. Stores pre-update score, prediction, bias and bias delta. |
| `connection_event` | One weight before the step and its delta per training event and feature name. Keys link it to the event and live connection. |

The [prediction view](schema.sql) joins features to weights by name, sums the products, adds the bias, and applies the zero threshold. The [runner](run.py) steps through the training split by position, scoring each condition against its current state. The insert trigger records the weight deltas and applies the weight and bias changes atomically with the training event. The pass takes a write lock before reading pending steps. The event key and the pending-step query prevent repeat training on the same database. For example, inspect the trace with this query in a SQLite client.

```sql
SELECT e.position, e.label, t.*, c.feature_name, c.weight_before, c.weight_delta
FROM training_event AS t
JOIN example AS e ON e.id = t.example_id
JOIN connection_event AS c USING (neuron_id, example_id)
ORDER BY e.position, t.neuron_id, c.feature_name;
```

## Observed result and limits

The update-enabled neuron got **4/4** correct and the frozen control **2/4**, a difference of **+50 percentage points**. Reopening and rerunning preserved all 8 training events and 16 weight trace rows. A fresh database reproduced the same logical contents. A forced error during the pass rolled back state and trace together.

This is one deterministic pass on a linearly separable fixture. The four holdout vectors are the corresponding training vectors scaled by two. The result measures enabling this update rule under these conditions. It leaves generalization to other inputs and any performance advantage of a database substrate open. The runner assumes the fixture and trace are edited only through the prototype and supports one pass per file.

## Offline replay and directional diagnostic

After running the prototype, export an English offline HTML report. The exporter evaluates the separate [directional diagnostic](DIAGNOSTIC.md) against an in-memory copy, leaving the working database intact. The report embeds the SQL rows it needs and opens locally in a browser.

```sh
python3 research/experiments/sql-perceptron/report.py "$db_dir/skit.sqlite" "$db_dir/report.html"
```

The scrubber reconstructs state from the selected training event and its connection rows. Each step links to the event keys and a query you can run against the same database. During replay, scatter predictions use the selected historical state. After the final step, held-out scatter predictions and summary counts come from the SQLite prediction views.

To keep the diagnostic tables in the working database for inspection, apply the SQL separately.

```sh
sqlite3 "$db_dir/skit.sqlite" < research/experiments/sql-perceptron/diagnostic.sql
```

The [published chapter snapshot](../../../story/002-the-negative-side/reproduce/en.md) retains the original Chinese replay and its code.
