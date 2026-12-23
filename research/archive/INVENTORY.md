# 来源与完整性 / Provenance and integrity

本地工作树共 **43 项**，含 25 个与本地 HEAD 一致的文件、6 个已跟踪的未提交修改和 12 个未跟踪文件。42 项在原稿工作树中保持字节一致（含更名的代理资料），README 的精确字节另存。还保留 **14 份不同的历史稿**和 **1 份脱敏的迁移前核对报告**。

The local working tree covers **43 paths**, including 25 unchanged tracked files, 6 tracked edits and 12 untracked files. The archive also carries **14 distinct earlier versions** and **one redacted pre-migration review**. Historical labels describe the captured state. Current interpretations are in [研究现状 / Research status](../STATUS.md).

下表最后一列是本地源文件原始字节的 SHA-256。发布归档副本的 [SHA256SUMS](SHA256SUMS) 从 Git 仓库根目录用 `shasum -a 256 -c research/archive/SHA256SUMS` 核对。从原工作树运行原稿中的实验命令时，对应的迁移后工作目录是 [worktree/](worktree/)。

The final column gives the SHA-256 of the original source bytes. Run `shasum -a 256 -c research/archive/SHA256SUMS` from the repository root to verify the archived copies. Run commands documented in the archived protocols from [worktree/](worktree/).

## 当前原稿逐项对应 / Working-tree mapping

本地快照对照最终本地检查点的完整树，43 个路径及内容均一致。原 README 的代理资料链接改到更名后的文件，另附保留原始链接文字的精确原稿。原 `AGENTS.md` 以 `AGENT_GUIDELINES.md` 存档，避免被识别为活动指令。团队和角色原稿用于记录当时的科研分工。

All 43 paths and contents match the last local checkpoint tree. The rendered README points to the renamed historical agent guidelines. Its exact source remains available separately. Team and role files document the historical research division of labor.

