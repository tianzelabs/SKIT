# Novel Volume Guide

[中文](zh.md) · [Story contents](../../story/README.md)

## Volume 0 — In the Beginning, There Was Data.

**Learn.** Can SKIT use experience to make a better choice when it meets something unfamiliar? The first chapter builds the foundations for asking that question. [Research question and approach](../README.md)

### Chapter One — Reincarnated as a Database, I’m Being Made to Learn How to Become a GPT from Scratch

Working title. The professor’s first assignment is one function, one input, and one slope. SKIT would rather be asked something that sounds more like intelligence. It has to finish the worksheet first.

Follow the eight lectures in Karpathy’s syllabus in order, then his separate GPT-2 (124M) reproduction video as the capstone. Use Python and PyTorch directly. In each segment, reproduce and explain the course mechanism before asking the data-engineering question. These questions are open prompts for later work. Titles and scenes are fictional working drafts. Each table groups consecutive video chapters in our words. Links point to the first official timestamp in each group, checked against the video descriptions, with the accompanying notebooks, exercises, or code linked per lecture. [Karpathy’s syllabus](https://karpathy.ai/zero-to-hero.html) · [Course repository](https://github.com/karpathy/nn-zero-to-hero)

#### 1. micrograd

[Official video](https://www.youtube.com/watch?v=VMj-3S1tku0) · [Notebook or code](https://github.com/karpathy/nn-zero-to-hero/tree/master/lectures/micrograd)

| Official start | Working scene title | Course segment and check | Follow-up question |
| --- | --- | --- | --- |
| [00:08:08](https://www.youtube.com/watch?v=VMj-3S1tku0&t=488s) | The Professor Gave Me One Number to Worry About | Plot a scalar function, estimate its derivative, then perturb one input at a time in a multi-input expression. Check against hand derivatives. | What input and step size must a numerical check record? |
| [00:19:09](https://www.youtube.com/watch?v=VMj-3S1tku0&t=1149s) | My Arithmetic Now Has a Family Tree | Build and draw the Value graph, work a chain-rule example backward, then follow the single-step preview and the neuron example. Annotate local and accumulated derivatives. | Which dependencies and intermediate values would let someone reconstruct the backward pass? |
| [01:09:02](https://www.youtube.com/watch?v=VMj-3S1tku0&t=4142s) | I Blamed the Same Node Twice | Implement local backward rules and reverse topological traversal. Fix gradient accumulation where a node is reused, extend the primitives through tanh, then compare with PyTorch. | How can a trace distinguish a reused value from two equal-valued nodes? |
| [01:43:55](https://www.youtube.com/watch?v=VMj-3S1tku0&t=6235s) | One Step Down, Please | Build the MLP, tiny dataset and loss, collect parameters and follow the manual descent loop. Save a step’s gradients and the losses before and after it. | What state identifies one reproducible update? |

#### 2. makemore I · Bigram

[Official video](https://www.youtube.com/watch?v=PaCmpygFfXo) · [Notebook or code](https://github.com/karpathy/nn-zero-to-hero/blob/master/lectures/makemore/makemore_part1_bigrams.ipynb)

| Official start | Working scene title | Course segment and check | Follow-up question |
| --- | --- | --- | --- |
| [00:03:03](https://www.youtube.com/watch?v=PaCmpygFfXo&t=183s) | The Names Started Pairing Themselves Up | Inspect the names, count adjacent characters in a dictionary and a tensor, then check a row and the shared boundary marker. | How should corpus and boundary conventions be versioned with the counts? |
| [00:24:02](https://www.youtube.com/watch?v=PaCmpygFfXo&t=1442s) | A Name Came Out of the Ledger | Sample, reproduce broadcasted row normalization, compute negative log likelihood, then smooth the counts. Check row sums and the loss on a short name. | When can repeated normalization be replaced by a stored distribution? |
| [01:02:57](https://www.youtube.com/watch?v=PaCmpygFfXo&t=3777s) | Apparently a Row Can Be a Neural Network | Create examples and one-hot inputs, derive the linear scores and softmax, then train with the vectorized loss and sample again. Check row selection against multiplication. | What must be recorded to compare the cost of the count and learned paths? |

#### 3. makemore II · MLP

[Official video](https://www.youtube.com/watch?v=TCH_1BHY58I) · [Notebook or code](https://github.com/karpathy/nn-zero-to-hero/blob/master/lectures/makemore/makemore_part2_mlp.ipynb)

| Official start | Working scene title | Course segment and check | Follow-up question |
| --- | --- | --- | --- |
| [00:01:48](https://www.youtube.com/watch?v=TCH_1BHY58I&t=108s) | The Professor Lent Me a Longer Memory | Follow the Bengio example into context windows, embedding lookup and hidden-layer views, then produce logits and compare explicit loss with cross entropy. | Which views share storage and which transformations copy it? |
| [00:37:56](https://www.youtube.com/watch?v=TCH_1BHY58I&t=2276s) | I Memorized the Homework First | Overfit a batch, train with minibatches and scan learning rates, then reproduce the train/dev/test split. Record batch loss and which names belong to each split. | How can another reader replay a batch and audit the split? |
| [01:00:49](https://www.youtube.com/watch?v=TCH_1BHY58I&t=3649s) | The Characters Asked for a Bigger Room | Follow the wider hidden layer, embedding plot, larger embeddings and sampling. Keep the validation scores and parameter counts by configuration. | Can quality and storage be compared from one run record? |

#### 4. makemore III · Activations, gradients, and BatchNorm

[Official video](https://www.youtube.com/watch?v=P6sfmUTpUmc) · [Notebook or code](https://github.com/karpathy/nn-zero-to-hero/blob/master/lectures/makemore/makemore_part3_bn.ipynb)

| Official start | Working scene title | Course segment and check | Follow-up question |
| --- | --- | --- | --- |
| [00:04:19](https://www.youtube.com/watch?v=P6sfmUTpUmc&t=259s) | I Was Confidently Wrong Before Breakfast | Reproduce the initial-loss diagnosis, tanh saturation and fan-in initialization. Compare initial loss and activation histograms. | What statistics are enough to diagnose a bad initialization after the fact? |
| [00:40:40](https://www.youtube.com/watch?v=P6sfmUTpUmc&t=2440s) | The Whole Batch Had to Stand Together | Build BatchNorm and distinguish minibatch statistics from running statistics for inference. Check normalized values and what changes between modes. | Which statistics belong in a reusable checkpoint? |
| [01:18:35](https://www.youtube.com/watch?v=P6sfmUTpUmc&t=4715s) | Even My Gradients Got a Medical Chart | Refactor into PyTorch-style layers; plot activations, gradients and update-to-parameter ratios, then reintroduce BatchNorm. Keep plots at matched steps. | Which diagnostics justify their collection and storage cost? |

#### 5. makemore IV · Backpropagation by hand

[Official video](https://www.youtube.com/watch?v=q8SA3rM6ckI) · [Notebook or code](https://github.com/karpathy/nn-zero-to-hero/blob/master/lectures/makemore/makemore_part4_backprop.ipynb) · [Exercise notebook](https://colab.research.google.com/drive/1WV2oi2fh9XXyldh02wupFQX0wh5ZC-z-)

| Official start | Working scene title | Course segment and check | Follow-up question |
| --- | --- | --- | --- |
| [00:13:01](https://www.youtube.com/watch?v=q8SA3rM6ckI&t=781s) | The Professor Took Away My Backward Button | Follow exercise 1 from primitive operations through the graph. Compare intermediate gradients with autograd and note the later variance-convention digression. | Can the first divergent intermediate be located from the saved trace? |
| [01:26:31](https://www.youtube.com/watch?v=q8SA3rM6ckI&t=5191s) | The Backward Steps Started Taking the Stairs | Follow exercises 2 and 3, deriving fused backward expressions for cross entropy and BatchNorm. Compare gradient tensors against exercise 1. | Which intermediates could be dropped or recomputed at the same accuracy? |
| [01:50:02](https://www.youtube.com/watch?v=q8SA3rM6ckI&t=6602s) | I Finally Put the Button Back Together | Assemble exercise 4 and compare all parameter gradients and a training step with the autograd path. | What should a comparison log capture about kernels and precision? |

#### 6. makemore V · WaveNet-style hierarchy

[Official video](https://www.youtube.com/watch?v=t3YJ5hKiMQ0) · [Notebook or code](https://github.com/karpathy/nn-zero-to-hero/blob/master/lectures/makemore/makemore_part5_cnn1.ipynb)

| Official start | Working scene title | Course segment and check | Follow-up question |
| --- | --- | --- | --- |
| [00:06:56](https://www.youtube.com/watch?v=t3YJ5hKiMQ0&t=416s) | My Network Needed Shelves | Correct the learning-rate plot and reorganize code into layers and containers. Check layer outputs and train/eval modes. | How do we record which layer produced a tensor and in which mode? |
| [00:17:11](https://www.youtube.com/watch?v=t3YJ5hKiMQ0&t=1031s) | Eight Letters Wouldn’t Fit on One Shelf | Follow the WaveNet overview, extend context to eight, rerun the baseline, and build the hierarchical version. Trace tensor shapes at each grouping. | Can equivalent layouts reduce copies while preserving the grouping? |
| [00:37:41](https://www.youtube.com/watch?v=t3YJ5hKiMQ0&t=2261s) | The Wrong Dimension Spoiled the Whole Batch | Run the first training pass, locate the BatchNorm axis bug, rerun, then follow the scale-up, harness and dilation discussion. Save the before/after shape and loss traces. | Which recorded shape checks would catch this regression? |

#### 7. GPT from scratch

[Official video](https://www.youtube.com/watch?v=kCc8FmEb1nY) · [Notebook or code](https://colab.research.google.com/drive/1JMLa53HDuA-i7ZBmqV7ZnA3c_fvtXnx-)

| Official start | Working scene title | Course segment and check | Follow-up question |
| --- | --- | --- | --- |
| [00:07:52](https://www.youtube.com/watch?v=kCc8FmEb1nY&t=472s) | Shakespeare Arrived in Batches | Read the corpus, encode characters and split data, then construct next-character batches and train and sample the bigram baseline. Verify shifted targets. | What data and ordering make a sequence batch reproducible? |
| [00:42:13](https://www.youtube.com/watch?v=kCc8FmEb1nY&t=2533s) | Everyone Can Talk, in Order | Move from averaging prefixes in loops to matrix aggregation and masked softmax, then add positions and scaled self-attention. Check the averaging equivalence and suffix isolation. | What would make a causal dependency visible in an execution trace? |
| [01:19:11](https://www.youtube.com/watch?v=kCc8FmEb1nY&t=4751s) | One Head Started a Committee | Insert a head, split into multiple heads, then add feed-forward layers, residuals, LayerNorm and dropout. Train and sample; check head shapes, held-out loss and output IDs. | Which measurements explain where a decoder spends time and memory? |

#### 8. GPT Tokenizer

[Official video](https://www.youtube.com/watch?v=zduSFxRajkE) · [Notebook or code](https://colab.research.google.com/drive/1y0KnCFZvGVf_odSfcNAws6kcDD7HsI0L) · [minBPE exercises](https://github.com/karpathy/minbpe/blob/master/exercise.md)

| Official start | Working scene title | Course segment and check | Follow-up question |
| --- | --- | --- | --- |
| [00:05:50](https://www.youtube.com/watch?v=zduSFxRajkE&t=350s) | One Character Was Several Bytes in Disguise | Use the tokenizer examples, inspect Unicode code points and compare encodings. Check bytes for the same multilingual string. | What encoding metadata is needed for stable ingestion? |
| [00:23:50](https://www.youtube.com/watch?v=zduSFxRajkE&t=1430s) | My Vocabulary Started with a Pair | Train byte-pair merges, then implement decoding before encoding as shown. Save merge ranks and test round trips on unseen strings. | What tokenizer state must travel with stored token IDs? |
| [00:57:36](https://www.youtube.com/watch?v=zduSFxRajkE&t=3456s) | The Professor Put a Fence Around the Punctuation | Add regex pre-splitting, inspect tiktoken and GPT-2’s encoder, then check special-token policies in the minBPE exercise. | What compatibility checks should run when a vocabulary or policy changes? |
| [01:28:42](https://www.youtube.com/watch?v=zduSFxRajkE&t=5322s) | The Same Sentence Came Back with a Different Bill | Follow SentencePiece, vocabulary selection and adding tokens, then revisit tokenization quirks. Compare token counts for the same multilingual inputs. | How should we report compression alongside context and compute costs? |

#### Capstone · Let’s reproduce GPT-2 (124M)

[Official video](https://www.youtube.com/watch?v=l8pRSuU81PU) · [Notebook or code](https://github.com/karpathy/build-nanogpt)

| Official start | Working scene title | Course segment and check | Follow-up question |
| --- | --- | --- | --- |
| [00:03:39](https://www.youtube.com/watch?v=l8pRSuU81PU&t=219s) | The Professor Lent Me Somebody Else’s Weights | Inspect the released checkpoint, build the GPT-2 module, load weights, compute logits, and sample. Check tensor mappings and fixed-prompt logits before generating. | Which provenance and shape checks make an import auditable? |
| [00:45:50](https://www.youtube.com/watch?v=l8pRSuU81PU&t=2750s) | I Was Allowed to Overfit One Batch | Build token batches and loss, overfit one batch, add the small loader, then follow weight tying and initialization. Record loss and check the shared parameter. | How do we pin a batch, initialization and tied parameter identity in a replay? |
| [01:22:18](https://www.youtube.com/watch?v=l8pRSuU81PU&t=4938s) | The Stopwatch Was Grading Me Now | Follow GPU timing and TF32, mixed precision, compilation, fused attention and vocabulary padding in order. Record timings and numerical differences on a fixed workload. | Which measured costs suggest a later execution-plan comparison? |
| [02:14:55](https://www.youtube.com/watch?v=l8pRSuU81PU&t=8095s) | The Homework No Longer Fit on One Desk | Follow AdamW and clipping, warmup and cosine decay, batch sizing and fused optimizer, accumulation, then DDP. Record a learning-rate and effective-batch trace. | How can a log distinguish optimization steps from data-parallel and accumulation work? |
| [03:10:21](https://www.youtube.com/watch?v=l8pRSuU81PU&t=11421s) | The Professor Asked to See the Exam Papers | Follow FineWeb-Edu shards, validation split, loss and sampling, then HellaSwag and launch. Read the reported overnight results and the closing llm.c comparison. Keep data versions and label local checks separately from the lecture run. | Which data and evaluation records let us compare two runs on equal terms? |

#### Chapter-end course materials (planned)

Provide a bilingual study guide and a runnable course reproduction with upstream revisions, environment, inputs, and representative checks. An English-speaking reader should be able to open the guide, reproduce a micrograd gradient check, then train and sample the small course GPT, and try the capstone’s pretrained checkpoint and bounded training steps as their hardware permits. Keep assignment evidence such as gradient comparisons, loss curves, sample settings, and timing runs. Identify any hardware-dependent capstone steps left unrun and attribute the lecturer’s reported full-run results separately. The chapter’s deliverable is the course reproduction. The learning engine remains a [long-term research direction](../VISION.md).

If verified runs reveal a bottleneck, ask a follow-up **Query Optimizer** question. Can a different execution plan lower measured costs for the same computation and precision requirements? The wider [minimum-cost question](../method/en.md) can compare different methods at matched task quality and information access.

## Volume 1 · New Sign, Same Hat

**Planned.** If the nursery changes its admission rules overnight, knowing everybody’s hat won’t get the bear far. Fix the point when the rule changes in advance and give both versions the same feedback and update budget. Let only one update from the feedback, then compare errors at new positions withheld from training.

## Volume 2 · Lost and Found, in Your Own Handwriting

**Planned.** The sign-out card is in the Hero’s handwriting. She doesn’t remember signing it. What can SKIT still use after closing its database, reopening it, and training on a new batch? Keep the old test cases fixed and measure performance before and after the new training, with and without access to the ledger. See what the old weights can do and what requires looking up the records.

## Volume 3 · The Swamp Only Reimburses Three Steps

**Planned.** The Hero can carry SKIT down the well. SKIT still has to pick a turn. Give both versions the same set of unfamiliar forks and at most three moves per trial. Show both what happened after each move and let only one use that feedback to change its next choice. Compare delivery rates and record the cost of each wrong turn.
