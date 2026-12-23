# EXP001 — A perceptron and its frozen baseline

**Status:** Proposed. Awaiting independent review and approval from the human investigator.

## Question and prediction

Does a single perceptron's error-driven update improve its accuracy on unseen inputs in a simple two-feature task? [H001](../../research/HYPOTHESES.md) predicts an increase of at least 25 percentage points over a frozen perceptron on the four fixed held-out inputs. A smaller increase contradicts the prediction under this protocol.

## Protocol

Use the label rule “positive if the first coordinate is positive, negative otherwise.” The second coordinate is irrelevant. Train on the following examples in order, for one pass. Keep the four evaluation inputs out of updates and tuning.

| Training input | Label | Held-out input | Label |
| --- | ---: | --- | ---: |
| (−1, −1) | −1 | (−2, −2) | −1 |
| (+1, −1) | +1 | (+2, −2) | +1 |
| (−1, +1) | −1 | (−2, +2) | −1 |
| (+1, +1) | +1 | (+2, +2) | +1 |

Both conditions use the same two weights and bias initialized to zero. Predict +1 when the dot product plus bias is zero or positive and −1 otherwise. Feed both variants the same labeled training examples in the same order. On a mistake, the enabled variant adds the input scaled by its label to the weights and adds the label to the bias. The frozen variant suppresses that update. At evaluation, both only use their weights and bias to predict.

After approval, the human investigator hand-calculates the first mistaken-example update and its effect on the next prediction, then implements the update rule. Record the training predictions and state changes to compare with the hand calculation. After the pass, record the prediction for each held-out input and compare the fraction correct between conditions. Keep the protocol and criterion fixed for this run.

## Interpretation and limits

Persisting or retrieving labeled rows would establish that those rows were available. Here the comparison measures whether changing the model state changes accuracy on different inputs, without looking up any row at evaluation. This tests one deterministic, balanced, linearly separable toy task, with one example accounting for 25 percentage points. The frozen baseline isolates the enabled update in this setup. The comparison leaves open performance against retrieval-based methods, retention, structural growth, and the value of a database substrate.
