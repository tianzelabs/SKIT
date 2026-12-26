# Learning roadmap

The first two episodes used a fixed Transformer block to study attention and repetition. The next planned lesson tests a neuron’s first weight update. The bilingual chapter outline follows the path from that lesson to the SKIT Engine prototype. [English](novel-outline/en.md) · [中文](novel-outline/zh.md)

1. For the Transformer lessons, start with the inputs. Trace how token embeddings and position information enter the model, then work through one self-attention head by hand to see how it combines information across positions. Read [Vaswani et al., *Attention Is All You Need* (2017)](https://arxiv.org/abs/1706.03762).
2. After human approval, implement the mechanism and compare a trace with the hand calculation.
3. Compare behavior on held-out inputs against a matched control. Consider whether storage or retrieval could account for the difference before attributing the result to learning.

Keep architecture and training objective distinct. The architecture specifies how the model computes representations, and the objective specifies what training optimizes. Next-token prediction serves as a reference task for studying those mechanisms. SKIT's research goal is to test whether a data system can develop measurable capabilities through experience.

Questions about retention and persistent representations remain open. See the [method](method/en.md) for how to choose and record a chapter experiment.
