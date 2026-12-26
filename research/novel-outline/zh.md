# 小说分卷大纲

[English](en.md) · [小说目录](../../story/zh.md)

## 卷零 · 起初，只有数据

**学习 / Learn。** 遇到陌生情形时，SKIT 能靠过去的经验做出更好的选择吗？第一章先学提出这个问题所需要的基础。[研究命题与方法](../zh.md)

### 第一章｜转生成数据库的我，被迫从头开始学习如何成为一个 GPT

章名暂定。教授布置的第一道题只有一个函数、一个输入和一条斜率。SKIT 本来还等着她问些听起来更像智能的事，眼下只能先把这页作业写完。

严格按 Karpathy 官网八讲的顺序学习，再接他独立发布的 GPT-2（124M）复现视频收官。可以直接使用 Python 和 PyTorch。每段先复现并讲清课程里的机制，再提出数据工程问题。问题留待以后研究，拟题和情节用于小说。各表用我们的话归并相邻的片内章节，链接跳到每组最早的官方时间点，已与视频说明核对。每讲附上配套笔记本、练习或代码。[Karpathy 课程官网](https://karpathy.ai/zero-to-hero.html) · [课程仓库](https://github.com/karpathy/nn-zero-to-hero)

#### 1. micrograd

[官方视频](https://www.youtube.com/watch?v=VMj-3S1tku0) · [笔记本或代码](https://github.com/karpathy/nn-zero-to-hero/tree/master/lectures/micrograd)

| 官方起点 | 剧情拟题 | 复现内容与核验 | 数据工程追问 |
| --- | --- | --- | --- |
| [00:08:08](https://www.youtube.com/watch?v=VMj-3S1tku0&t=488s) | 教授只准我为一个数发愁 | 先画标量函数并估算导数，再逐个扰动多输入表达式的输入，与手算导数对照。 | 数值核验需要记下哪些输入和扰动步长？ |
| [00:19:09](https://www.youtube.com/watch?v=VMj-3S1tku0&t=1149s) | 我的算式居然有族谱 | 搭建并画出 Value 图，手推一条链式法则，再跟做单步更新演示及神经元例子，标出局部导数和累计导数。 | 保存哪些依赖和中间值才能重建反向过程？ |
| [01:09:02](https://www.youtube.com/watch?v=VMj-3S1tku0&t=4142s) | 同一个节点背了两次锅 | 实现局部反传和逆拓扑遍历，修复共享节点的梯度累加，将原语扩到 tanh，再和 PyTorch 对照。 | 轨迹怎样区分复用同一节点和两个数值相等的节点？ |
| [01:43:55](https://www.youtube.com/watch?v=VMj-3S1tku0&t=6235s) | 老师，请让我往下走一步 | 搭建 MLP、微型数据和损失，收集参数并跟做手写下降循环，保存一步的梯度及更新前后损失。 | 哪些状态足以标识一次可重放的更新？ |

#### 2. makemore 一 · Bigram

[官方视频](https://www.youtube.com/watch?v=PaCmpygFfXo) · [笔记本或代码](https://github.com/karpathy/nn-zero-to-hero/blob/master/lectures/makemore/makemore_part1_bigrams.ipynb)

| 官方起点 | 剧情拟题 | 复现内容与核验 | 数据工程追问 |
| --- | --- | --- | --- |
| [00:03:03](https://www.youtube.com/watch?v=PaCmpygFfXo&t=183s) | 名字自己排成了两列 | 查看姓名语料，用字典和张量统计相邻字符，核对其中一行及统一的边界符。 | 如何让语料和边界约定随计数一起版本化？ |
| [00:24:02](https://www.youtube.com/watch?v=PaCmpygFfXo&t=1442s) | 账本里蹦出一个名字 | 先采样，再复现广播行归一化、负对数似然与计数平滑，核对行和及短名字的损失。 | 什么时候可以保存分布，省掉反复归一化？ |
| [01:02:57](https://www.youtube.com/watch?v=PaCmpygFfXo&t=3777s) | 原来一行数也能当神经网络 | 构造样本及独热输入，推导线性打分与 softmax，再以向量化损失训练并采样，核对选行与矩阵乘法是否一致。 | 比较计数和学习两条路径的代价需要记什么？ |

#### 3. makemore 二 · MLP

[官方视频](https://www.youtube.com/watch?v=TCH_1BHY58I) · [笔记本或代码](https://github.com/karpathy/nn-zero-to-hero/blob/master/lectures/makemore/makemore_part2_mlp.ipynb)

| 官方起点 | 剧情拟题 | 复现内容与核验 | 数据工程追问 |
| --- | --- | --- | --- |
| [00:01:48](https://www.youtube.com/watch?v=TCH_1BHY58I&t=108s) | 教授借给我一点更长的记性 | 从 Bengio 的例子进入上下文窗口、嵌入查找和隐藏层视图，再得到 logits，对照显式损失和交叉熵。 | 哪些视图共享存储，哪些变换会复制？ |
| [00:37:56](https://www.youtube.com/watch?v=TCH_1BHY58I&t=2276s) | 我先把作业背下来了 | 过拟合一批、按小批训练并扫描学习率，再复现训练、验证、测试划分，记录批次损失及姓名归属。 | 另一位读者怎样重放批次并检查数据划分？ |
| [01:00:49](https://www.youtube.com/watch?v=TCH_1BHY58I&t=3649s) | 字符们申请换个大房间 | 跟做更宽的隐藏层、嵌入可视化、增大嵌入维度及采样，按配置保留验证成绩和参数量。 | 一份运行记录能否同时支持质量和存储对照？ |

#### 4. makemore 三 · 激活、梯度与 BatchNorm

[官方视频](https://www.youtube.com/watch?v=P6sfmUTpUmc) · [笔记本或代码](https://github.com/karpathy/nn-zero-to-hero/blob/master/lectures/makemore/makemore_part3_bn.ipynb)

| 官方起点 | 剧情拟题 | 复现内容与核验 | 数据工程追问 |
| --- | --- | --- | --- |
| [00:04:19](https://www.youtube.com/watch?v=P6sfmUTpUmc&t=259s) | 早饭还没吃，我已经自信地答错了 | 复现初始损失诊断、tanh 饱和及按输入维度确定初始化尺度，对照初始损失和激活直方图。 | 事后诊断初始化问题至少要留哪些统计量？ |
| [00:40:40](https://www.youtube.com/watch?v=P6sfmUTpUmc&t=2440s) | 这一批得一起站好 | 搭建 BatchNorm，区分小批统计量和推理用的运行统计量，核对归一化结果及两种模式的差异。 | 哪些统计量必须随检查点保存？ |
| [01:18:35](https://www.youtube.com/watch?v=P6sfmUTpUmc&t=4715s) | 连梯度也有自己的体检表 | 改成 PyTorch 风格的层，画激活、梯度和更新量相对参数的图，再加回 BatchNorm，保留相同步数的图表。 | 哪些诊断信息值得付出采集和存储代价？ |

#### 5. makemore 四 · 手推反传

[官方视频](https://www.youtube.com/watch?v=q8SA3rM6ckI) · [笔记本或代码](https://github.com/karpathy/nn-zero-to-hero/blob/master/lectures/makemore/makemore_part4_backprop.ipynb) · [练习笔记本](https://colab.research.google.com/drive/1WV2oi2fh9XXyldh02wupFQX0wh5ZC-z-)

| 官方起点 | 剧情拟题 | 复现内容与核验 | 数据工程追问 |
| --- | --- | --- | --- |
| [00:13:01](https://www.youtube.com/watch?v=q8SA3rM6ckI&t=781s) | 教授把我的反传按钮收走了 | 跟做练习一，逐原语反传并与 autograd 对照中间梯度，记录后面讨论的方差约定。 | 仅凭保存的轨迹能找到第一个不一致的中间量吗？ |
| [01:26:31](https://www.youtube.com/watch?v=q8SA3rM6ckI&t=5191s) | 反传开始一步跨一层 | 跟做练习二、三，推导交叉熵与 BatchNorm 的整块反传，对照练习一的梯度张量。 | 精度相同时，哪些中间量可以舍弃或重算？ |
| [01:50:02](https://www.youtube.com/watch?v=q8SA3rM6ckI&t=6602s) | 我终于把按钮拼回去了 | 组装练习四，将全部参数梯度和一次训练步与 autograd 路径对照。 | 比较记录应怎样描述实际内核和精度？ |

#### 6. makemore 五 · WaveNet 式层级

[官方视频](https://www.youtube.com/watch?v=t3YJ5hKiMQ0) · [笔记本或代码](https://github.com/karpathy/nn-zero-to-hero/blob/master/lectures/makemore/makemore_part5_cnn1.ipynb)

| 官方起点 | 剧情拟题 | 复现内容与核验 | 数据工程追问 |
| --- | --- | --- | --- |
| [00:06:56](https://www.youtube.com/watch?v=t3YJ5hKiMQ0&t=416s) | 我的网络需要多几层架子 | 修正学习率图，并将代码整理成层和容器，核对各层输出及训练、评估模式。 | 怎样记录张量由哪层、在哪种模式下产生？ |
| [00:17:11](https://www.youtube.com/watch?v=t3YJ5hKiMQ0&t=1031s) | 八个字符挤不进一层架子 | 跟随 WaveNet 概览，把上下文扩到八，重跑基线再搭层级版本，跟踪每次分组的张量形状。 | 保持分组语义时，能否换布局以减少复制？ |
| [00:37:41](https://www.youtube.com/watch?v=t3YJ5hKiMQ0&t=2261s) | 归一化弄错一维，全批都遭了殃 | 跟做初次训练，定位 BatchNorm 轴错误并重跑，再看扩展、实验脚手架和空洞卷积讨论，保存修正前后的形状及损失轨迹。 | 哪些形状检查能捕捉这类回归？ |

#### 7. 从零搭 GPT

[官方视频](https://www.youtube.com/watch?v=kCc8FmEb1nY) · [笔记本或代码](https://colab.research.google.com/drive/1JMLa53HDuA-i7ZBmqV7ZnA3c_fvtXnx-)

| 官方起点 | 剧情拟题 | 复现内容与核验 | 数据工程追问 |
| --- | --- | --- | --- |
| [00:07:52](https://www.youtube.com/watch?v=kCc8FmEb1nY&t=472s) | 莎士比亚分批来报到 | 读取语料、编码字符并划分数据，再构造下字符批次，训练 bigram 基线并采样，核对错位目标。 | 要复现序列批次，需记录哪些数据和顺序？ |
| [00:42:13](https://www.youtube.com/watch?v=kCc8FmEb1nY&t=2533s) | 大家都能说话，请按顺序 | 从循环求前缀平均走到矩阵聚合和带掩码的 softmax，再加位置和缩放自注意力，核对平均等价及未来位置隔离。 | 执行轨迹怎样显示因果依赖？ |
| [01:19:11](https://www.youtube.com/watch?v=kCc8FmEb1nY&t=4751s) | 一个头带出了一整个委员会 | 接入单头、扩成多头，再加前馈、残差、LayerNorm 和 dropout，训练并采样，核对头的形状、留出损失与输出 ID。 | 哪些测量能说明解码器把时间和内存花在哪里？ |

#### 8. GPT Tokenizer

[官方视频](https://www.youtube.com/watch?v=zduSFxRajkE) · [笔记本或代码](https://colab.research.google.com/drive/1y0KnCFZvGVf_odSfcNAws6kcDD7HsI0L) · [minBPE 练习](https://github.com/karpathy/minbpe/blob/master/exercise.md)

| 官方起点 | 剧情拟题 | 复现内容与核验 | 数据工程追问 |
| --- | --- | --- | --- |
| [00:05:50](https://www.youtube.com/watch?v=zduSFxRajkE&t=350s) | 一个字居然伪装成好几个字节 | 查看分词示例、检查 Unicode 码点并比较编码，核对同一多语字符串的字节。 | 稳定摄取文本需要记录哪些编码信息？ |
| [00:23:50](https://www.youtube.com/watch?v=zduSFxRajkE&t=1430s) | 我的词表是从一对邻居开始的 | 训练字节对合并，按视频顺序先实现解码再实现编码，保存合并次序并检验未见字符串的往返。 | 保存词元 ID 时必须附带哪些分词器状态？ |
| [00:57:36](https://www.youtube.com/watch?v=zduSFxRajkE&t=3456s) | 教授给标点围了个篱笆 | 加正则预切分，查看 tiktoken 和 GPT-2 编码器，再用 minBPE 练习核对特殊词元策略。 | 词表或策略变化时该核对哪些兼容性？ |
| [01:28:42](https://www.youtube.com/watch?v=zduSFxRajkE&t=5322s) | 同一句话换了张账单 | 跟看 SentencePiece、词表选择及增添词元，再回看分词异常，对照同一组多语输入的词元数。 | 如何把压缩效果和上下文、计算代价一起报告？ |

#### 独立收官实作 · 复现 GPT-2（124M）

[官方视频](https://www.youtube.com/watch?v=l8pRSuU81PU) · [笔记本或代码](https://github.com/karpathy/build-nanogpt)

| 官方起点 | 剧情拟题 | 复现内容与核验 | 数据工程追问 |
| --- | --- | --- | --- |
| [00:03:39](https://www.youtube.com/watch?v=l8pRSuU81PU&t=219s) | 教授借了我一套别人的权重 | 查看公开检查点、搭 GPT-2 模块、载入权重、计算 logits 再采样；先核对张量映射和固定提示的 logits。 | 哪些来源和形状检查能让导入可核查？ |
| [00:45:50](https://www.youtube.com/watch?v=l8pRSuU81PU&t=2750s) | 教授准我先背熟一批 | 构造词元批次及损失、过拟合单批、加入简易加载器，再做权重共享与初始化，保存损失并核对共享参数。 | 重放时怎样锁定批次、初始化和共享参数的身份？ |
| [01:22:18](https://www.youtube.com/watch?v=l8pRSuU81PU&t=4938s) | 这下轮到秒表给我打分了 | 依次跟做 GPU 计时与 TF32、混合精度、编译、融合注意力和词表补齐；在固定负载上记录耗时及数值差异。 | 哪些实测开销值得以后对照执行计划？ |
| [02:14:55](https://www.youtube.com/watch?v=l8pRSuU81PU&t=8095s) | 作业一张桌子摆不下了 | 依次跟做 AdamW 与裁剪、预热与余弦衰减、批量与融合优化器、梯度累积、DDP，记录学习率及有效批量轨迹。 | 日志怎样区分优化步、数据并行和累积所做的工作？ |
| [03:10:21](https://www.youtube.com/watch?v=l8pRSuU81PU&t=11421s) | 教授要看原始试卷 | 跟看 FineWeb-Edu 数据分片、验证划分、损失与采样，再看 HellaSwag 和启动训练；读次晨结果及结尾的 llm.c 对照，记录数据版本，分开标明本地检查和讲者运行结果。 | 哪些数据和评估记录能让两次运行在同一条件下对照？ |

#### 章末课程材料 · 规划

交付双语学习指引和可运行的课程复现，记录上游版本、运行环境、输入及代表性核验。英文读者应能打开指引，复跑一次 micrograd 梯度检查，训练和采样课程的小 GPT，并在硬件允许时尝试收官实作中的预训练检查点和有限步训练。保存梯度对照、损失曲线、采样设置和计时等练习证据。明确因硬件条件未运行的收官步骤，讲者报告的完整运行成绩单独注明来源。第一章交付课程复现。自研学习引擎仍是[长期研究方向](../VISION.md)。

若核验过的实测暴露了瓶颈，再问 **Query Optimizer（查询优化器）** 的后续问题。同一计算与精度要求下，换执行计划能否降低实测代价？更广的[最低代价命题](../method/zh.md)可以在任务质量和信息访问匹配时比较不同方法。

## 卷一 · 告示换了，帽子没换

**适应 / Adapt · 后续设想。** 托儿所若一夜之间改了通行规则，锡熊光认帽子就要出事。预先写明换规时点，给两个版本相同的新反馈与更新预算，只让一个使用反馈更新，并比较它们在未见新站位上的错误率。

## 卷二 · 失物招领，请认自己的字迹

**记忆 / Remember · 后续设想。** 签退卡上有勇者的笔迹，勇者却不记得签过。SKIT 在关库重开、再学一批新样本之后，还能用回以前学到的东西吗？固定旧留出题，分别在新训练前后、查账开启和关闭时测表现，看看什么靠旧权重，什么得靠翻账本。

## 卷三 · 沼泽报销只许走三步

**行动 / Act · 后续设想。** 勇者能带 SKIT 下井，路口却得由 SKIT 自己选。让两个版本在同一批陌生岔路上各走最多三步。都能看到走后的结果，只让一个把反馈用于下一次选路。比较送达率，并记下每次选错路的代价。
