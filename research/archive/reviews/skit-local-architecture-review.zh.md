# SKIT 本地架构核对

在 `[local SKIT working tree]`，SKIT 是一个用数据库内的可检查计算研究学习机制的项目。当前能运行的系统是两个独立的 SQLite 实验。**SQLite 是目前真正执行计算、保存参数和记录学习过程的「身体」**。Python 编排实验、做数值对照和导出回放。自研持久化引擎和运行时只有设想。原设计把问题提得更大：Data Product 已组织数据、语义、关系和计算，Intelligence Product 要研究的是经验能否改变计算与行为，再分别测 Learn、Adapt、Remember、Act。原文是 “a database as the system's persistent body and computational substrate”，而愿景也明确说数据库能否改善学习、结构增长是否有益仍是开放问题。依据 `README.md:13`、`README.md:15`、`research/VISION.md:3`、`architecture/DECISIONS.md:3`。

调查读的是本地工作树，包括 `git status` 中 6 处已跟踪修改、12 个未跟踪文件。本地 `main` 的 HEAD 是 `bc2093e`，没有配置 Git remote。下述目录位置、行号均指此工作树。实验输出放在临时目录，复跑后已清理，仓库未改动。

## 压缩目录树

```text
project-skit/
├── README.md、AGENTS.md           项目问题、卷零入口、研究原则
├── research/                     VISION、FIRST_PRINCIPLES、QUESTIONS、HYPOTHESES
│   ├── LEARNING_ROADMAP、JOURNAL    学习顺序与研究状态
│   ├── CHAPTER_01_DATABASE_BODY.md 第一话和 GPT 式关系计算设计草案 *
│   └── GLOSSARY、REFERENCES、reviews/  术语、参考文献登记、评审位置
├── architecture/                 DECISIONS 和五个设计议题
│   └── INTELLIGENCE_PRODUCT、INTELLIGENCE_LAKE、DATABASE_BODY、
│       NEURAL_PLASTICITY、RUNTIME
├── collaboration/                CURRENT_FOCUS、TEAM、PROTOCOL、roles/
├── experiments/
│   ├── README.md、TEMPLATE.md
│   ├── EXP001-perceptron/         预定协议和冻结对照
│   ├── sql-perceptron/            SQL 学习、留出/方向诊断、中文离线回放 *
│   └── sql-attention/             单头因果前向、独立数值对照、一次输出层更新 *
└── engine/、learning/、data/、analysis/、notebooks/  各只有 README
```

`*` 表示本地未跟踪；注意力与感知机核心代码在远端已有发布版本。

## 原设计如何组织

- **研究原则和证据链。** 从可证伪问题开始，事前定假设、冻结对照、留出数据和判据，保留观察与局限。修改记录当然可持久化，行为有没有因为经验而变好则看未见样本。后续的保持性实验要事前约定干预、间隔和容许退步。组织上，人类研究者决定方向及重要架构，阿研负责机制、路线和设计，阿惑做独立评审，Orca 承接讨论、仓库承接可追溯研究状态。依据 `research/FIRST_PRINCIPLES.md:3`、`research/FIRST_PRINCIPLES.md:5`、`research/QUESTIONS.md:3`、`research/HYPOTHESES.md:3`、`experiments/README.md:3`、`collaboration/TEAM.md:3`、`collaboration/PROTOCOL.md:5`。
- **设计议题的关系。** Intelligence Product 是能力目标。Intelligence Lake 拟把观测、反馈和历次学习状态表示为可恢复、可审查记录。Database Body 问数据库能否同时承担状态和计算。Neural Plasticity 讨论模型如何被经验改变，实物是固定拓扑的权重更新，增删连接是以后须在同资源预算下检验的候选。Runtime 要等实验给出更新顺序、可重复性和可检查性的要求，Rust 只是暂定偏好。五份文档是并列议题，没有可调用的软件栈。 `engine/README.md:3` 预留持久化及执行底座，`learning/README.md:3` 预留经实验验证后可复用的学习机制，另三个目录也仅预留共享数据、科学分析及交互探索。依据 `architecture/DECISIONS.md:5`、`architecture/INTELLIGENCE_PRODUCT.md:3`、`architecture/INTELLIGENCE_LAKE.md:3`、`architecture/DATABASE_BODY.md:3`、`architecture/NEURAL_PLASTICITY.md:3`、`architecture/RUNTIME.md:3`。
- **小说是实验的叙事入口。** 本地 README 以转生轻小说开场，卷零第一话以 SKIT 自述把三个 token、关系主键以及计算/持久化边界讲清楚，还描述未来如何在最后位置取样或取最大值以续写。正文同一页清楚标记拟建结构、实测和开放问题。章节放在 `research/`，协议和实现归 `experiments/`。当前焦点是跟完前向与一笔可审计更新，接着在同等玩具规模用独立参考实现核对残差和 LayerNorm。依据 `README.md:3`、`README.md:20`、`research/CHAPTER_01_DATABASE_BODY.md:3`、`research/CHAPTER_01_DATABASE_BODY.md:7`、`research/CHAPTER_01_DATABASE_BODY.md:19`、`research/CHAPTER_01_DATABASE_BODY.md:29`、`collaboration/CURRENT_FOCUS.md:5`。

