# Novel Volume Guide

[中文](zh.md) · [Story contents](../../story/README.md)

## Volume 0 — In the Beginning, There Was Data.

**Learn.** Can SKIT use experience to make a better choice when it meets something unfamiliar? This chapter uses next-token prediction as a reference task for learning how to construct, check, and run a model. The wider question concerns the costs of developing and using capabilities across tasks. [Research question and approach](../README.md)

### Chapter One — Reincarnated as a Database, I’m Being Made to Learn How to Become a GPT from Scratch

Working title. The three cards are a teaching aid for the first two lessons. After 128 passes, SKIT asks why thinking so many times taught it nothing. The professor puts away the cards and gives it one number it is allowed to change. The chapter follows the resulting neural-network lessons toward a usable SKIT Engine prototype.

#### Episodes with recorded experiments

1. [I’d Been a Database for Seven Minutes When the Professor Asked Who I Was Paying Attention To](../../story/01-i-only-looked-once/README.md). A single-head causal block in SQLite shows which positions contribute. Swapping the last symbol leaves the first two outputs unchanged in the fixture. The engine can build on explicit inputs and inspectable intermediate states. [Episode One verification](../../story/01-i-only-looked-once/experiment.md)
2. [The Professor Told Me to Think Again, So I Thought It Over 128 Times](../../story/02-let-me-think-again/README.md). EXP-002 Group D adds embeddings once and applies the same frozen block to its own output. The last-position values of the two test inputs become equal in this floating-point run, while the full states keep changing. The loop is a teaching comparison for repetition with fixed parameters. GPT-2 stacks blocks with distinct per-layer parameters. The evidence gives the engine a recurrent trace and a control to compare against the first weight update. [Group D evidence](../../story/02-let-me-think-again/experiment/en.md) · [Original GPT-2 model](https://github.com/openai/gpt-2/blob/master/src/model.py)

The third through fifth prior explorations remain candidate controls or side studies. Their numbering is separate from the episodes below. Their publication and any claims about them require their own checked records.

#### Lessons to plan

Titles and episode boundaries can change with the evidence. Before each run, fix the hypothesis, comparator, and acceptance threshold or tolerance. Keep adverse outcomes. Each row proposes a lesson and an engine capability to evaluate.

| Working episode and scene | Research question and smallest comparison | Evidence and engine contribution |
| --- | --- | --- |
| 3 · Why Didn’t I Learn Anything After Thinking 128 Times? The professor gives SKIT a neuron and permission to change a weight. | Can an error-driven update change later predictions? Derive a step for one neuron by hand, then compare updating and frozen copies on the same examples and held-out inputs. | Record the update, before/after weights, predictions and held-out errors. Add versioned parameters and one inspectable update. |
| 4 · Apparently, Blame Travels Backward. SKIT tries to work out which operation caused the mistake. | Can a micrograd-style scalar graph account for a gradient through a shared intermediate? Compare reverse-mode accumulation on a tiny graph with hand derivatives and finite differences at smooth points. | Keep node values, edges and accumulated gradients, including the shared branch. Add an inspectable computation and update trace. |
| 5 · The Professor Says One Letter Isn’t Enough Evidence. SKIT tries guessing with a longer context. | Does a small MLP with a fixed context improve held-out next-character loss over a bigram? Use identical character data and splits, record parameter and compute budgets, and show each method’s cost. | Save held-out loss, counts, budgets and samples. Add batching, scoring, and a baseline for later models. |
| 6 · I Was Told to Read the Words, So I Took Them Apart. SKIT asks why the same text arrives as different numbers. | Can tokenization and embedding lookup be reproduced? Compare a tiny byte-pair encoding fixture and token/position lookups with a reference, including unseen text containing non-ASCII characters. | Save merge rules, expected IDs, round trips, lookup rows and tensor shapes. Add a versioned tokenizer and embeddings. |
| 7 · Professor, Why Do I Need More Than One Head? SKIT revisits attention with a sentence. | Does a minimal two-head causal implementation match a tensor reference? Perturb only a suffix and check earlier outputs as well as each head and the combined projection. | Save head-specific scores, masks, outputs and differences. Add a checked multi-head causal operator. |
| 8 · Every Floor Has Its Own Professor. SKIT discovers the instructions can differ between floors. | Do a full GPT-2-style block and two independently parameterized blocks match a reference? Check normalization, attention, the GELU feed-forward path and residuals before stacking the blocks. | Compare layer traces and logits, and verify parameter identities per block. Add a loader and executor for a stack, with token/position embeddings, final normalization and an output projection tied to token embeddings in the GPT-2 configuration. |
| 9 · I Wrote the Next Line Without Her Help. The professor asks SKIT to close its book and resume from a saved state. | Can a tiny GPT train from a fresh initialization and generate after reload? Fix data, split, seed and budget. Compare training with a frozen baseline and continuation with an uninterrupted short run. | Keep checkpoints, held-out loss, update traces, fixed-prompt logits and generated token IDs. Add training, checkpoint restore, and bounded generation. |
| 10 · My Homework Came Back with an Execution Plan. SKIT asks where its time went. | Where does a verified forward pass spend time and memory? Profile a small fixed workload and compare two candidate plans for the same computation. Set correctness tolerances before timing. | Record per-stage elapsed time, memory, operations, data movement and dispersion across repeats. Add execution diagnostics and a concrete basis for investigating plan changes. |

The foundations follow Karpathy’s lessons on micrograd and makemore. The GPT-2 construction and training path uses his step-by-step reproduction and the original architecture as references. SKIT’s comparisons, lesson boundaries, and delivery targets are its own. [Neural Networks: Zero to Hero](https://github.com/karpathy/nn-zero-to-hero) · [build-nanogpt](https://github.com/karpathy/build-nanogpt) · [Let’s reproduce GPT-2 (124M)](https://www.youtube.com/watch?v=l8pRSuU81PU) · [OpenAI GPT-2](https://github.com/openai/gpt-2)

#### Reference, engine, and actual executor

The SQL constraint applies to what SKIT says aloud in the story. Experiments can mix Python and SQL from the start. PyTorch can supply a reference or perform training. Keep the independent reference path reproducible. In the engine path, SKIT owns the model and weight versions, operation definitions and dependencies, run state, and execution dispatch. A backend can carry out the numeric work. For each stage record who owns and writes the state and what actually runs the operation, such as Python scalar code, SQLite, or PyTorch on a named device. A run delegated to PyTorch counts as PyTorch computation. SQL training is optional.

Study Python and SQL alongside possible additions such as a language, intermediate representation, compiler, or execution engine. The experiments should earn each addition by showing a concrete need. No new language has been chosen.

#### Chapter One product requirements (planned)

Ship a usable SKIT Engine prototype by the end of Chapter One. Its first user is an English-speaking reader who wants to train a small model and see which operations actually ran. The release needs an English quickstart, supported environment and dependencies, a reproducible fixture, and clear run outputs. The following are acceptance paths for the release.

1. **Train a tiny GPT from scratch.** Open the quickstart, use the supplied small corpus with a fixed split and seed, start with fresh weights, and run a short, budgeted training job. Inspect losses and parameter updates, and compare held-out loss with the frozen baseline under the published criterion. Close the process and reload the checkpoint in a new one. Check fixed-prompt logits within the preset tolerance and generate a bounded continuation. For a short resume check, restore the optimizer and data/RNG state and compare with the uninterrupted run. Expose which component computed each stage.
2. **Import and run GPT-2 124M.** Import real pretrained weights with source, version and tensor mapping recorded. Verify full tensor coverage, tokenizer IDs, embeddings, all 12 blocks layer by layer, final normalization and logits on fixed prompts against an independent reference at stated precision and tolerances. Generate a bounded continuation and check greedy token IDs on agreed prompts. Record backend, device, timing and peak memory. This is the full-model inference target.
3. **Assess full-scale training resources separately.** State the target token count and quality criterion, and estimate compute, device memory, storage, data throughput, elapsed time and cost from a short measured run with the assumptions and uncertainty attached. Full-scale from-scratch GPT-2 124M training is outside Chapter One acceptance. The prototype, tests and resource estimates here are plans.

Profiling leads to a **Query Optimizer** question. With parameters, inputs and computation semantics fixed, can a different execution plan lower time, memory or data movement while preserving the checked outputs? The longer-term research question allows different implementations of a capability and compares their costs at matched task quality and information access. [Cost-comparison method](../method/en.md)

## Volume 1 · New Sign, Same Hat

**Planned.** If the nursery changes its admission rules overnight, knowing everybody’s hat won’t get the bear far. Fix the point when the rule changes in advance and give both versions the same feedback and update budget. Let only one update from the feedback, then compare errors at new positions withheld from training.

## Volume 2 · Lost and Found, in Your Own Handwriting

**Planned.** The sign-out card is in the Hero’s handwriting. She doesn’t remember signing it. What can SKIT still use after closing its database, reopening it, and training on a new batch? Keep the old test cases fixed and measure performance before and after the new training, with and without access to the ledger. See what the old weights can do and what requires looking up the records.

## Volume 3 · The Swamp Only Reimburses Three Steps

**Planned.** The Hero can carry SKIT down the well. SKIT still has to pick a turn. Give both versions the same set of unfamiliar forks and at most three moves per trial. Show both what happened after each move and let only one use that feedback to change its next choice. Compare delivery rates and record the cost of each wrong turn.
