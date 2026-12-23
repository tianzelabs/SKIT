# A Learning Engine and Six Research Principles

[中文](zh.md)

The later proposals set out a custom-engine direction. The [original vision](../archive/worktree/research/VISION.md) records the original open questions.

SKIT’s research direction is to design its own database engine for machine learning. We want the engine to represent learning state such as parameters, memories, and decision rules, execute and persist changes to that state, and replay events to verify the resulting state. Building that engine is the proposed direction. The two current prototypes run on SQLite, which provides an early experimental platform and a reproducible baseline for a future engine.

Use these principles to choose questions and design controls. For each experiment, set a falsifiable prediction, baseline, and criterion before the run, then retain the raw records for review.

1. **Experience must be able to change future behavior.** Start an updating condition and a frozen condition from the same state and give them identical observations and feedback. Let only the updating condition change state. Compare later decisions and scores on a fixed test set. If updating changes neither behavior nor performance, the experiment has found no effect of experience.
2. **Memory must be able to participate in computation.** Replay from the same saved state with intact memory, deleted memory, equally sized replacement records of the same format, and the same records shuffled. Hold the model, input, and budget fixed. Compare execution traces and outcomes. Predict differences on tasks that depend on the altered content or order.
3. **Learning must withstand the unknown.** Fix unseen inputs and the point at which the task rule changes before training. Compare updating and frozen conditions on ordinary holdouts and holdouts governed by the new rule. Disable updates during evaluation. If gains occur only on seen examples, the transfer prediction fails.
4. **Intelligence is resource-constrained.** Match data access and specify time, compute, and storage limits before the experiment. Charge failures, retries, and human handoffs against the budget. A mechanism earns credit only for gains that survive these matched limits.
5. **Complex behavior may be compressible.** Record verifiable observations, operations, and results from multistep reasoning. Train a low-cost policy to select the next operation and compare it with a full planner and a fixed rule. Use the same executor to check intermediate and final results on unseen tasks. Support for compression requires meeting a preset accuracy threshold and lowering total cost.
6. **A group may develop capabilities its members lack individually.** Compare one agent, several independent agents that cannot communicate, and several agents that can exchange records and divide the work. Match total budget, data access, and scoring. Preliminary support requires the collaborating group to consistently solve held-out tasks that both controls fail.

## Existing experiments

The attention fixture verifies a causal forward pass and one output-only update with a persistent audit. The perceptron fixture compares updates with a frozen control on fixed synthetic holdouts. These results cover specific SQLite experiments. Tests of changed rules, memory intervention, budget-matched policies, and collaborative agents are still proposals.

[Attention reproduction](../../story/001-next-character/reproduce/en.md) · [Perceptron reproduction](../../story/002-the-negative-side/reproduce/en.md)

## Research sources

These principles draw on research proposals archived in EvOffice at 7ce8b55f.

[Evidence and provenance in a shared ledger](https://github.com/tianzelabs/evoffice/blob/7ce8b55f245118d2b3b6146d3ad25fe93f4511e7/docs/collective-experience.md) · [Matched evaluation](https://github.com/tianzelabs/evoffice/blob/7ce8b55f245118d2b3b6146d3ad25fe93f4511e7/docs/gamification-protocol.md) · [Learning from operation traces](https://github.com/tianzelabs/evoffice/blob/7ce8b55f245118d2b3b6146d3ad25fe93f4511e7/docs/case-rlm-to-slm.md) · [Division of labor and delegation](https://github.com/tianzelabs/evoffice/blob/7ce8b55f245118d2b3b6146d3ad25fe93f4511e7/docs/case-ai-community.md)

[Proposal #1](https://github.com/tianzelabs/SKIT/pull/1) · [Proposal #2](https://github.com/tianzelabs/SKIT/pull/2)
