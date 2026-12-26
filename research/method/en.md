# Research method

[中文](zh.md) · [Research](../README.md)

Begin with a dilemma in the [story](../../story/README.md). Identify the smallest mechanism that can answer a testable question. Before observing the results, record the owner and status, a falsifiable prediction, a fair control, and the criterion that would support or contradict it. Specify the inputs, the differences between conditions, held-out evaluation, and the cost of each condition, including failures and retries.

Keep the protocol, code, inputs, raw observations, and reproduction instructions together with the chapter. Record the relevant versions, seeds or ordering, and deviations. Compare the observed outcomes and costs with the original criterion, report failures and limitations, and show how the outcome changes what the characters do next. Record a finding in the research framework when it remains useful across chapters, with a link to the chapter evidence and the conditions it covers.

For retention, define the prior task, held-out evaluation, intervening condition, and acceptable drop in advance. For numerical correctness, use an independent reference. For behavioral claims, match access to data and budget, and test on inputs excluded from training.

## Comparing costs

Specify the task, evaluation inputs, quality metric and matching tolerance, permitted information (including training data, context, tools, and feedback), resource limits, and measurement environment in advance. Compare costs only for methods that meet the agreed quality target and match within the agreed tolerance. Report quality and cost together for all runs, including those below target. Keep the cost dimensions visible when methods trade one against another.

| Cost | Example observations |
| --- | --- |
| Input and learning | Data volume, examples, feedback, update steps, and training time |
| Storage | Bytes for parameters, optimizer state, records, and caches, with persistent and peak working storage reported separately |
| Retrieval and computation | Lookups, bytes read or moved, compute steps, and elapsed time |
| Output and real-world action | Output size, actions and their consequences, errors, retries, and human handoffs |

Record failures, retries, and handoffs where they incur costs. For comparisons without an external action, label that cost as inapplicable. Record what component actually executes each operation. In a neural network, learned parameters change through a training update. Attention coefficients are computed from the current input and parameters during a forward pass and can change with the input while parameters stay fixed. Report any persisted cache separately from learned state.

The human investigator chooses experiments and participates in the mathematics, implementation, and interpretation. The [collaboration protocol](../collaboration/PROTOCOL.md) describes how 阿研 and 阿惑 develop and review proposals.
