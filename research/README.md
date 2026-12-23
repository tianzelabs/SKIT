# SKIT Research

[中文](zh.md) · [Home](../README.md)

Can a data system develop measurable capabilities through experience? We start by asking whether one neuron's updates improve performance on unseen inputs. A database gives us a place to run and inspect the computation, retain state across runs, and read back what changed. The longer-term questions are how the system can learn, adapt, remember, and act.

## Volume 0 · In the Beginning, There Was Data

The [perceptron](experiments/sql-perceptron/README.md) compares error-driven updates with a frozen control. The [causal attention experiment](experiments/sql-attention/README.md) checks which parts of GPT-style computation can run in SQLite and what the database keeps across one output-layer update. The [Chapter 1 design](CHAPTER_01_DATABASE_BODY.md) maps training and inference to relational state. Both documents are in the original Chinese. The [current focus](collaboration/CURRENT_FOCUS.md) records the proposed residual and LayerNorm comparison.

## Working documents

- **Research** · [Vision](VISION.md), [first principles](FIRST_PRINCIPLES.md), [questions](QUESTIONS.md), [hypotheses](HYPOTHESES.md), [learning roadmap](LEARNING_ROADMAP.md), [journal](JOURNAL.md), [glossary](GLOSSARY.md), [references](REFERENCES.md)
- **Architecture** · [Decisions](architecture/DECISIONS.md), [Intelligence Product](architecture/INTELLIGENCE_PRODUCT.md), [Intelligence Lake](architecture/INTELLIGENCE_LAKE.md), [Database Body](architecture/DATABASE_BODY.md), [Neural Plasticity](architecture/NEURAL_PLASTICITY.md), [Runtime](architecture/RUNTIME.md)
- **Experiments** · [Run and test the prototypes](experiments/README.md), [EXP001 protocol](experiments/EXP001-perceptron/README.md), [experiment template](experiments/TEMPLATE.md)
- **Collaboration** · [Team and roles](collaboration/TEAM.md), [research protocol](collaboration/PROTOCOL.md), [reviews](reviews/). The human investigator sets direction, the researcher develops proposals, and the skeptic reviews designs and scientific claims.
- **Workspace** · [Engine](engine/README.md), [learning](learning/README.md), [data](data/README.md), [analysis](analysis/README.md), [notebooks](notebooks/README.md)

[Six principles for future engine research](principles/en.md) · [Novel outline](novel-outline/en.md) · [History and verification](inventory/en.md)
