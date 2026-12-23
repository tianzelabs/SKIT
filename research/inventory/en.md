# Migration Provenance and Integrity

[中文](zh.md) · [Research](../README.md)

The working tree now maps the local research documents directly to [research/](../README.md) and its sibling work directories into that directory. The inventory below documents the earlier archival import. For the evidence recorded at that migration, see the [historical status](../status/en.md).

The local working tree covers **43 paths**. Of these, 25 match the local HEAD, 6 are tracked edits and 12 are untracked. The archive also carries **14 earlier versions** and **one pre-migration review**. The last column gives the SHA-256 of the original source bytes. The exact original README is preserved separately. The rendered copy points to the renamed historical agent guidelines. All 43 working-tree paths and contents match the last local checkpoint tree.

Run `shasum -a 256 -c research/archive/SHA256SUMS` from the repository root to verify [64 archive hashes](../archive/SHA256SUMS). To run the original protocols, start in the [archived working tree](../archive/worktree/).

## Working-tree mapping

| Local source | Source state | Archive and published comparison | Source SHA-256 |
| --- | --- | --- | --- |
| `.gitignore` | Tracked | [`worktree/.gitignore`](../archive/worktree/.gitignore) | `cf237c7aff44efbe6e502e645c3e06da03a69d7bdeb43392108ef3348143417e` |
| `AGENTS.md` | Tracked | [`worktree/AGENT_GUIDELINES.md`](../archive/worktree/AGENT_GUIDELINES.md) | `f5afd37a8113e29ce16abcc9b9f456c04d5f5c8e55b337a4c363ac82de0cf58f` |
| `README.md` | Modified | [`worktree/README.md`](../archive/worktree/README.md) (navigation link updated)<br>[`original/README.md.txt`](../archive/original/README.md.txt) (exact bytes) | `a9ddf6d740c6c6e3b43a2b3f095ffb309be4a9cfafd32679b2f6d9c24fea41ee` |
| `analysis/README.md` | Tracked | [`worktree/analysis/README.md`](../archive/worktree/analysis/README.md) | `ce97c95a4f93d7238ae79dbdb6340b1961e5ff707b314da2092c3ffbeb1d67c8` |
| `architecture/DATABASE_BODY.md` | Modified | [`worktree/architecture/DATABASE_BODY.md`](../archive/worktree/architecture/DATABASE_BODY.md) | `177f9297a02bad9b8bc96032dd82cf25d3f6a746f52e084ad973bb8ff567d9ce` |
| `architecture/DECISIONS.md` | Tracked | [`worktree/architecture/DECISIONS.md`](../archive/worktree/architecture/DECISIONS.md) | `b654442905e4291f81846e6f13f13211ce66a6b396d269e5f70fbbaa7964aeab` |
| `architecture/INTELLIGENCE_LAKE.md` | Tracked | [`worktree/architecture/INTELLIGENCE_LAKE.md`](../archive/worktree/architecture/INTELLIGENCE_LAKE.md) | `df2ed98806156f9e9358e50a9a76fa44ab7478f053654676c8951b533fc7bee5` |
| `architecture/INTELLIGENCE_PRODUCT.md` | Tracked | [`worktree/architecture/INTELLIGENCE_PRODUCT.md`](../archive/worktree/architecture/INTELLIGENCE_PRODUCT.md) | `4f4f54aed0bae432e64369390dfdaf274c9039da80feac451783210a1ee4dc05` |
| `architecture/NEURAL_PLASTICITY.md` | Tracked | [`worktree/architecture/NEURAL_PLASTICITY.md`](../archive/worktree/architecture/NEURAL_PLASTICITY.md) | `263793637ba1744c56026fbc3c9dcf43afebdfade6e5325319d0d4b8987d934d` |
| `architecture/RUNTIME.md` | Tracked | [`worktree/architecture/RUNTIME.md`](../archive/worktree/architecture/RUNTIME.md) | `0d582184c765235703aa802ae83c5689e5a81e15065296c542ff9da90e0e2c17` |
| `collaboration/CURRENT_FOCUS.md` | Modified | [`worktree/collaboration/CURRENT_FOCUS.md`](../archive/worktree/collaboration/CURRENT_FOCUS.md) | `e58a25e75d039f139900491ad527555419cb6980083ee04e659736dec5bdc7b7` |
| `collaboration/PROTOCOL.md` | Tracked | [`worktree/collaboration/PROTOCOL.md`](../archive/worktree/collaboration/PROTOCOL.md) | `25141a401d8dd39f5bb52c30ba861c6839b95e58972f1a46d63c14b9c00a56ae` |
| `collaboration/TEAM.md` | Tracked | [`worktree/collaboration/TEAM.md`](../archive/worktree/collaboration/TEAM.md) | `ab318061d90302128666fdee57ccefda5e53072d8c234f8d7634d1a9ae1bbe52` |
| `collaboration/roles/RESEARCHER.md` | Tracked | [`worktree/collaboration/roles/RESEARCHER.md`](../archive/worktree/collaboration/roles/RESEARCHER.md) | `93efe4d96d7dd626a9974fafc73f08092612c0c2f3193e9a6c6009a7abf2b7fe` |
| `collaboration/roles/SKEPTIC.md` | Tracked | [`worktree/collaboration/roles/SKEPTIC.md`](../archive/worktree/collaboration/roles/SKEPTIC.md) | `6661ab166eb3dd3936eae662260585c7d4aa199704c6b4cdf4887996c0b90aa3` |
| `data/README.md` | Tracked | [`worktree/data/README.md`](../archive/worktree/data/README.md) | `6d40cd99ce56091fe0559fc15f9ede4e748d32fc7627c9fe06120f43b4852a58` |
| `engine/README.md` | Tracked | [`worktree/engine/README.md`](../archive/worktree/engine/README.md) | `44532da49cfa8dddce502d3d6c8ced98217329453740706474fb30bd078e5fa1` |
| `experiments/EXP001-perceptron/README.md` | Modified | [`worktree/experiments/EXP001-perceptron/README.md`](../archive/worktree/experiments/EXP001-perceptron/README.md) | `eaee4e083f23f7e267358307f684960f22b7d0dfb90be75613b394b1bb80e466` |
| `experiments/README.md` | Modified | [`worktree/experiments/README.md`](../archive/worktree/experiments/README.md) | `2d97e761d9a6f1450d07334bbd521b0d5a53cc0e58cbfe2cc3e8e58054841516` |
| `experiments/TEMPLATE.md` | Tracked | [`worktree/experiments/TEMPLATE.md`](../archive/worktree/experiments/TEMPLATE.md) | `b835227d9466585099dcad14e2e2150762fe5f77b4fb9defb421efc11e2e196a` |
| `experiments/sql-attention/README.md` | Untracked | [`worktree/experiments/sql-attention/README.md`](../archive/worktree/experiments/sql-attention/README.md)<br>[different published main version](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/001-next-character/README.md) | `7965a8d04d1d26a0760a918591ca25fbe8db40267312e1479492724fdfcf8ead` |
| `experiments/sql-attention/run.py` | Untracked | [`worktree/experiments/sql-attention/run.py`](../archive/worktree/experiments/sql-attention/run.py)<br>[byte-identical main file](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/001-next-character/code/run.py) | `a3cc7e55ce74cd2644ac0f00a94baa5256bd0153e9f569f7e26e7c6ebe08ac37` |
| `experiments/sql-attention/schema.sql` | Untracked | [`worktree/experiments/sql-attention/schema.sql`](../archive/worktree/experiments/sql-attention/schema.sql)<br>[byte-identical main file](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/001-next-character/code/schema.sql) | `23f0bf2b9f2582a75248aacd5b91ffb4ae2ee98f031822c5db3108616e7dae47` |
| `experiments/sql-attention/step.sql` | Untracked | [`worktree/experiments/sql-attention/step.sql`](../archive/worktree/experiments/sql-attention/step.sql)<br>[byte-identical main file](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/001-next-character/code/step.sql) | `9f65920f80f522e8c724e2926e9d4dd54a9c3f0890d6db22473da5900597a2a3` |
| `experiments/sql-perceptron/DIAGNOSTIC.md` | Untracked | [`worktree/experiments/sql-perceptron/DIAGNOSTIC.md`](../archive/worktree/experiments/sql-perceptron/DIAGNOSTIC.md)<br>[byte-identical main file](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/002-the-negative-side/DIAGNOSTIC.md) | `ffc1dcdef657c916f59b25880fdd703794b23c9fc8fabf69415e9937cd1c7c6c` |
| `experiments/sql-perceptron/README.md` | Untracked | [`worktree/experiments/sql-perceptron/README.md`](../archive/worktree/experiments/sql-perceptron/README.md)<br>[different published main version](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/002-the-negative-side/README.md) | `decc4d90aa9c7ddeeead7bd377aa6e149043218748166fcb1be00e5b48ec4e8d` |
| `experiments/sql-perceptron/diagnostic.sql` | Untracked | [`worktree/experiments/sql-perceptron/diagnostic.sql`](../archive/worktree/experiments/sql-perceptron/diagnostic.sql)<br>[byte-identical main file](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/002-the-negative-side/code/diagnostic.sql) | `32682ed0e4692dc25cafd7353d108879243b1c6b9166fa4ea1eb2b2b22f9255d` |
| `experiments/sql-perceptron/report.html` | Untracked | [`worktree/experiments/sql-perceptron/report.html`](../archive/worktree/experiments/sql-perceptron/report.html)<br>[byte-identical main file](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/002-the-negative-side/code/report.html) | `2396938a6ec4766abf0839a77d649ccb972c66054614ffd70537d34c6cc89f1c` |
| `experiments/sql-perceptron/report.py` | Untracked | [`worktree/experiments/sql-perceptron/report.py`](../archive/worktree/experiments/sql-perceptron/report.py)<br>[byte-identical main file](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/002-the-negative-side/code/report.py) | `e519bd67ec5ba82bb6331004f3a9434b99a80aa757bf88cce417a89ac30f5f58` |
| `experiments/sql-perceptron/run.py` | Untracked | [`worktree/experiments/sql-perceptron/run.py`](../archive/worktree/experiments/sql-perceptron/run.py)<br>[byte-identical main file](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/002-the-negative-side/code/run.py) | `81e46cadbf912062f281e631b418321d07ad3d53acacbb458098cf2ab3ca6c26` |
| `experiments/sql-perceptron/schema.sql` | Untracked | [`worktree/experiments/sql-perceptron/schema.sql`](../archive/worktree/experiments/sql-perceptron/schema.sql)<br>[byte-identical main file](https://github.com/tianzelabs/SKIT/blob/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/002-the-negative-side/code/schema.sql) | `9c71f34fbd131f19d2b43425e0bdfd7259e1bbbf543fe4c98f42bdfca053c880` |
| `learning/README.md` | Tracked | [`worktree/learning/README.md`](../archive/worktree/learning/README.md) | `36be4b155b9c3d6980954af37aa8722f17eb858881021071043c135ca6f50982` |
| `notebooks/README.md` | Tracked | [`worktree/notebooks/README.md`](../archive/worktree/notebooks/README.md) | `89d270d7d320dc080d9ba6fbbd0dc40afda9182f2c2ce34f6e93561a6cc17655` |
| `research/CHAPTER_01_DATABASE_BODY.md` | Untracked | [`worktree/research/CHAPTER_01_DATABASE_BODY.md`](../archive/worktree/research/CHAPTER_01_DATABASE_BODY.md) | `b3490f301fde78a0a54dd27dfb4d3b791d1df874b75a8925775a64261be4ca1d` |
| `research/FIRST_PRINCIPLES.md` | Tracked | [`worktree/research/FIRST_PRINCIPLES.md`](../archive/worktree/research/FIRST_PRINCIPLES.md) | `772dfee9d79a78f71be892dcbafb41270f8d8bb78533c49e191078d929941ec0` |
| `research/GLOSSARY.md` | Tracked | [`worktree/research/GLOSSARY.md`](../archive/worktree/research/GLOSSARY.md) | `fec8ef74ca055b647786f5756990a06622686111d715c58409558a02ea921bc8` |
| `research/HYPOTHESES.md` | Tracked | [`worktree/research/HYPOTHESES.md`](../archive/worktree/research/HYPOTHESES.md) | `f4aee9a9d8f723ffda5e7039f71a5b120e412e4415a6829ff669b4c42cfe62df` |
| `research/JOURNAL.md` | Modified | [`worktree/research/JOURNAL.md`](../archive/worktree/research/JOURNAL.md) | `18565db1334733428aeb6d0752ec4e48c699c2db2da3145e1e3bff874051dd48` |
| `research/LEARNING_ROADMAP.md` | Tracked | [`worktree/research/LEARNING_ROADMAP.md`](../archive/worktree/research/LEARNING_ROADMAP.md) | `f8b3243711e29a663d76a70af3fb47e37afff8c7cebd7a21a09b2c7fad462ebe` |
| `research/QUESTIONS.md` | Tracked | [`worktree/research/QUESTIONS.md`](../archive/worktree/research/QUESTIONS.md) | `3fbc9ddd68471376880656859876fae680a40b9dd6fbab9fb379eaee5b954422` |
| `research/REFERENCES.md` | Tracked | [`worktree/research/REFERENCES.md`](../archive/worktree/research/REFERENCES.md) | `a8bcf6f71246f56b361a9f23de6b3c264781685eaab02c11dd67b6402aee1345` |
| `research/VISION.md` | Tracked | [`worktree/research/VISION.md`](../archive/worktree/research/VISION.md) | `62a92eeba3f14e7df722a34ee0c2d91129a12c2c643d26b61b33fef51ac45da4` |
| `research/reviews/.gitkeep` | Tracked | [`worktree/research/reviews/.gitkeep`](../archive/worktree/research/reviews/.gitkeep) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

## Published experiment comparisons

Nine experiment files match the pinned main snapshot byte for byte. Published rows, run logs and replay are available in [001](https://github.com/tianzelabs/SKIT/tree/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/001-next-character/artifacts) and [002](https://github.com/tianzelabs/SKIT/tree/745d2645ab2c7e72dbadc54efc3bd3a758e45c2d/002-the-negative-side/artifacts). The chapter packages move to [Story](../../story/en.md) with their code and artifacts intact.

The table compares the pinned product release. Its exporter loads the diagnostic on an in-memory copy, while the archived version expects the diagnostic to have been loaded. The HTML templates also differ. The maintained English exporter now lives with the [research experiments](../experiments/sql-perceptron/README.md).

| Path | Product byte comparison | Product SHA-256 |
| --- | --- | --- |
| [`experiments/sql-attention/README.md`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-attention/README.md) | Different | `d88ea3113d52609d2229434a5a4a3cd94374e9988d213519e9302d7cf22a2126` |
| [`experiments/sql-attention/run.py`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-attention/run.py) | Equal | `a3cc7e55ce74cd2644ac0f00a94baa5256bd0153e9f569f7e26e7c6ebe08ac37` |
| [`experiments/sql-attention/schema.sql`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-attention/schema.sql) | Equal | `23f0bf2b9f2582a75248aacd5b91ffb4ae2ee98f031822c5db3108616e7dae47` |
| [`experiments/sql-attention/step.sql`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-attention/step.sql) | Equal | `9f65920f80f522e8c724e2926e9d4dd54a9c3f0890d6db22473da5900597a2a3` |
| [`experiments/sql-perceptron/DIAGNOSTIC.md`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-perceptron/DIAGNOSTIC.md) | Equal | `ffc1dcdef657c916f59b25880fdd703794b23c9fc8fabf69415e9937cd1c7c6c` |
| [`experiments/sql-perceptron/README.md`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-perceptron/README.md) | Different | `f574ca0bf974637b519404a9918d1205df7650a010854386a33771c8f06911a2` |
| [`experiments/sql-perceptron/diagnostic.sql`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-perceptron/diagnostic.sql) | Equal | `32682ed0e4692dc25cafd7353d108879243b1c6b9166fa4ea1eb2b2b22f9255d` |
| [`experiments/sql-perceptron/report.html`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-perceptron/report.html) | Different | `e5d2fb03c246bc508147f39e3d5279343612a2be23a112b3573c1672009529fb` |
| [`experiments/sql-perceptron/report.py`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-perceptron/report.py) | Different | `10aa193ee03093050e1be8fecad5ebd055f26967d5eb112ac32e318e5c1d1baf` |
| [`experiments/sql-perceptron/run.py`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-perceptron/run.py) | Equal | `81e46cadbf912062f281e631b418321d07ad3d53acacbb458098cf2ab3ca6c26` |
| [`experiments/sql-perceptron/schema.sql`](https://github.com/tianzelabs/SKIT/blob/0019f553ae2a8408876cc4c37d936dae45e4ffd2/experiments/sql-perceptron/schema.sql) | Equal | `9c71f34fbd131f19d2b43425e0bdfd7259e1bbbf543fe4c98f42bdfca053c880` |

## Earlier versions

Local refs cover 12 reachable commits and seven distinct trees. Two commits share the empty starting tree. Every earlier version of a path that differs from the working tree is kept as verbatim text. The last column points to the navigable counterpart.

| Stage | Context |
| --- | --- |
| 01-proposal | Initial scaffold and proposed EXP001 | |
| 02-reviewed | Review clears protocol, narrows scale-only holdout claim and specifies scoring | |
| 03-approved | Launch approved, human hand calculation and implementation pending | |
| 04-perceptron | SQL perceptron prototype | |
| 05-directional-diagnostic | Directional diagnostic and HTML replay | |
| 06-attention | Attention, relational draft and database-body focus, shared by four checkpoints | |

| Source path | Exact earlier version | Present at | SHA-256 | Working tree |
| --- | --- | --- | --- | --- |
| `README.md` | [`versions/04-perceptron/README.md.txt`](../archive/versions/04-perceptron/README.md.txt) | 04-perceptron, 05-directional-diagnostic | `05a7f1bb8121c8bd1dd39f16af0f5509093aca2971ea8710c998512e38d3bfa6` | [`worktree/README.md`](../archive/worktree/README.md) |
| `README.md` | [`versions/01-proposal/README.md.txt`](../archive/versions/01-proposal/README.md.txt) | 01-proposal, 02-reviewed | `224c37181ed5763cb4483961c817ca3be5c6b6b8102f0ad34ffa2314021646bc` | [`worktree/README.md`](../archive/worktree/README.md) |
| `README.md` | [`versions/03-approved/README.md.txt`](../archive/versions/03-approved/README.md.txt) | 03-approved | `7eb9349c95839cb2456065a8cc847719d47d7d125eed90d76373abea1c124dab` | [`worktree/README.md`](../archive/worktree/README.md) |
| `architecture/DATABASE_BODY.md` | [`versions/01-proposal/architecture/DATABASE_BODY.md.txt`](../archive/versions/01-proposal/architecture/DATABASE_BODY.md.txt) | 01-proposal, 02-reviewed, 03-approved, 04-perceptron, 05-directional-diagnostic | `6dd1b8545f3fc10fb4eda1ab7a98e21a5dd6255bbff00df8b56a2eb6c9571f6b` | [`worktree/architecture/DATABASE_BODY.md`](../archive/worktree/architecture/DATABASE_BODY.md) |
| `collaboration/CURRENT_FOCUS.md` | [`versions/03-approved/collaboration/CURRENT_FOCUS.md.txt`](../archive/versions/03-approved/collaboration/CURRENT_FOCUS.md.txt) | 03-approved | `2cb1a075c2b53f2c6c67e792775ee0aea8b2cd58061066a7dc6320e342b50859` | [`worktree/collaboration/CURRENT_FOCUS.md`](../archive/worktree/collaboration/CURRENT_FOCUS.md) |
| `collaboration/CURRENT_FOCUS.md` | [`versions/04-perceptron/collaboration/CURRENT_FOCUS.md.txt`](../archive/versions/04-perceptron/collaboration/CURRENT_FOCUS.md.txt) | 04-perceptron, 05-directional-diagnostic | `6d770546dc0414a4dd40b807f2ff61464e994bdb0bb814f66e5fa380cefe0ee0` | [`worktree/collaboration/CURRENT_FOCUS.md`](../archive/worktree/collaboration/CURRENT_FOCUS.md) |
| `collaboration/CURRENT_FOCUS.md` | [`versions/01-proposal/collaboration/CURRENT_FOCUS.md.txt`](../archive/versions/01-proposal/collaboration/CURRENT_FOCUS.md.txt) | 01-proposal, 02-reviewed | `b3c83667141468fde4b90a70f53ef5ed582ad198a96f18a55861c60e16aacea0` | [`worktree/collaboration/CURRENT_FOCUS.md`](../archive/worktree/collaboration/CURRENT_FOCUS.md) |
| `experiments/EXP001-perceptron/README.md` | [`versions/01-proposal/experiments/EXP001-perceptron/README.md.txt`](../archive/versions/01-proposal/experiments/EXP001-perceptron/README.md.txt) | 01-proposal | `87f0cf9f780c92b49331a4fdfb728cfbed23cac4d94f3761235d6733cf669a32` | [`worktree/experiments/EXP001-perceptron/README.md`](../archive/worktree/experiments/EXP001-perceptron/README.md) |
| `experiments/EXP001-perceptron/README.md` | [`versions/02-reviewed/experiments/EXP001-perceptron/README.md.txt`](../archive/versions/02-reviewed/experiments/EXP001-perceptron/README.md.txt) | 02-reviewed | `dea5245172f2b0b36ae1902e424e1e3221b7265ac0034ee669ad331645cb521a` | [`worktree/experiments/EXP001-perceptron/README.md`](../archive/worktree/experiments/EXP001-perceptron/README.md) |
| `experiments/README.md` | [`versions/01-proposal/experiments/README.md.txt`](../archive/versions/01-proposal/experiments/README.md.txt) | 01-proposal, 02-reviewed | `5b2ae712cdb0f129958bb8ae3a0241cb273d4507b051b301618a754a4f6a2382` | [`worktree/experiments/README.md`](../archive/worktree/experiments/README.md) |
| `experiments/README.md` | [`versions/03-approved/experiments/README.md.txt`](../archive/versions/03-approved/experiments/README.md.txt) | 03-approved | `9336d7e9491c93689aebc3c4f85c7eb19da9c397d227822a01db32dbcff9e3d8` | [`worktree/experiments/README.md`](../archive/worktree/experiments/README.md) |
| `experiments/README.md` | [`versions/04-perceptron/experiments/README.md.txt`](../archive/versions/04-perceptron/experiments/README.md.txt) | 04-perceptron, 05-directional-diagnostic | `c37b7cd724067519160f6542a4c9e752a289a9f887ae71ec55f6ceb3ccaacb52` | [`worktree/experiments/README.md`](../archive/worktree/experiments/README.md) |
| `experiments/sql-perceptron/README.md` | [`versions/04-perceptron/experiments/sql-perceptron/README.md.txt`](../archive/versions/04-perceptron/experiments/sql-perceptron/README.md.txt) | 04-perceptron | `b968588ee68ceec49391cd9e98c18a37518473ef28dd0529d8ebc1e58019065d` | [`worktree/experiments/sql-perceptron/README.md`](../archive/worktree/experiments/sql-perceptron/README.md) |
| `research/JOURNAL.md` | [`versions/01-proposal/research/JOURNAL.md.txt`](../archive/versions/01-proposal/research/JOURNAL.md.txt) | 01-proposal, 02-reviewed | `c60f0837583e97e5dcdc7309b25a4f4253403aadbc33fa85af378c2ff8e178f0` | [`worktree/research/JOURNAL.md`](../archive/worktree/research/JOURNAL.md) |

## Integration sources

The six principles, custom engine direction, experiment scope, citations and controls in [#1](https://github.com/tianzelabs/SKIT/pull/1) and [#2](https://github.com/tianzelabs/SKIT/pull/2) are in the [research principles](../principles/en.md). The paper-style summary from #2 is preserved in the [product README at the #3 merge](https://github.com/tianzelabs/SKIT/blob/367d49c9cab126f11bf0e52f2c860155aaf09ef4/product/README.md). These are the exact pre-integration sources.

- [`main-novel-home.md.txt`](../archive/integration/main-novel-home.md.txt) · `6bb48ab636414e720bbddbb4a69cdaceaeb546d54d0c8d16780c0df540688cce`
- [`pr1-novel-home.md.txt`](../archive/integration/pr1-novel-home.md.txt) · `5a34ba75112ca311b58aa082965944bd9ef452329695bbb783c5afce35a21ca0`
- [`pr1-outline.md.txt`](../archive/integration/pr1-outline.md.txt) · `9d7d651a27ffb2b718eb085bc0cd0e7a5365b128463d38febee83fe8b36defb4`
- [`pr2-product-home.md.txt`](../archive/integration/pr2-product-home.md.txt) · `5b46ddb739c87d995f43bc4325a139321b54f2829de94120653eec8087064c11`
- [`pr2-outline.md.txt`](../archive/integration/pr2-outline.md.txt) · `a78008928611a1f6e32e6f4f496f2eb997c5f45b0bc32fa3a1e4b1ac658fbc8a`

## Redaction and exclusions

- The [pre-migration review](../archive/reviews/skit-local-architecture-review.zh.md) came from a separate local attachment. One absolute machine path was replaced. The original review directory held only an [empty placeholder](../archive/worktree/research/reviews/.gitkeep). The original EXP001 review decision is in the [journal](../archive/worktree/research/JOURNAL.md) and [earlier protocol](../archive/versions/02-reviewed/experiments/EXP001-perceptron/README.md.txt).
- Finder caches, including `.DS_Store` and `experiments/.DS_Store`, stayed local. The original `.gitignore` is part of the working-tree archive.
- Local Git and Orca metadata, identities, private discussions, unrelated attachments, credentials and transient databases stay outside the published archive. The pinned chapter records hold the experiment outputs. The published Git history descends from main.