## 实际数据流与证据

**感知机。** SQL 固定输入、标签、训练/留出顺序，初始化同样零权重和偏置的 enabled、frozen 两个神经元。特征关系和连接关系按特征名 JOIN，`prediction` 用 `SUM(x*w)+bias` 和零阈值分类。Python 先取 SQLite 写锁，按训练位次和条件插入尚无事件的样本，SQL 仅在 enabled 预测错误时计算增量。插入触发器把每条权重的此前值和增量记到 `connection_event`，同时更新在线连接和偏置；事件、审计和状态在同一训练事务内提交。事件键和未执行查询支持同库重复调用时跳过已训练步骤。关库后只读重开，以现有权重预测留出集。方向诊断用额外八个点、无再次拟合。报告导出器从只读查询取行并嵌入 HTML，按选定事件回放历史权重。关键源码 `experiments/sql-perceptron/schema.sql:35`、`:56`、`:71`、`:95`，`experiments/sql-perceptron/run.py:23`、`:51`、`:77`，`experiments/sql-perceptron/diagnostic.sql:18`，`experiments/sql-perceptron/report.py:14`、`:48`。

我在 SQLite 3.50.4 复跑，留出集 4/4 对 2/4，方向诊断 8/8 对 4/8，差值都是 50 个百分点，符合 H001 的 +25 个百分点阈值。重跑新增 0 个训练事件，库中保有 8 条训练事件及 16 条权重轨迹，HTML 导出成功。原四个留出点是训练点乘二，方向诊断补了不同方向和更靠近边界的点，但都是固定、手选样本，证据只覆盖这些条件。依据 `experiments/EXP001-perceptron/README.md:7`、`:26`，`experiments/sql-perceptron/README.md:37`、`:43`，`experiments/sql-perceptron/DIAGNOSTIC.md:3`、`:16`。

**注意力。** SQLite 持久表写入 `base=ABAB`、`changed=ABBB`、词和绝对位置嵌入、Q/K/V 投影及输出权重。位置向量只定义 0–2，因而查表生成的输入是 ABA/ABB，位置 3 仅供错位目标。SQL 视图依序做嵌入相加、Q/K/V 的 JOIN+SUM 投影、同序列且 j ≤ i 的缩放点积及减最大值 softmax、按键位对 V 加权、线性读出与词概率。目标从同序列 pos+1 找；只取 base 位置 1，目标 A，以 0.1 学习率按 `context × (p−one_hot)` 更新未共享的输出矩阵，固定嵌入与 Q/K/V。事务内写入训练步和每个坐标的原值、梯度、后值，再写在线矩阵。Q/K/V、注意力、上下文、logits 和概率是计算视图，读出和损失会反映当前权重；留存的是源表、现态及审计行。Python 用独立向量循环核对前向、掩码及更新，并以只读连接复核落盘。关键源码 `experiments/sql-attention/schema.sql:1`、`:30`、`:43`、`:49`、`:54`、`:68`、`:73`、`:87`，`experiments/sql-attention/step.sql:1`，`experiments/sql-attention/run.py:23`、`:62`、`:86`、`:116`。

我复跑得到 12 条合法注意力边，前向与参考结果最大误差为 0。替换末位输入后前缀变化为 0，末位最大 logit 变化 0.535910196696。一次输出层更新把训练样本损失从 0.689529264341 降到 0.658303696267，重开时验证一条训练步及四条权重审计行。这个实验验证的是算子、因果与持久化；未见样本学习证据来自感知机。无自回归推理入口、完整 GPT block 或端到端反传。依据 `experiments/sql-attention/README.md:3`、`:21`，`research/CHAPTER_01_DATABASE_BODY.md:29`。

