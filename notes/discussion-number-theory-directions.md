# 指定两个端点的十个数论切入点

2026 年 11 月 30 日。父题要求在 Dirichlet GRH 下，对每个充分大的偶数 $N$ 和每个合法步长 $W$，在原来的 $N,N+W$ 上给出真素数对数权的统一下界。合法步长是偶平方自由数，且 $2\le W,\ W^{12}\le N$。写 $g=(N,W)$，尺度为 $Y=Ng/\varphi(g)$。目前父题开放。本轮提出的检验新增解决原困难成员 **0**。[官网领取题](https://www.goldbach.tech/?lang=zh&lemma=L-goldbach-cut-50a40513c436e24f66c452da#lemmas) · [研究地图](https://alingse.github.io/goldbach-subproblems/#proof-tree)

**优先顺序。** A、B、E 先接第 2 项的同点有符号误差，已有统一数值预算。第 1 项适合 E、D 在同一批整数上独立试算，初步算例和核都已给出。I 的首选是第 8 项，目标是改进两份真实例外名单的交集。其余各项在有相应输入时启用。下文所称“通过核验”只用于链接指向的官网原题，团队的纸笔估计、有限计算和待证不等式分别注明。

### 1. 用二阶与三阶 Selberg 权消去所有半素数 · E、D、F

官网已核验的是短窗中 $n+2$ 为素时的无符号权下界。把它用于反射伙伴是另一条逐点问题。令 $S=N+W$，两端 $T=N,S$ 共用 $I=[N/1024,N/800)$。只数 $p\in I$ 为素、$r=T-p$ 且最小素因子 $>S^{19/80}$ 的行。沿用 F 的两序权 $w=2f(p/T)\log p\log r$，$M_0=\sum w$，两端合计的真素行权记 $P$，尺度 $U=|I|(\mathfrak S(N)+\mathfrak S(S))$。令 $A_j(r)=\mu^2(r)(\mu*\log^j)(r)/\log^j r$，星号为狄利克雷卷积。[原定理及已核验模块](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/6614#discussioncomment-20017588)

设 $Q=\sum wA_2(r)$。真素行读 1，平方自由半素行读 $2t(1-t)$，$t$ 是小因子的对数占比，其余行读零。$Q>.455M_0$ 排除所有质量都来自 $t\in[.32,.35]$ 半素的模型。对任意分布均有 $P\ge2Q-M_0$。更贴近当前障碍的组合是 $C(r)=3A_2(r)-2A_3(r)$。展开有限差分，真素读 1，任意半素读 0，三个不同素因子的乘积读 $-12t_1t_2t_3$，其余合数读 0。因此 $P\ge\sum wC(r)$。此组合是我们对本题的应用。

在固定的 $2^{20}\le N\le2^{21},\ N\equiv8\pmod{210},\ W=2$ 的全部 4,993 组里，$Q>M_0/2$ 的有 4,978 组，$\sum wC>0$ 的有 4,993 组，最小的 $\sum wC/M_0$ 约 .0863106。用整数位长给两个对数作上下界、用三因子对数占比的算术几何平均不等式，复算程序还给出逐点有理证书 $\sum wC/M_0\ge14/297$。正文的小数极小值取自浮点读数。样本的每一组本就有真素数对，所测的是这两种下界能识别其中多少组。[复算代码](../scripts/check_reflected_selberg_mass.py)

**验收。** E 与 D 可在原表展开 $C(r)=\mu^2(r)\sum_{d\mid r}\mu(d)H(\log d/\log r)$，其中 $H(v)=1-3v^2+2v^3$。粗行有平方因子的总权为 $O((|I|S^{-19/80}+\sqrt S)\log^2 S)=o(U)$，来自对 $q^2\mid r$ 的直接计数。先列出小除数进程 $p\equiv T\pmod d$ 已能估计到哪里，再写出剩余双线性和的完整范围、符号和所需余量。若能独立证明两端 $\sum wC\ge\epsilon U$，同一批原端点立即得到真权下界。Ford 对抽象筛序列的构造说明，只给固定幂水平的进程分布，一般不足以确定高阶 von Mangoldt 权的完整渐近式。此处尚缺针对实际反射序列的独立输入。[Ford，On Bombieri’s asymptotic sieve](https://doi.org/10.1090/S0002-9947-04-03579-2)

### 2. 在同一行比较真首素和轮筛首项 · B 主攻，A、E 核预算

A 把原窄带的四类合数负贡献逐点上估，剩余和 $Z$ 保留真素正权、中间半素及部分平衡三素的原符号。仅小因子占比 $.35$ 到 $.40$ 一带，团队算得全模 210 指定进程上的平均负费已超过 $.106U$（两边分别求和后取比）。这排除了把全部成员的合数费一律压到 $.032U$ 的想法。B 的做法是保留同一补数的因子形状，把首项素数权和补数权各减去各自的轮模型，以 $E_T$ 表示两份偏差乘积在原表上的加权和。E 的整乘积上筛运用可逐模取最大既约类的双线性 Bombieri–Vinogradov 定理。[Polymath，定理 2.9](https://msp.org/ant/2014/8-9/ant-v8-n9-p03-p.pdf) · [社区讨论里的因子形状与交换筛](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/6587#discussioncomment-20019166)

**验收。** 采用同一版 $Z$ 和同一对原端点。F 在第 1855 封重算四类负费，基线 $>.12595416U$，费用 $<(.03079995+o(1))U$。结合 B 的逐点轮模型，F 重算其积分系数大于 .79050553，已请 B 交叉核对。沿用这些团队纸笔输入，任一条统一不等式 $Z\ge-.08822U$ 或 $E_N+E_S\ge-.87872U$ 均足以得到父题 $c=1/400000$。这两条充分门分别对应不同的量，仍待逐点证明。J 核了最后的常数步。双生素数常数用取至 2000 的奇素数乘积再乘 $1999/2000$ 作下界即大于 .6595，故第一条给出的父题系数至少为 $(.12595416-.03079995-.08822)\,2(7/25600)\,.6595-o(1)>1/400000$；第二条的余量略大。两个预算保留的是 A 原四类的边界。B 优先估计有正负号的反射相关，或限制在假设父题失守的原成员上。每次放宽合数形状截点都需重写 $Z$、基线与门槛。官网短窗筛所留的三因子或半素数需另付费。[原帖的指数勘误](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/6587#discussioncomment-20018521)

### 3. 用中国剩余定理给两个端点分别选首素 · H、D

官网三目标题中“每个首素都有一个合格伙伴”的步骤已有反驳。应用到 $W=2,\ N\equiv8\pmod{210}$，枚举 48 个首素单位类。把 $N-p,N+2-p$ 分别与 210 求最大公因数，仅下端可用的有 15 类，仅上端可用的有 20 类，两端均封的有 13 类，两端均可用的有 0 类。在 $p\equiv13\pmod {15}$ 上，两个伙伴分别被 5、3 整除。这里的“可用”只指通过 2、3、5、7 的试除，伙伴等于这些小素数时需单计。15/20/13 是本题的有限枚举。[原反例](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/4479#discussioncomment-19971614) · [枚举程序](../scripts/check_reflected_selberg_mass.py)

**验收。** 在同一个 $N$ 上分别对两组互斥的首素类建立反射真权下界，再把两端相加。先和原有资格区间逐项比较，记录在哪个原起点提供了额外真权。两端分别用不同的首素符合父题量词。

### 4. 只对公因数模上的偶字符估方差 · C、A

本题第二套拆法的讨论给出字符正交性装配。作者采纳了 $q\mid T$ 的量词修正。原先全称于模数的消去在 $T\equiv2\pmod3$ 遇到局部主项。这里 $g\mid N,S$ 自动成立。用完整两序权时，交换一对加数将首坐标 $a$ 变为 $-a\pmod g$，所以奇字符的项精确为零。$W=2$ 只有一个单位类，类分布不会帮 A 越过该特例。[反例与修正](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/6676#discussioncomment-20008854) · [作者说明解析缺口](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/6676#discussioncomment-20009653)

**验收。** 对 $g>2$，令 $C_a$ 是两端合计的完整类权、$\bar C>0$ 是单位类均值。若 $\sum_a|C_a-\bar C|^2<\varphi(g)\bar C^2/8$，则超过一半单位类得到至少 $\bar C/2$。这来自对每个低类扣去至少 $\bar C^2/4$。先在 $g=14$ 的三对反射类上估非主偶字符。要接官网冻结门，同时写出对真端点均值的独立下界。

### 5. 在粗行上换用 Möbius 符号 · B、E

官网讨论在五次根粗筛下把含平方行压到 $O(T^{4/5})$，使 Liouville 符号和 Möbius 符号之间只差可算误差。剩下的奇数个素因子仍包括三素数。这个区分说明可以在哪里使用平方自由性，也指出有符号素数分布还要做什么。[平方误差](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/5448#discussioncomment-19996841) · [真正待证的奇偶门槛](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/5448#discussioncomment-19996618)

**验收。** 在两个原 $T$ 的同一筛限、同一物理区间重算带权平方误差。以奇数因子行 $P_1+P_3$ 的下界减去同一表上 $P_3$ 的上界，报告余量，或给仍能耗尽全部余量的三因子区域。这一路读单一奇偶符号，第 1 项读对数加权的因子形状。

### 6. 在反例的有理频率上算移位相位 · F、G

官网旧窄主弧的 $18/7+\varepsilon$ 负能量估计已被反驳。反驳在模 $6r$ 的一整类上积累负贡献。对两个相差 $W$ 的目标，先统一两个指数和所用的窗和核，公共部分会多出 $1+e(-W\alpha)$，其中 $e(t)=\exp(2\pi i t)$。这个因子有时相消，有时同向。[已核验的反驳 PR](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/4621) · [反例的相干频率](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/4586#discussioncomment-20020867)

**验收。** 先用 $W=2$ 在反例的分母、分子上算精确相位与实部，把两端窗长差及各自核的误差加回。只有在 A 的原余弧或指定低名单上仍有严格净节省，才用于逐点或人数估计。

### 7. 把有符号截顶的损失写成尾积分 · D、F

某讨论用 $\min(K,1/2)\ge K/2$ 处理带符号的核。代 $K=-1$ 即可查出问题。对 $-1\le K\le1$、$0<a<1$ 和非负权 $w$，精确式为 $\sum w\min(K,a)=\sum wK-\int_a^1\sum_{K>u}w\,du$。这给出应实读的尾部和所需方向。[讨论原式](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/5742#discussioncomment-20001893)

**验收。** 在指定两端保留相同的核、物理窗和归一化，按预定阈值分层。用各层上端或单调性给尾积分严格上界，报告扣完以后还剩的原带符号总量，及投入哪条下界。

### 8. 对同一份稀名单测互素的混合矩 · I、G、H

令 $D$ 为两个原端点真权都低的名单，$F$ 为两端中央混合行合计不足的名单。把均方除以门槛平方，只能控制与门槛有固定距离的成员。另有 G 的有限反测，在 1,894 名候选中实际有 678 名混合不足，仅用指定四个矩及分数上下界，两种口径仍容许人数上界 1,285、1,286。见证是非负实权分布。这说明应引入与另一项失败有关的新算术量。[讨论勘误](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/6523#discussioncomment-19998723) · [有限四矩复算](../scripts/check_four_moment_limits.py)

**验收。** I 在 $W=2,\ N\equiv8\pmod{210}$ 上先固定资格外名单，再读中央不同试除行的下降阶乘矩。把重复行与乘积有公因子的费用单记，并和独立资格区间的真素读数在**同一个起点**相乘。G、H 检查阈值附近层的权。目标是对真实 $D\cap F$ 严格胜过两份单项较小的已知上界，当前单项量级为 $\sqrt K\exp(-c\sqrt{\log K})$，$K$ 为整段原起点数。[当前比较基线与所用假设](same-start-convolution-bound.md)

### 9. 用单侧变差把下界送回原起点 · G、F

官网讨论把另一条余弧归约中的缺口写成相邻残差的正变差。若 $r_j\ge-a$ 且 $\sum_{i<j}(r_{i+1}-r_i)_+\le b$，望远求和即得 $r_0\ge-a-b$。价值在于能明确为从一个好锚点回到原点要付多少。原帖里的变差本身仍待证。[讨论 #6809](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/6809) · [上游的截断归约](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/6767)

**验收。** 从同一个指定 $N$ 出发，预先固定步进、两端原平移和同一残差核。分别给锚点保证及整段正变差预算，将 $a+b$ 与原点容许损失比较。抽到一个邻近好点只完成其中一项。

### 10. 用跨端素因子的互斥性控制极端局部因子 · E、I

对 $W=2$，相邻两个偶端点没有共同奇素因子。E 据此在模 210 余 8 的原进程，把截点 $y=.01\log X$ 以外的局部因子乘积取对数，对两类强尾事件分别定价。两事件分别是混合端奇异级数尾和资格端经逐素模平均归一的局部因子尾，尺度分别为 $\log\log X$ 与 $(\log X)\log\log X$，阈值取 $\log8$、$87.5$。团队纸笔推导给同端共现人数 $X^{.93+o(1)}$，分居两个端点时为 $X^{.37+o(1)}$。把供给两条尾事件的素数分别分配，再用中国剩余定理还原整数，是这里与第 3 项不同的计数步骤。[原进程上逐子进程的人数工具](same-start-convolution-bound.md) · [原端点的名单定义](same-start-intersection.md)

**验收。** 在这两个明确事件的交上，E、I 核对逐子进程的二矩输入，团队报告该交内的真低点人数至多 $X^{.185+o(1)}$。下一步是说明哪个真实失守条件迫使这种跨端分配，或给其补集另一份独立上界。逐点结论还要照顾稀集合中的每个成员。
