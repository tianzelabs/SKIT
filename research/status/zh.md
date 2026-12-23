# 研究现状

[English](en.md) · [研究](../zh.md)

这页记录迁移时可核对的证据和开放问题。随附的[工作树](../archive/worktree/)保留原始状态标注，包括当时的待办。

| 实验 | 复跑观察 | 证据范围 |
| --- | --- | --- |
| [感知机](../archive/worktree/experiments/sql-perceptron/README.md) | 更新组留出 4/4，冻结组 2/4，差 50 个百分点。方向诊断 8/8 对 4/8。重开后重复执行新增 0 条训练事件，保留 8 条事件和 16 条权重轨迹。 | 达到 [H001](../archive/worktree/research/HYPOTHESES.md) 预定的 +25 个百分点阈值。四个留出点是训练点乘二，方向诊断另用固定手选点。 |
| [单头注意力](../archive/worktree/experiments/sql-attention/README.md) | 12 条可见边，前向对照最大误差为 0。改变最后一个输入，前缀变化为 0，末位 logit 最大变化 0.535910196696。一步输出更新把样本损失从 0.689529264341 降至 0.658303696267，关库重开可核对 1 条训练步和 4 条权重审计行。 | 证据覆盖这组张量的前向、因果隔离和一次可审计更新。未见输入上的学习待测。 |

[EXP001 协议](../archive/worktree/experiments/EXP001-perceptron/README.md)和[日志](../archive/worktree/research/JOURNAL.md)记载评审通过、项目负责人批准启动、人类首次手算与实现待办。已有 SQL 原型可复现，手算完成情况仍未知。原始行、执行记录和回放见[固定发布对照](../inventory/zh.md)。

## 架构与下一步

SQLite 在两个原型中实际执行关系计算、持久保存参数并记录学习过程。Python 编排执行、提供独立数值对照并导出回放。[第一话](../archive/worktree/research/CHAPTER_01_DATABASE_BODY.md)进一步提出关系键、参数版本、事务与回放、外部数值内核和推理 KV 缓存设计。Intelligence Lake 的学习状态表示、自研引擎和 Runtime 仍属设想。数据库能否带来学习或性能收益、增删连接能否在相同预算下改善能力，仍待验证。

[原定下一步](../archive/worktree/collaboration/CURRENT_FOCUS.md)是在同等小张量规模上核对带残差和 LayerNorm 的一个块，对照独立的数值实现。[后续六项原理](../principles/zh.md)另提出针对经验、记忆、未知输入、资源约束、行为压缩和群体能力的对照。那些提案的实验仍待各自验证。
