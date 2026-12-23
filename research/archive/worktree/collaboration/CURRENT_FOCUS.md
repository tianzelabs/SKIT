# Current focus

**Chapter:** Volume 0 — In the Beginning, There Was Data.

**Question:** Which parts of a GPT-style model can run inside a database, and which state should the database keep when external kernels do the math?

**Learning objective:** Trace tokens through embeddings, causal attention and next-token readout, then follow a loss into an auditable parameter update.

**Active task:** Reproduce the [SQLite single-head attention and output update](../experiments/sql-attention/README.md).

**Read first:** [第一话：转生成数据库以后，我只想躺着，结果还得给 GPT 当身体](../research/CHAPTER_01_DATABASE_BODY.md).

**Direction:** Build a database body for GPT-style computation in small, checkable steps. The [perceptron](../experiments/sql-perceptron/README.md) remains the simpler example of a relational training trace.

**Next step:** Check one block with residual connections and LayerNorm against an independent numeric reference at the same toy scale.
