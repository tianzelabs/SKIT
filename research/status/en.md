# Research Status

[中文](zh.md) · [Research](../README.md)

This page records the evidence and open questions at migration. The [working-tree archive](../archive/worktree/) retains the status and pending work as originally recorded.

| Experiment | Reproduced observations | Scope |
| --- | --- | --- |
| [Perceptron](../archive/worktree/experiments/sql-perceptron/README.md) | Updating and frozen conditions scored 4/4 and 2/4 on the holdout, a 50-point gap. Directional scores were 8/8 and 4/8. Rerunning after reopen added zero training events, with 8 events and 16 weight trace rows retained. | Meets H001's preset +25 percentage point threshold on this fixed fixture. The four holdouts are scaled training inputs and the directional diagnostic uses separate fixed, hand-picked points. |
| [Causal attention](../archive/worktree/experiments/sql-attention/README.md) | Twelve visible edges and zero maximum forward error against the reference. Changing the final input left the prefix unchanged and moved the final logits by up to 0.535910196696. One output step reduced fixture loss from 0.689529264341 to 0.658303696267. One step and four weight audit rows survived reopening. | Evidence covers the forward calculation, causal isolation and one auditable update on the fixture. Learning on unseen inputs remains open. |

The [EXP001 protocol](../archive/worktree/experiments/EXP001-perceptron/README.md) and [journal](../archive/worktree/research/JOURNAL.md) record independent review, approval to launch, and the planned human hand calculation and implementation. The SQL prototype is reproducible. Completion of the hand calculation is unverified. For raw rows, run logs and replay, see the [pinned published records](../inventory/en.md).

## Architecture and next test

SQLite runs the relational computation, persists parameters and records updates in both prototypes. Python orchestrates execution, supplies the independent numerical reference and exports the replay. The [Chapter 1 draft](../archive/worktree/research/CHAPTER_01_DATABASE_BODY.md) proposes relational keys, parameter versions, transactions and replay, external kernels and inference KV caches. The Intelligence Lake representation, custom engine and Runtime remain proposals. The database substrate's learning and performance effects and the value of topology changes at matched cost remain open.

The [recorded next step](../archive/worktree/collaboration/CURRENT_FOCUS.md) is to compare one block with a residual connection and LayerNorm against an independent numerical implementation at the same toy scale. The [later six-principle proposal](../principles/en.md) sets out controls for experience, memory, unseen inputs, resource constraints, behavior compression and group capabilities. Those proposed experiments await their own tests.