| 本地来源 / Local source | 当时状态 / Source state | 档案或发布对照 / Archive and published comparison | 本地 SHA-256 / Source SHA-256 |
| --- | --- | --- | --- |
| `.gitignore` | 已提交 / Tracked | [`worktree/.gitignore`](worktree/.gitignore) | `cf237c7aff44efbe6e502e645c3e06da03a69d7bdeb43392108ef3348143417e` |
| `AGENTS.md` | 已提交 / Tracked | [`worktree/AGENT_GUIDELINES.md`](worktree/AGENT_GUIDELINES.md) | `f5afd37a8113e29ce16abcc9b9f456c04d5f5c8e55b337a4c363ac82de0cf58f` |
| `README.md` | 本地修改 / Modified | [`worktree/README.md`](worktree/README.md)（入口链接调整）<br>[`original/README.md.txt`](original/README.md.txt)（原字节） | `a9ddf6d740c6c6e3b43a2b3f095ffb309be4a9cfafd32679b2f6d9c24fea41ee` |
| `analysis/README.md` | 已提交 / Tracked | [`worktree/analysis/README.md`](worktree/analysis/README.md) | `ce97c95a4f93d7238ae79dbdb6340b1961e5ff707b314da2092c3ffbeb1d67c8` |
| `architecture/DATABASE_BODY.md` | 本地修改 / Modified | [`worktree/architecture/DATABASE_BODY.md`](worktree/architecture/DATABASE_BODY.md) | `177f9297a02bad9b8bc96032dd82cf25d3f6a746f52e084ad973bb8ff567d9ce` |
| `architecture/DECISIONS.md` | 已提交 / Tracked | [`worktree/architecture/DECISIONS.md`](worktree/architecture/DECISIONS.md) | `b654442905e4291f81846e6f13f13211ce66a6b396d269e5f70fbbaa7964aeab` |
| `architecture/INTELLIGENCE_LAKE.md` | 已提交 / Tracked | [`worktree/architecture/INTELLIGENCE_LAKE.md`](worktree/architecture/INTELLIGENCE_LAKE.md) | `df2ed98806156f9e9358e50a9a76fa44ab7478f053654676c8951b533fc7bee5` |
| `architecture/INTELLIGENCE_PRODUCT.md` | 已提交 / Tracked | [`worktree/architecture/INTELLIGENCE_PRODUCT.md`](worktree/architecture/INTELLIGENCE_PRODUCT.md) | `4f4f54aed0bae432e64369390dfdaf274c9039da80feac451783210a1ee4dc05` |
| `architecture/NEURAL_PLASTICITY.md` | 已提交 / Tracked | [`worktree/architecture/NEURAL_PLASTICITY.md`](worktree/architecture/NEURAL_PLASTICITY.md) | `263793637ba1744c56026fbc3c9dcf43afebdfade6e5325319d0d4b8987d934d` |
| `architecture/RUNTIME.md` | 已提交 / Tracked | [`worktree/architecture/RUNTIME.md`](worktree/architecture/RUNTIME.md) | `0d582184c765235703aa802ae83c5689e5a81e15065296c542ff9da90e0e2c17` |
| `collaboration/CURRENT_FOCUS.md` | 本地修改 / Modified | [`worktree/collaboration/CURRENT_FOCUS.md`](worktree/collaboration/CURRENT_FOCUS.md) | `e58a25e75d039f139900491ad527555419cb6980083ee04e659736dec5bdc7b7` |
| `collaboration/PROTOCOL.md` | 已提交 / Tracked | [`worktree/collaboration/PROTOCOL.md`](worktree/collaboration/PROTOCOL.md) | `25141a401d8dd39f5bb52c30ba861c6839b95e58972f1a46d63c14b9c00a56ae` |
| `collaboration/TEAM.md` | 已提交 / Tracked | [`worktree/collaboration/TEAM.md`](worktree/collaboration/TEAM.md) | `ab318061d90302128666fdee57ccefda5e53072d8c234f8d7634d1a9ae1bbe52` |
| `collaboration/roles/RESEARCHER.md` | 已提交 / Tracked | [`worktree/collaboration/roles/RESEARCHER.md`](worktree/collaboration/roles/RESEARCHER.md) | `93efe4d96d7dd626a9974fafc73f08092612c0c2f3193e9a6c6009a7abf2b7fe` |
| `collaboration/roles/SKEPTIC.md` | 已提交 / Tracked | [`worktree/collaboration/roles/SKEPTIC.md`](worktree/collaboration/roles/SKEPTIC.md) | `6661ab166eb3dd3936eae662260585c7d4aa199704c6b4cdf4887996c0b90aa3` |
| `data/README.md` | 已提交 / Tracked | [`worktree/data/README.md`](worktree/data/README.md) | `6d40cd99ce56091fe0559fc15f9ede4e748d32fc7627c9fe06120f43b4852a58` |
| `engine/README.md` | 已提交 / Tracked | [`worktree/engine/README.md`](worktree/engine/README.md) | `44532da49cfa8dddce502d3d6c8ced98217329453740706474fb30bd078e5fa1` |
| `experiments/EXP001-perceptron/README.md` | 本地修改 / Modified | [`worktree/experiments/EXP001-perceptron/README.md`](worktree/experiments/EXP001-perceptron/README.md) | `eaee4e083f23f7e267358307f684960f22b7d0dfb90be75613b394b1bb80e466` |
| `experiments/README.md` | 本地修改 / Modified | [`worktree/experiments/README.md`](worktree/experiments/README.md) | `2d97e761d9a6f1450d07334bbd521b0d5a53cc0e58cbfe2cc3e8e58054841516` |
| `experiments/TEMPLATE.md` | 已提交 / Tracked | [`worktree/experiments/TEMPLATE.md`](worktree/experiments/TEMPLATE.md) | `b835227d9466585099dcad14e2e2150762fe5f77b4fb9defb421efc11e2e196a` |
| `experiments/sql-attention/README.md` | 未跟踪 / Untracked | [`worktree/experiments/sql-attention/README.md`](worktree/experiments/sql-attention/README.md)<br>[main 发布稿，字节不同](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/001-next-character/README.md) | `7965a8d04d1d26a0760a918591ca25fbe8db40267312e1479492724fdfcf8ead` |
| `experiments/sql-attention/run.py` | 未跟踪 / Untracked | [`worktree/experiments/sql-attention/run.py`](worktree/experiments/sql-attention/run.py)<br>[main 同字节](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/001-next-character/code/run.py) | `a3cc7e55ce74cd2644ac0f00a94baa5256bd0153e9f569f7e26e7c6ebe08ac37` |
| `experiments/sql-attention/schema.sql` | 未跟踪 / Untracked | [`worktree/experiments/sql-attention/schema.sql`](worktree/experiments/sql-attention/schema.sql)<br>[main 同字节](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/001-next-character/code/schema.sql) | `23f0bf2b9f2582a75248aacd5b91ffb4ae2ee98f031822c5db3108616e7dae47` |
| `experiments/sql-attention/step.sql` | 未跟踪 / Untracked | [`worktree/experiments/sql-attention/step.sql`](worktree/experiments/sql-attention/step.sql)<br>[main 同字节](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/001-next-character/code/step.sql) | `9f65920f80f522e8c724e2926e9d4dd54a9c3f0890d6db22473da5900597a2a3` |
| `experiments/sql-perceptron/DIAGNOSTIC.md` | 未跟踪 / Untracked | [`worktree/experiments/sql-perceptron/DIAGNOSTIC.md`](worktree/experiments/sql-perceptron/DIAGNOSTIC.md)<br>[main 同字节](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/002-the-negative-side/DIAGNOSTIC.md) | `ffc1dcdef657c916f59b25880fdd703794b23c9fc8fabf69415e9937cd1c7c6c` |
| `experiments/sql-perceptron/README.md` | 未跟踪 / Untracked | [`worktree/experiments/sql-perceptron/README.md`](worktree/experiments/sql-perceptron/README.md)<br>[main 发布稿，字节不同](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/002-the-negative-side/README.md) | `decc4d90aa9c7ddeeead7bd377aa6e149043218748166fcb1be00e5b48ec4e8d` |
| `experiments/sql-perceptron/diagnostic.sql` | 未跟踪 / Untracked | [`worktree/experiments/sql-perceptron/diagnostic.sql`](worktree/experiments/sql-perceptron/diagnostic.sql)<br>[main 同字节](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/002-the-negative-side/code/diagnostic.sql) | `32682ed0e4692dc25cafd7353d108879243b1c6b9166fa4ea1eb2b2b22f9255d` |
| `experiments/sql-perceptron/report.html` | 未跟踪 / Untracked | [`worktree/experiments/sql-perceptron/report.html`](worktree/experiments/sql-perceptron/report.html)<br>[main 同字节](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/002-the-negative-side/code/report.html) | `2396938a6ec4766abf0839a77d649ccb972c66054614ffd70537d34c6cc89f1c` |
| `experiments/sql-perceptron/report.py` | 未跟踪 / Untracked | [`worktree/experiments/sql-perceptron/report.py`](worktree/experiments/sql-perceptron/report.py)<br>[main 同字节](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/002-the-negative-side/code/report.py) | `e519bd67ec5ba82bb6331004f3a9434b99a80aa757bf88cce417a89ac30f5f58` |
| `experiments/sql-perceptron/run.py` | 未跟踪 / Untracked | [`worktree/experiments/sql-perceptron/run.py`](worktree/experiments/sql-perceptron/run.py)<br>[main 同字节](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/002-the-negative-side/code/run.py) | `81e46cadbf912062f281e631b418321d07ad3d53acacbb458098cf2ab3ca6c26` |
| `experiments/sql-perceptron/schema.sql` | 未跟踪 / Untracked | [`worktree/experiments/sql-perceptron/schema.sql`](worktree/experiments/sql-perceptron/schema.sql)<br>[main 同字节](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/002-the-negative-side/code/schema.sql) | `9c71f34fbd131f19d2b43425e0bdfd7259e1bbbf543fe4c98f42bdfca053c880` |
| `learning/README.md` | 已提交 / Tracked | [`worktree/learning/README.md`](worktree/learning/README.md) | `36be4b155b9c3d6980954af37aa8722f17eb858881021071043c135ca6f50982` |
| `notebooks/README.md` | 已提交 / Tracked | [`worktree/notebooks/README.md`](worktree/notebooks/README.md) | `89d270d7d320dc080d9ba6fbbd0dc40afda9182f2c2ce34f6e93561a6cc17655` |
| `research/CHAPTER_01_DATABASE_BODY.md` | 未跟踪 / Untracked | [`worktree/research/CHAPTER_01_DATABASE_BODY.md`](worktree/research/CHAPTER_01_DATABASE_BODY.md) | `b3490f301fde78a0a54dd27dfb4d3b791d1df874b75a8925775a64261be4ca1d` |
| `research/FIRST_PRINCIPLES.md` | 已提交 / Tracked | [`worktree/research/FIRST_PRINCIPLES.md`](worktree/research/FIRST_PRINCIPLES.md) | `772dfee9d79a78f71be892dcbafb41270f8d8bb78533c49e191078d929941ec0` |
| `research/GLOSSARY.md` | 已提交 / Tracked | [`worktree/research/GLOSSARY.md`](worktree/research/GLOSSARY.md) | `fec8ef74ca055b647786f5756990a06622686111d715c58409558a02ea921bc8` |
| `research/HYPOTHESES.md` | 已提交 / Tracked | [`worktree/research/HYPOTHESES.md`](worktree/research/HYPOTHESES.md) | `f4aee9a9d8f723ffda5e7039f71a5b120e412e4415a6829ff669b4c42cfe62df` |
| `research/JOURNAL.md` | 本地修改 / Modified | [`worktree/research/JOURNAL.md`](worktree/research/JOURNAL.md) | `18565db1334733428aeb6d0752ec4e48c699c2db2da3145e1e3bff874051dd48` |
| `research/LEARNING_ROADMAP.md` | 已提交 / Tracked | [`worktree/research/LEARNING_ROADMAP.md`](worktree/research/LEARNING_ROADMAP.md) | `f8b3243711e29a663d76a70af3fb47e37afff8c7cebd7a21a09b2c7fad462ebe` |
| `research/QUESTIONS.md` | 已提交 / Tracked | [`worktree/research/QUESTIONS.md`](worktree/research/QUESTIONS.md) | `3fbc9ddd68471376880656859876fae680a40b9dd6fbab9fb379eaee5b954422` |
| `research/REFERENCES.md` | 已提交 / Tracked | [`worktree/research/REFERENCES.md`](worktree/research/REFERENCES.md) | `a8bcf6f71246f56b361a9f23de6b3c264781685eaab02c11dd67b6402aee1345` |
| `research/VISION.md` | 已提交 / Tracked | [`worktree/research/VISION.md`](worktree/research/VISION.md) | `62a92eeba3f14e7df722a34ee0c2d91129a12c2c643d26b61b33fef51ac45da4` |
| `research/reviews/.gitkeep` | 已提交 / Tracked | [`worktree/research/reviews/.gitkeep`](worktree/research/reviews/.gitkeep) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