**下一阶段的设计。** 第一话已经画出按序列、层、头、位置、张量坐标组织的关系模型，以及预归一化残差、MLP、共享词嵌入/输出权重、反传和 AdamW 状态。它也明确考虑未来把反传和稠密矩阵运算交外部内核，数据库保存输入批次快照、固定参数源版本、优化器状态和训练记录，提交核对版本及步键，推理的 KV 缓存按请求与模型版本隔离，记录重放所需的输入/模型/实现版本、顺序、种子及超参数。这些设计在两个原型中尚无实现。依据 `research/CHAPTER_01_DATABASE_BODY.md:7`、`:11`、`:17`、`:21`、`:23`、`:25`。

## 架构评价和最值得纠正的偏差

- **优点是实验处理的对象就是可查的状态。** 感知机同初值、同顺序加冻结对照，注意力有数学实现独立的参考、未来 token 干预和非恒定输出检查。事务把参数变化和原始证据连在一起，关库重开就能检查。这样可以先获得精确的状态、标识和事务需求，再决定需不需要引擎。
- **限制是刻意缩小的机制还没有给出通用运行时。** 感知机每库一遍，注意力固定两维、两种词、一个头和一个更新位，步骤硬编码。两库没有共享版本协议，中间视图不提供历史快照。SQL 标量行适合逐项查证，稠密因果注意力每头仍有 T(T+1)/2 个可见位置对，键、JOIN、聚合和中间结果的代价有待实测。现有 Python 参考比较的是数值正确性，无法回答 SQLite 相对外部内核的规模、性能或学习收益。依据 `experiments/sql-perceptron/README.md:41`、`experiments/sql-attention/step.sql:3`、`architecture/DATABASE_BODY.md:3`、`research/CHAPTER_01_DATABASE_BODY.md:25`。
- **首要纠偏是把本地研究设计放回视野，按证据标出当前状态。** 从远端产品目录推断完整架构，会漏掉第一话的数据库/外部内核分工和原有研究决策链。把 SQLite 说成纯仓库也会漏掉 SQL 正在运行的前向、更新和审计。反过来，给它安上学会整个 GPT、专有引擎或数据库让模型学得更好的结论，又超出现有证据。可具体核对的文档漂移在 `research/HYPOTHESES.md:5`、`:7` 仍写 Proposed/Pending，`experiments/EXP001-perceptron/README.md:3`、`research/JOURNAL.md:7` 仍写人工首算和实现待办。应以交叉链接记录 SQL 原型可复现、H001 在此固定协议下达到阈值，同时保留原方案并单列人工手算是否完成的未知状态。`architecture/DECISIONS.md:3` 则宜明确区分 SQLite 已用于两个原型和通用底座仍待验证。

## 远端核对

- **远端 main `745d264` 是双语小说和每话实验档案。** `001-next-character/` 是注意力，`002-the-negative-side/` 是感知机，含中英文故事/复现、`code/`、`artifacts/` 的原始行和运行记录，第二话有离线回放。README 的分卷路线把学习、适应、记忆、行动展开成卷，后三卷为设想。对 Git blob 核对发现，两套核心执行文件与本地字节一致，感知机诊断 SQL、报告导出器及 HTML 模板也一致。这里已经发布实验和叙事改写，但没有本地第一话那一整份关系键、参数版本、外部内核提交和推理缓存的设计说明。 [远端 main README 第 29 行](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/README.md#L29) · [第一话](https://github.com/tianzelabs/SKIT/tree/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/001-next-character) · [第二话](https://github.com/tianzelabs/SKIT/tree/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/002-the-negative-side)。
- **远端 product `0019f55` 是同两套 SQLite 原型的可运行发布。** 两套 `run.py`、`schema.sql`、注意力 `step.sql` 和诊断 SQL 的 blob 与本地一致。该分支另有自动化测试与静态回放部署说明，其报告导出器会在内存副本上载入诊断，本地版则要求先把诊断加入库。两个远端文件树均无本地的 `architecture/`、`research/`、`collaboration/`、`AGENTS.md`、`experiments/EXP001-perceptron/` 和预留引擎/学习目录。这些缺失的材料才是判断原架构目标和研究方法的主要依据。 [远端 product README](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/README.md) · [测试](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/tests/test_experiments.py) · [部署](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/DEPLOY.md)。
