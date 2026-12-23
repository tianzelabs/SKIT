# SKIT 研究大纲 / SKIT Research Outline

## 学习数据库引擎 / A database engine for learning

SKIT 的主攻方向是从头设计面向机器学习的数据库引擎。研究对象是学习状态的变化，包括参数、记忆和决策规则如何被数据库原生表示，更新如何执行和持久化，以及如何按事件顺序回放并核对最终状态。自研引擎是接下来要验证的技术路线。当前两个原型在 SQLite 上运行，既是早期实验载体，也为未来的引擎提供可复现的对照。

SKIT’s research direction is to design its own database engine for machine learning. We want the engine to represent learning state such as parameters, memories, and decision rules, execute and persist changes to that state, and replay events to verify the resulting state. Building that engine is the proposed direction. The two current prototypes run on SQLite, which provides an early experimental platform and a reproducible baseline for a future engine.

## 六项研究原理

以下六项用于选择问题和设计对照。每项实验先写下可推翻的预测、基线和判据，再运行，并保留可复查的原始记录。

1. **经验必须能够改变未来。** 让更新组和冻结组从同一状态出发，接收同样的观察和反馈，只允许更新组修改状态。在预先固定的测试集上比较后续决策与得分。如果更新对后续行为和表现都没有影响，就没有观察到经验产生作用。
2. **记忆必须能够参与计算。** 从同一保存状态重放，比较完整记忆、删除记忆、以同格式等量记录替换记忆、打乱记忆顺序。固定模型、输入和预算，检查计算轨迹与结果。预测只在依赖内容或顺序的任务上出现相应差异。
3. **学习必须能够经受未知。** 在更新前固定未见输入和换规时点。比较更新组和冻结组在普通留出及新规则留出上的表现，关闭评估阶段更新。若优势只出现在见过的样本，迁移的预测落空。
4. **智能受到资源约束。** 给各组相同的数据权限，并预先规定任务时限、计算预算和存储上限。把失败、重试和人工接管计入耗用。只有在相同限制下仍然存在的优势，才能归因于被比较的机制。
5. **复杂行为可能被压缩。** 把多步推理中可核验的观察、操作与结果记成轨迹，训练低成本策略选择下一步。以完整的规划流程和固定规则为对照。在未见任务上由同一执行器核对最终和中间结果。只有正确率达到预定门槛、总成本下降，才算支持压缩假设。
6. **群体可能产生个体不具备的能力。** 对比单体、互不交流的多个独立个体、允许交换记录和分工的多个协作个体。三组共享同一总预算、输入权限和评分规则。若协作组能稳定解决两组对照都无法解决的留出任务，才支持群体能力的初步预测。

## Six research principles

Use these principles to choose questions and design controls. For each experiment, set a falsifiable prediction, baseline, and criterion before the run, then retain the raw records for review.

1. **Experience must be able to change future behavior.** Start an updating condition and a frozen condition from the same state and give them identical observations and feedback. Let only the updating condition change state. Compare later decisions and scores on a fixed test set. If updating changes neither behavior nor performance, the experiment has found no effect of experience.
2. **Memory must be able to participate in computation.** Replay from the same saved state with intact memory, deleted memory, equally sized replacement records of the same format, and the same records shuffled. Hold the model, input, and budget fixed. Compare execution traces and outcomes. Predict differences on tasks that depend on the altered content or order.
3. **Learning must withstand the unknown.** Fix unseen inputs and the point at which the task rule changes before training. Compare updating and frozen conditions on ordinary holdouts and holdouts governed by the new rule. Disable updates during evaluation. If gains occur only on seen examples, the transfer prediction fails.
4. **Intelligence is resource-constrained.** Match data access and specify time, compute, and storage limits before the experiment. Charge failures, retries, and human handoffs against the budget. A mechanism earns credit only for gains that survive these matched limits.
5. **Complex behavior may be compressible.** Record verifiable observations, operations, and results from multistep reasoning. Train a low-cost policy to select the next operation and compare it with a full planner and a fixed rule. Use the same executor to check intermediate and final results on unseen tasks. Support for compression requires meeting a preset accuracy threshold and lowering total cost.
6. **A group may develop capabilities its members lack individually.** Compare one agent, several independent agents that cannot communicate, and several agents that can exchange records and divide the work. Match total budget, data access, and scoring. Preliminary support requires the collaborating group to consistently solve held-out tasks that both controls fail.

## 已有实验 / Existing experiments

[第一章](../001-next-character/README.md)核对了因果注意力前向计算，以及一次带持久化审计的输出层更新。[第二章](../002-the-negative-side/README.md)用固定的合成留出样本比较了误差驱动更新和冻结对照。这些是特定 SQLite 实验的结果。换规、记忆干预、同预算策略和群体协作仍待实测。

The attention fixture verifies a causal forward pass and one output-only update with a persistent audit. The perceptron fixture compares updates with a frozen control on fixed synthetic holdouts. These results cover specific SQLite experiments. Tests of changed rules, memory intervention, budget-matched policies, and collaborative agents are still proposals.

## 思想来源 / Research sources

这些原理受 EvOffice 在 `7ce8b55f` 的研究提案启发。该归档保留了原始研究资料。

These principles draw on research proposals archived in EvOffice at `7ce8b55f`.

[Evidence and provenance in a shared ledger](https://github.com/tianzelabs/evoffice/blob/7ce8b55f245118d2b3b6146d3ad25fe93f4511e7/docs/collective-experience.md) · [Matched evaluation](https://github.com/tianzelabs/evoffice/blob/7ce8b55f245118d2b3b6146d3ad25fe93f4511e7/docs/gamification-protocol.md) · [Learning from operation traces](https://github.com/tianzelabs/evoffice/blob/7ce8b55f245118d2b3b6146d3ad25fe93f4511e7/docs/case-rlm-to-slm.md) · [Division of labor and delegation](https://github.com/tianzelabs/evoffice/blob/7ce8b55f245118d2b3b6146d3ad25fe93f4511e7/docs/case-ai-community.md)
