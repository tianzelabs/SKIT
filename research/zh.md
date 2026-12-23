# SKIT 研究

[English](README.md) · [首页](../zh.md)

数据系统能否通过经验获得可测量的能力？先问一个小问题：单个神经元更新后，在未见输入上的表现会不会改善？数据库让我们在同一处执行和检查计算、保存跨次运行的状态，并追查发生过哪些更新。长远的问题是系统如何学习、适应、记忆和行动。

## 第零卷 · 起初，只有数据

[感知机实验](experiments/sql-perceptron/README.md)比较允许按错误更新的模型与冻结对照。[因果注意力实验](experiments/sql-attention/README.md)检查 GPT 式计算里哪些部分可以在 SQLite 中完成，以及数据库如何保存一次输出层更新。[第一话设计](CHAPTER_01_DATABASE_BODY.md)把训练和推理映射为关系状态。[当前焦点](collaboration/CURRENT_FOCUS.md)记录了下一步设想：用独立数值实现核对带残差和层归一化的计算块。

## 工作材料

- **研究** · [愿景](VISION.md)、[第一性原理](FIRST_PRINCIPLES.md)、[问题](QUESTIONS.md)、[假设](HYPOTHESES.md)、[学习路线](LEARNING_ROADMAP.md)、[日志](JOURNAL.md)、[术语](GLOSSARY.md)、[参考](REFERENCES.md)
- **架构** · [决策](architecture/DECISIONS.md)、[智能产品](architecture/INTELLIGENCE_PRODUCT.md)、[智能湖](architecture/INTELLIGENCE_LAKE.md)、[数据库身体](architecture/DATABASE_BODY.md)、[神经可塑性](architecture/NEURAL_PLASTICITY.md)、[运行时](architecture/RUNTIME.md)
- **实验** · [运行与测试](experiments/README.md)、[EXP001 协议](experiments/EXP001-perceptron/README.md)、[实验模板](experiments/TEMPLATE.md)
- **协作** · [团队与分工](collaboration/TEAM.md)、[协作协议](collaboration/PROTOCOL.md)、[评审](reviews/)。人类研究者决定方向，阿研调查并提出方案，阿惑独立评估实验设计与科学主张。
- **工作目录** · [引擎](engine/README.md)、[学习机制](learning/README.md)、[数据](data/README.md)、[分析](analysis/README.md)、[笔记本](notebooks/README.md)

[后续引擎研究的六条原理](principles/zh.md) · [小说分卷大纲](novel-outline/zh.md) · [历史与核验](inventory/zh.md)
