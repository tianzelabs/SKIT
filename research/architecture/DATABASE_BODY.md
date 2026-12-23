# Database Body

A database might persist both experience and the structures that compute over it. Compare a working database-native mechanism with a reference outside the proposed substrate to test inspectability, persistence, cost, and learning behavior. Which computation belongs inside the database remains an open question.

## State and execution boundaries

Use versioned inputs and parameters to make each computation traceable. A learning step could commit parameter changes, optimizer state, and an audit record atomically. Check the source version at commit time, and use a unique step key so retries cannot apply the same update twice. For replay, capture input, model, and implementation versions, batch order, seeds, and hyperparameters. Isolate inference caches by request and model version.

## GPT 式关系计算设计草案

以运行或请求标识隔离计算行，以独立序列键隔离训练样本。下表是关系表示的候选设计。

| 计算阶段 | 行粒度、键和操作 |
| --- | --- |
| 认字、记位置 | 持久化 `token(seq,pos → token_id)`、词表及分词器版本。位置是序列内的绝对索引。以 `(version,token_id,d)`、`(version,pos,d)` 查词嵌入与位置嵌入，按维相加得到暂存的 `x(seq,pos,d)`。 |
| 做因果注意力 | Q、K、V 权重按 `(version,layer,kind,head,in_dim,out_dim)` 编址，和输入按收缩维 `JOIN`，用 `SUM(x*w)` 做投影。暂存投影以 `(seq,layer,kind,head,pos,d)` 为键。沿同一序列、层和头连接查询位 `i` 与键位 `j`，只保留 `j ≤ i`。聚合得到 `qᵢ·kⱼ/√d_head`，按 `(seq,layer,head,i)` 减最大值、取指数再归一化。用权重乘 V 并按键位求和，合并各头后做输出投影。 |
| 接回残差和 MLP | 暂存键是 `(seq,layer,stage,pos,d)`。GPT-2 风格是先对单个位置的特征维做 LayerNorm，再做注意力，与原输入逐维相加。第二次 LayerNorm 接两次线性投影，中间用 GELU，再把结果加回。LayerNorm 可按位置聚合均值和方差，用 ε 稳定分母，学习的缩放和偏移按维查表。最后还有一次归一化。 |
| 猜下一个字 | 最终隐藏向量与输出权重按特征维连接并求和，得到 `logit(seq,pos,vocab_id)`。参考实现共享词嵌入与输出权重，可用同一持久张量的转置视图。训练用同序列的 `pos+1` 找目标，用 `logsumexp(logits)−logit[target]` 算损失，按有效位置取平均。推理只需最后位置的词分布。 |
| 学一步、记一笔 | 梯度以 `(run,step,param_id,坐标…)` 对齐参数。输出层梯度是隐藏向量与 `p−one_hot(target)` 的外积。完整反传还要沿各投影、残差、归一化和注意力回传，重复使用的参数要聚合贡献。SGD 可直接更新权重。若用 AdamW，另存每个坐标的一阶矩、二阶矩，并用步号做偏差修正，权重衰减独立于梯度矩。 |

一种候选方案是把完整反传与大矩阵乘法交给外部数值内核，数据库负责批次快照、参数版本和审计。一次训练步提交时，把新参数、优化器状态和带唯一键的步记录一起落盘。外部计算用固定源版本，写入时核对源版本仍是预期版本，重复步拒绝写入。重放需要输入版本、模型版本、批次顺序、超参数、随机种子和实现版本。推理固定模型版本，K/V 缓存按请求、版本、层、头、位置和维度隔离，避免混用更新前后的参数。

标量行容易逐项查证，塞满稠密张量就会为键、连接和中间结果付费。完整稠密因果注意力每头仍有 `T(T+1)/2` 个合法位置对，内积工作量约为 `O(T²d_head)`。真稀疏时可只存非零坐标，或直接用结构规则少算位置对。若测得主要成本来自稠密计算，再比较分块存储和外部矩阵内核，并把结果版本和数据来源留在数据库。

GPT-2 的前置 LayerNorm、位置嵌入、权重共享、错位目标和 AdamW 对照了 [Karpathy 的 build-nanogpt 实现](https://github.com/karpathy/build-nanogpt/blob/master/train_gpt2.py)。关系键与 SQL 映射是 SKIT 的设计草案。
