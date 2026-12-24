# Novel Volume Guide

[中文](zh.md) · [Story contents](../../story/README.md)

## Volume 0 — In the Beginning, There Was Data.

**Learn.** Can SKIT use experience to make a better choice when it meets something unfamiliar?

### Chapter One — I Started Studying Intelligence So I Could Beat a Woman Who Only Plays Three Cards

Chapter One spans eight episodes. The three cards the guild used to examine SKIT’s new database body become a breakfast game. The professor still brings her notebook. SKIT wants to beat her fair and square, under rules they both accept. Every morning they can pick up where they left off. What went wrong yesterday tells them what to try today. SKIT goes from looking at the cards to remembering, guessing, handling a changed deal, reasoning, adapting, playing a match, and finally dealing.

[Episode One](../../story/01-i-only-looked-once/README.md) is published. Episode Two draws on the completed EXP-002 Group D study. The remaining experiments and table scenes are plans. Titles after Episode One are working titles. Results, including failures, can change the story.

| Episode | What happened last time and what changes at the table | Check and contribution to the product |
| --- | --- | --- |
| 1 · [I’d Been a Database for Seven Minutes When the Professor Asked Who I Was Paying Attention To](../../story/01-i-only-looked-once/README.md) | The guild inquiry follows the prologue. The professor deals three cards and asks which ones contribute to a position. Only the last card changes. | Measured. A fixed SQLite causal attention block agrees with the Python reference within tolerance. The last output changes while the first two stay equal. The product can reuse fixed inputs and inspection by position. |
| 2 · [The Professor Told Me to Think Again, So I Thought It Over 128 Times](../../story/02-let-me-think-again/README.md) | Yesterday two deals gave different results. Today the same cards start a morning match. The professor asks SKIT to apply the same procedure again, until the slips for the last position stop telling the two deals apart. | Measured. EXP-002 Group D compares ABC and ABA on the first pass and over 128 rounds with fixed shared weights. It checks SQLite against an independent reference. The data describe numerical states and give the replay step counts, differences, and compute costs. |
| 3 · It’s Already in the Database. Why Do I Have to Learn It by Heart? | Yesterday’s slips are indistinguishable, but the professor kept the deals on paper. Today she turns over the cards and asks what SKIT can recover from permitted records. | Planned. Compare retrieval enabled, disabled, and shuffled at fixed inputs and scoring. Track recovery accuracy and retrieval cost. Add a visible match record and provenance for referenced entries. |
| 4 · I Have Three Hundred Pieces of Evidence That the Professor Cheats | Once SKIT can consult old deals, it starts guessing the next card. The professor deals a fresh set to test the pattern. | Planned. Set aside evaluation deals before exposing the feedback history. Compare an experience-based strategy and a fixed guess on the same deals. Add recorded feedback and scored guesses. |
| 5 · That Deal Isn’t in the Database | Yesterday SKIT guessed from old deals. Today the professor submits a sequence absent from the history and asks for a move under the existing rule. | Planned. Freeze updates and compare a strategy that uses clues from the deal with an exact historical lookup baseline on unseen legal inputs. Track missing entries and lost points. Add a way to handle unfamiliar inputs and explain their scores. |
| 6 · She Changed the Rules Just to Beat a Database | Yesterday SKIT could reason about new cards under the old rule. Today the professor changes the scoring at an agreed break. | Planned. Set the change point, feedback allowance, and update budget beforehand. Compare with a frozen version on held-out deals under the new rule and check retention under the old one. Add rule changes, versions, and feedback. |
| 7 · Professor, You’ve Made That Move Before | After yesterday’s rule change, a match now lasts several moves. A costly detour from an earlier match might help SKIT pick its next move. | Planned. Match starting deals and move budgets with and without access to past traces. Score whole matches and charge for mistakes. Add sequences of actions with a replay that shows what happened before each choice. |
| 8 · Today I Deal | SKIT has spent the matches responding to the professor. Today it chooses the opening and its next move, and she plays by the published rules. | Planned. Set the legal positions, action budget, and objective in advance. Compare with a fixed opening and policy on scores and action costs. Ship a playable English three-card game with replay. |

Possible ending. SKIT asks in SQL to deal and says it has thought of a game the professor might lose. She writes, “Today the subject proposed an experiment for the first time.” The line belongs to the story. The research evaluates specified decision behavior and its costs.

#### Chapter One product requirements (planned)

A usable minimum product must ship by the end of Episode Eight. It is for an English-speaking reader who has just finished an episode and wants to sit in the professor’s chair. They can play a match, see what SKIT does, and inspect what it cost to get the same task score.

**Example session.** Open the English table from the product entry point and submit a deal, such as A, B, A with the last-card guessing rule. See SKIT’s choice, the revealed outcome, and the score. Start another match using the second available rule. Compare SKIT with the baseline on the same deal and rule. Open the replay to inspect the input, rule version, move, feedback, records consulted or an indication that there was no lookup, and costs at each step. The legal inputs and scoring details will follow the experiments.

**Acceptance.** A first-time English-speaking reader can complete the session independently using the shipped instructions. The table must accept valid input, show a choice and verifiable feedback, and score a completed match under each of two rules. The replay must compare with a documented fixed baseline, such as the first legal move in a fixed order, using the same inputs, rules, information access, and action budget. It must reproduce scoring step by step, identify records actually read and their provenance, and show costs. Keep the results if the candidate loses to the baseline. This outline defines the delivery target and user path.

**Research question — What is the minimum cost of intelligence?** Fix the evaluation set, feedback conditions, task score threshold, and budget in advance. Compare costs at matched task performance. Track input and learning (examples, feedback, update time), storage (parameter and record bytes), retrieval and computation (requests, steps, elapsed time), and output and real-world action (moves, errors, retries, human handoffs, and their costs). Use published scoring or predefined costs for in-game actions and report measured time separately. When performance differs, report scores alongside costs. Show individual costs when they trade off. Claims apply to the game and conditions tested.

## Volume 1 · New Sign, Same Hat

**Planned.** If the nursery changes its admission rules overnight, knowing everybody’s hat won’t get the bear far. Fix the point when the rule changes in advance and give both versions the same feedback and update budget. Let only one update from the feedback, then compare errors at new positions withheld from training.

## Volume 2 · Lost and Found, in Your Own Handwriting

**Planned.** The sign-out card is in the Hero’s handwriting. She doesn’t remember signing it. What can SKIT still use after closing its database, reopening it, and training on a new batch? Keep the old test cases fixed and measure performance before and after the new training, with and without access to the ledger. See what the old weights can do and what requires looking up the records.

## Volume 3 · The Swamp Only Reimburses Three Steps

**Planned.** The Hero can carry SKIT down the well. SKIT still has to pick a turn. Give both versions the same set of unfamiliar forks and at most three moves per trial. Show both what happened after each move and let only one use that feedback to change its next choice. Compare delivery rates and record the cost of each wrong turn.