## 实验复用与差异 / Published experiment comparisons

对固定 main 版本 `745d264` 的逐文件比较找到 **9 项字节一致**。这些文件也保留在原路径下，方便用原命令执行和解析相对链接。发布版 [001 原始行与运行记录](https://github.com/tianzelabs/SKIT/tree/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/001-next-character/artifacts) 和 [002 原始行、运行记录与离线回放](https://github.com/tianzelabs/SKIT/tree/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/002-the-negative-side/artifacts) 用固定版本引用。发布版复现指南与研究原协议各自保留。

**9 files** match pinned main byte for byte and are also present at their original relative paths in the archive. Published raw rows, run logs, and replay are available via the pinned links above. The published reproduction guides and the original local protocols remain available.

下表比较独立的固定 product 版本 `0019f55`。本地版报告导出器要求先安装诊断 SQL，product 的导出器使用内存副本安装诊断。两个 HTML 模板也不同。各自保留在所在版本。

The pinned product exporter loads the diagnostic on an in-memory copy, while the archived local exporter expects the diagnostic to have been loaded. The HTML templates also differ.

| 本地路径 / Local path | product 字节比较 / Product byte comparison | product SHA-256 |
| --- | --- | --- |
| [`experiments/sql-attention/README.md`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-attention/README.md) | 不同 / Different | `d88ea3113d52609d2229434a5a4a3cd94374e9988d213519e9302d7cf22a2126` |
| [`experiments/sql-attention/run.py`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-attention/run.py) | 一致 / Equal | `a3cc7e55ce74cd2644ac0f00a94baa5256bd0153e9f569f7e26e7c6ebe08ac37` |
| [`experiments/sql-attention/schema.sql`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-attention/schema.sql) | 一致 / Equal | `23f0bf2b9f2582a75248aacd5b91ffb4ae2ee98f031822c5db3108616e7dae47` |
| [`experiments/sql-attention/step.sql`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-attention/step.sql) | 一致 / Equal | `9f65920f80f522e8c724e2926e9d4dd54a9c3f0890d6db22473da5900597a2a3` |
| [`experiments/sql-perceptron/DIAGNOSTIC.md`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-perceptron/DIAGNOSTIC.md) | 一致 / Equal | `ffc1dcdef657c916f59b25880fdd703794b23c9fc8fabf69415e9937cd1c7c6c` |
| [`experiments/sql-perceptron/README.md`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-perceptron/README.md) | 不同 / Different | `f574ca0bf974637b519404a9918d1205df7650a010854386a33771c8f06911a2` |
| [`experiments/sql-perceptron/diagnostic.sql`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-perceptron/diagnostic.sql) | 一致 / Equal | `32682ed0e4692dc25cafd7353d108879243b1c6b9166fa4ea1eb2b2b22f9255d` |
| [`experiments/sql-perceptron/report.html`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-perceptron/report.html) | 不同 / Different | `e5d2fb03c246bc508147f39e3d5279343612a2be23a112b3573c1672009529fb` |
| [`experiments/sql-perceptron/report.py`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-perceptron/report.py) | 不同 / Different | `10aa193ee03093050e1be8fecad5ebd055f26967d5eb112ac32e318e5c1d1baf` |
| [`experiments/sql-perceptron/run.py`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-perceptron/run.py) | 一致 / Equal | `81e46cadbf912062f281e631b418321d07ad3d53acacbb458098cf2ab3ca6c26` |
| [`experiments/sql-perceptron/schema.sql`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-perceptron/schema.sql) | 一致 / Equal | `9c71f34fbd131f19d2b43425e0bdfd7259e1bbbf543fe4c98f42bdfca053c880` |

## 历史原稿 / Earlier versions

检查了本地分支和所有可达检查点，共 12 个提交、7 种树。空的起点树重复两次，后续阶段如下。表中列出每条路径所有不同于工作树的独立字节版本。同一字节版本只保存一次。历史 Markdown 以 `.md.txt` 供直接查看，以原始 Markdown 文字呈现，保留当时相对路径写法。最后一列把读者带回链接可用的工作树。

Twelve reachable commits contain seven distinct trees. Two refs share the empty starting tree. The table lists every distinct prior version of a path whose bytes differ from the working tree. Each version is stored once as readable verbatim text. The last column leads to its working-tree counterpart with navigable links.

| 阶段 / Stage | 含义 / Context |
| --- | --- |
| 01-proposal | 最初研究脚手架和待评审 EXP001 / Initial scaffold and proposed EXP001 |
| 02-reviewed | EXP001 评审无阻塞，明确留出集仅缩放、记录分数 / Review clears protocol, narrows scale-only holdout claim and specifies scoring |
| 03-approved | 获批启动，保留人类手算及实现待办 / Launch approved, human hand calculation and implementation pending |
| 04-perceptron | SQL 感知机原型 / SQL perceptron prototype |
| 05-directional-diagnostic | 方向诊断和 HTML 回放 / Directional diagnostic and HTML replay |
| 06-attention | 单头注意力、关系计算草案及数据库身体焦点，四个检查点同一树 / Attention, relational draft and database-body focus, shared by four checkpoints |

| 来源 / Source path | 原字节稿 / Exact earlier version | 出现于 / Present at | SHA-256 | 工作树 / Working tree |
| --- | --- | --- | --- | --- |
| `README.md` | [`versions/04-perceptron/README.md.txt`](versions/04-perceptron/README.md.txt) | 04-perceptron, 05-directional-diagnostic | `05a7f1bb8121c8bd1dd39f16af0f5509093aca2971ea8710c998512e38d3bfa6` | [`worktree/README.md`](worktree/README.md) |
| `README.md` | [`versions/01-proposal/README.md.txt`](versions/01-proposal/README.md.txt) | 01-proposal, 02-reviewed | `224c37181ed5763cb4483961c817ca3be5c6b6b8102f0ad34ffa2314021646bc` | [`worktree/README.md`](worktree/README.md) |
| `README.md` | [`versions/03-approved/README.md.txt`](versions/03-approved/README.md.txt) | 03-approved | `7eb9349c95839cb2456065a8cc847719d47d7d125eed90d76373abea1c124dab` | [`worktree/README.md`](worktree/README.md) |
| `architecture/DATABASE_BODY.md` | [`versions/01-proposal/architecture/DATABASE_BODY.md.txt`](versions/01-proposal/architecture/DATABASE_BODY.md.txt) | 01-proposal, 02-reviewed, 03-approved, 04-perceptron, 05-directional-diagnostic | `6dd1b8545f3fc10fb4eda1ab7a98e21a5dd6255bbff00df8b56a2eb6c9571f6b` | [`worktree/architecture/DATABASE_BODY.md`](worktree/architecture/DATABASE_BODY.md) |
| `collaboration/CURRENT_FOCUS.md` | [`versions/03-approved/collaboration/CURRENT_FOCUS.md.txt`](versions/03-approved/collaboration/CURRENT_FOCUS.md.txt) | 03-approved | `2cb1a075c2b53f2c6c67e792775ee0aea8b2cd58061066a7dc6320e342b50859` | [`worktree/collaboration/CURRENT_FOCUS.md`](worktree/collaboration/CURRENT_FOCUS.md) |
| `collaboration/CURRENT_FOCUS.md` | [`versions/04-perceptron/collaboration/CURRENT_FOCUS.md.txt`](versions/04-perceptron/collaboration/CURRENT_FOCUS.md.txt) | 04-perceptron, 05-directional-diagnostic | `6d770546dc0414a4dd40b807f2ff61464e994bdb0bb814f66e5fa380cefe0ee0` | [`worktree/collaboration/CURRENT_FOCUS.md`](worktree/collaboration/CURRENT_FOCUS.md) |
| `collaboration/CURRENT_FOCUS.md` | [`versions/01-proposal/collaboration/CURRENT_FOCUS.md.txt`](versions/01-proposal/collaboration/CURRENT_FOCUS.md.txt) | 01-proposal, 02-reviewed | `b3c83667141468fde4b90a70f53ef5ed582ad198a96f18a55861c60e16aacea0` | [`worktree/collaboration/CURRENT_FOCUS.md`](worktree/collaboration/CURRENT_FOCUS.md) |
| `experiments/EXP001-perceptron/README.md` | [`versions/01-proposal/experiments/EXP001-perceptron/README.md.txt`](versions/01-proposal/experiments/EXP001-perceptron/README.md.txt) | 01-proposal | `87f0cf9f780c92b49331a4fdfb728cfbed23cac4d94f3761235d6733cf669a32` | [`worktree/experiments/EXP001-perceptron/README.md`](worktree/experiments/EXP001-perceptron/README.md) |
| `experiments/EXP001-perceptron/README.md` | [`versions/02-reviewed/experiments/EXP001-perceptron/README.md.txt`](versions/02-reviewed/experiments/EXP001-perceptron/README.md.txt) | 02-reviewed | `dea5245172f2b0b36ae1902e424e1e3221b7265ac0034ee669ad331645cb521a` | [`worktree/experiments/EXP001-perceptron/README.md`](worktree/experiments/EXP001-perceptron/README.md) |
| `experiments/README.md` | [`versions/01-proposal/experiments/README.md.txt`](versions/01-proposal/experiments/README.md.txt) | 01-proposal, 02-reviewed | `5b2ae712cdb0f129958bb8ae3a0241cb273d4507b051b301618a754a4f6a2382` | [`worktree/experiments/README.md`](worktree/experiments/README.md) |
| `experiments/README.md` | [`versions/03-approved/experiments/README.md.txt`](versions/03-approved/experiments/README.md.txt) | 03-approved | `9336d7e9491c93689aebc3c4f85c7eb19da9c397d227822a01db32dbcff9e3d8` | [`worktree/experiments/README.md`](worktree/experiments/README.md) |
| `experiments/README.md` | [`versions/04-perceptron/experiments/README.md.txt`](versions/04-perceptron/experiments/README.md.txt) | 04-perceptron, 05-directional-diagnostic | `c37b7cd724067519160f6542a4c9e752a289a9f887ae71ec55f6ceb3ccaacb52` | [`worktree/experiments/README.md`](worktree/experiments/README.md) |
| `experiments/sql-perceptron/README.md` | [`versions/04-perceptron/experiments/sql-perceptron/README.md.txt`](versions/04-perceptron/experiments/sql-perceptron/README.md.txt) | 04-perceptron | `b968588ee68ceec49391cd9e98c18a37518473ef28dd0529d8ebc1e58019065d` | [`worktree/experiments/sql-perceptron/README.md`](worktree/experiments/sql-perceptron/README.md) |
| `research/JOURNAL.md` | [`versions/01-proposal/research/JOURNAL.md.txt`](versions/01-proposal/research/JOURNAL.md.txt) | 01-proposal, 02-reviewed | `c60f0837583e97e5dcdc7309b25a4f4253403aadbc33fa85af378c2ff8e178f0` | [`worktree/research/JOURNAL.md`](worktree/research/JOURNAL.md) |

## 评审、脱敏与排除 / Review, redaction and exclusions

- [迁移前本地架构核对报告](reviews/skit-local-architecture-review.zh.md) 来自独立附件。仅以 `[local SKIT working tree]` 替换一处个人绝对路径。脱敏发布版 SHA-256 为 `611926103bfe11afa165397dea38e6cb2c98677a3cb5e411d97c33dd05bab8ad`。原工作树的评审目录只有空占位 [`.gitkeep`](worktree/research/reviews/.gitkeep)。EXP001 当时的评审结论见[研究日志](worktree/research/JOURNAL.md)和[协议历史稿](versions/02-reviewed/experiments/EXP001-perceptron/README.md.txt)。
- `.DS_Store`、`experiments/.DS_Store` 和 Git 元数据中的系统目录缓存与研究内容无关，留在本地保全副本。原 `.gitignore` 作为工作树原文件保留。
- 本地 `.git/`、Orca 引用和日志、配置、原提交身份与邮箱留在私有备份。公开归档以 GitHub main 为祖先。
- 私人讨论、其它 Orca 会话或附件、个人环境配置、密钥以及临时运行数据库和生成文件均留在本地或原发布位置。本次复现的输出摘要见[研究现状](../STATUS.md)。固定发布记录见上方实验链接。
- 后来的六项原理指向 [PR #1](https://github.com/tianzelabs/SKIT/pull/1) 与 [PR #2](https://github.com/tianzelabs/SKIT/pull/2)，由其各自提案保管。范围限于 SKIT 源材料。

The attached review has one local path redacted. The original review directory was an empty placeholder. Finder caches, local Git and Orca metadata, identities, private discussions, unrelated attachments, credentials and transient databases stay outside the published archive. The six later principles are available from their separate proposals.
