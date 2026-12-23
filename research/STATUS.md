# 研究现状 / Research Status

这页记录迁移时可核对的证据和开放问题。随附的[工作树](archive/worktree/)保留原始状态标注，包括当时的待办。

This page records the evidence and open questions at migration. The [working-tree archive](archive/worktree/) retains the status and pending work as originally recorded.

## 两个 SQLite 实验 / Two SQLite experiments

| 实验 / Experiment | 复跑观察 / Reproduced observations | 证据范围 / Scope |
| --- | --- | --- |
| [感知机 / Perceptron](archive/worktree/experiments/sql-perceptron/README.md) | 更新组留出 4/4，冻结组 2/4，差 50 个百分点。方向诊断 8/8 对 4/8。重开后重复执行新增 0 条训练事件，保留 8 条事件和 16 条权重轨迹。 / Updating and frozen conditions scored 4/4 and 2/4 on the holdout, a 50-point gap. Directional scores were 8/8 and 4/8. Rerunning after reopen added zero training events, with 8 events and 16 weight trace rows retained. | 达到 [H001](archive/worktree/research/HYPOTHESES.md) 预定的 +25 个百分点阈值。四个留出点是训练点乘二，方向诊断另用固定手选点。 / Meets H001's preset +25 percentage point threshold on this fixed fixture. The four holdouts are scaled training inputs and the directional diagnostic uses separate fixed, hand-picked points. |
| [单头注意力 / Causal attention](archive/worktree/experiments/sql-attention/README.md) | 12 条可见边，前向对照最大误差为 0。改变最后一个输入，前缀变化为 0，末位 logit 最大变化 0.535910196696。一步输出更新把样本损失从 0.689529264341 降至 0.658303696267，关库重开可核对 1 条训练步和 4 条权重审计行。 / Twelve visible edges and zero maximum forward error against the reference. Changing the final input left the prefix unchanged and moved the final logits by up to 0.535910196696. One output step reduced fixture loss from 0.689529264341 to 0.658303696267. One step and four weight audit rows survived reopening. | 证据覆盖这组张量的前向、因果隔离和一次可审计更新。未见输入上的学习待测。 / Evidence covers the forward calculation, causal isolation and one auditable update on the fixture. Learning on unseen inputs remains open. |

[EXP001 协议](archive/worktree/experiments/EXP001-perceptron/README.md)和[日志](archive/worktree/research/JOURNAL.md)记载评审通过、项目负责人批准启动、人类首次手算与实现待办。已有 SQL 原型可复现，手算完成情况仍未知。原始行、执行记录和回放见[固定发布对照](archive/INVENTORY.md#实验复用与差异--published-experiment-comparisons)。

The [EXP001 protocol](archive/worktree/experiments/EXP001-perceptron/README.md) and [journal](archive/worktree/research/JOURNAL.md) record independent review, approval to launch, and the planned human hand calculation and implementation. The SQL prototype is reproducible. Completion of the hand calculation is unverified. For raw rows, run logs and replay, see the [pinned published records](archive/INVENTORY.md#实验复用与差异--published-experiment-comparisons).

## 架构与下一步 / Architecture and next test

SQLite 在两个原型中实际执行关系计算、持久保存参数并记录学习过程。Python 编排执行、提供独立数值对照并导出回放。[第一话](archive/worktree/research/CHAPTER_01_DATABASE_BODY.md)进一步提出关系键、参数版本、事务与回放、外部数值内核和推理 KV 缓存设计。Intelligence Lake 的学习状态表示、自研引擎和 Runtime 仍属设想。数据库能否带来学习或性能收益、增删连接能否在相同预算下改善能力，仍待验证。

SQLite runs the relational computation, persists parameters and records updates in both prototypes. Python orchestrates execution, supplies the independent numerical reference and exports the replay. The [Chapter 1 draft](archive/worktree/research/CHAPTER_01_DATABASE_BODY.md) proposes relational keys, parameter versions, transactions and replay, external kernels and inference KV caches. The Intelligence Lake representation, custom engine and Runtime remain proposals. The database substrate's learning and performance effects and the value of topology changes at matched cost remain open.

[原定下一步](archive/worktree/collaboration/CURRENT_FOCUS.md)是在同等小张量规模上核对带残差和 LayerNorm 的一个块，对照独立的数值实现。[后续六项原理](https://github.com/tianzelabs/SKIT/pull/1)另提出针对经验、记忆、未知输入、资源约束、行为压缩和群体能力的对照。那些提案的实验仍待各自验证。

The [recorded next step](archive/worktree/collaboration/CURRENT_FOCUS.md) is to compare one block with a residual connection and LayerNorm against an independent numerical implementation at the same toy scale. The [later six-principle proposal](https://github.com/tianzelabs/SKIT/pull/1) sets out controls for experience, memory, unseen inputs, resource constraints, behavior compression and group capabilities. Those proposed experiments await their own tests.
