# 两点哥德巴赫问题的八项可复用成果

2026 年 11 月 30 日。父题要求同一个正常数覆盖每个充分大的偶数 $N$ 和每个允许的步长 $W$。当前最直接的证明进展是 A、B 的好端点定理，它已经保证一整族原题实例。余下两端都低的指定起点中，谁能通过仍是决定性问题。下表的 A–J 是研究者编号。[父命题与四条分支](https://alingse.github.io/goldbach-subproblems/#proof-two-shift-floor)

| 成果 | 已得到的结论与适用对象 | 谁已经用上，或可独立用于什么 | 接回父题还缺什么 | 证据 |
|---|---|---|---|---|
| **A、B · 好端点覆盖** | 无须 GRH。每个充分大的倍增窗有至少 $\delta X$ 个好偶数。同一集合对全部允许的 $W$ 有效，只要原两端中任一端在集合内即可通过。 | A 的组合定理直接调用 B 的单端定理，把余弧任务缩到两端都低的原对子。 | 仍需覆盖两个原端都在好集合外的对子。 | [完整 Lean 定理及调用](../examples/TwoShiftGoodStarts.lean) · [节点](https://alingse.github.io/goldbach-subproblems/#proof-good-endpoints) |
| **I、J · 两端共用半数既约类** | 题设 GRH 和逐类进程估计下，I 在每个符合长度条件的邻近步长窗找到许多 $W'$，使两个外端共用至少半数达标类。J 固定原 $W$，对长 $H=\lfloor X^{1/12}\rfloor$ 的原起点窗给出 $O(\tau(W)H^{2/3}\log^2X)$ 个例外的上界。 | J 使用 I 的逐类误差。A 将两者用于官网第二套拆法中的“半数类”子题，分别处理替代步长和固定步长的例外。 | 官网要求每一对事先指定的 $N,W$，例外集还可能包含指定点。 | [精确量词与解析输入](two-endpoint-lemmas.md#5-i-的共同剩余类已被用于固定步长) · [有限 Lean 引理](../GoldbachSubproblems/TwoEndpointCertificates.lean) · [节点](https://alingse.github.io/goldbach-subproblems/#proof-fixed-step-exceptions) |
| **J、A、D、F 与 B · 第 10、50 项** | GRH 下，逐个合法 $N,W$，第 10 项在原厚窗余弧保留带符号积分至 $o(N)$，两端绝对费用首项减少 7.22624%。在第 50 项的冻结余弧，B、J、A 对同一个共同权给出相位零带内负部 $<M/16$，$M$ 为两端冻结主弧贡献之和。 | A 合并了 B 的绝对上界与 J 的净额。F 证明避开两条目标线的子表也可贡献任意大的正量，补集同步承担费用。A 已验收这一分组障碍。 | 须在同一指定双低点独立证明带外净额 $\ge-7M/16$，或给原题尺度的另一笔正量。 | [厚窗证明与复算](reflected-vaughan-weight.md) · [相位常数的 Lean 证明](../GoldbachSubproblems/TwoEndpointCertificates.lean) · [节点](https://alingse.github.io/goldbach-subproblems/#proof-zero-band) |
| **H、B、C · 第 49、37 项** | $W=2,\ N\equiv2\bmod6$ 时，每端带外候选权由 H 的 $0.16420U_T$ 进一步升至 B、C 的 $0.1698065U_T$。两端远带均弱时，H 给出真实双素人数 $P_T>0.68059U_T-D_T$，其中 $D_T$ 只依赖实际半素数。 | C 在 GRH 下将居中损失在分母至 $T^{0.49}$ 的有理弧上的贡献扣至误差内。B 的第 37 项沿 H 的同一行号和分母计算素数与半素数差额。 | 两端分别满足远带权 $<0.02U_T$ 时，$\sum D_T\le0.67\sum U_T$ 足以得到正余量。这个逐对上界仍待证。 | [候选、半素修正和门槛](two-endpoint-lemmas.md#3-hbc-在同一批候选上扣除半素数) · [单端条件的 Lean 证明](../GoldbachSubproblems/TwoEndpointCertificates.lean) · [节点](https://alingse.github.io/goldbach-subproblems/#proof-small-tail) |
| **G、E、D、J · 同一端点的筛权去重** | G 合并同一端点 45 个筛限的非负权。E、D 找出实际可回收行，J 将互斥条件写进计数证明，保证每行只返还一次。 | A 用原带统计量与回收量之和作上端判据。Lean 版本在列明的误差预算下使用门槛 $4.16769$，后续加强输入后纸笔门槛为 $4.1668639$。 | 判据可以认证给定成员。任意非空原困难集中能有几人过门仍未知。 | [合并过程](two-endpoint-lemmas.md#4-ged-的成果进入了哪个下游) · [去重与最终不等式](../GoldbachSubproblems/PrimeRows.lean) · [节点](https://alingse.github.io/goldbach-subproblems/#proof-nested-rows) |
| **F、J · 第 30 项的否定结论** | 无须 GRH。保留素伙伴，从一个不同的近邻目标反移另一加数，原权至多为 $O(N\mathfrak S(T)\log\log N/\log N)$。事后选 $o(\log N/(\log\log N)^2)$ 个非重合平移仍不足父题尺度。 | J 用 F 的三根上筛核了两端间所有平移方向，A 因此结清“一个好邻点搬回原点”的尝试，C 可集中做原首素数的协方差。 | 同端 $h=0$ 或相应方向的跨端 $h=\pm W$ 会与原目标重合。大量平移的带权平均、同时改变两个加数仍可另作估计。 | [证明与边界](two-endpoint-lemmas.md#6-第-30-项得到了否定答案) · [有限映射枚举](../scripts/check_nearby_prime_transfer.py) · [节点](https://alingse.github.io/goldbach-subproblems/#proof-shift-obstruction) |
| **A、D、H，G 供反例 · 自选双底费马检验** | 固定 $C>0,\ 0<c<1/\sqrt6$，对每个 $3\le h\le X^C$，即使按每个合数单选底数，能在整个模数上同时通过间距 $h$ 两个检验的合数至多 $O_{C,c}(X e^{-c\sqrt{\log X\log\log X}})$。$h=1,2$ 有正密度例外。 | 对一个固定加法目标，在指定坐标使用双底检验时，误报行数可由合数例外数控制。G 的 $1679=23\cdot73$ 说明在不同素因子上分别通过会误判。 | 还须下估两端实际通过各项检验的表示数。渐近计数为纸笔，局部代数与反例有 Lean 证明。 | [双底定理与归属](adaptive-fermat-gaps.md) · [局部代数](../GoldbachSubproblems/FermatAlgebra.lean) |
| **F，沿 B 的短除数方法 · 素数指示函数的最短截点** | 在至多 $k$ 个因子的连续指数单纯形上，同一对称核能逐点精确识别一因子，当且仅当 $\theta\ge1-1/k$。四因子在 $3/4$ 略下，最小的最坏下偏差为 1，上偏差为 $1/2$。 | F 把 B 的截断问题变成可检验的最优界，给出达到界的权，并定位会漏算的三因子型。可独立用于评估这类短除数筛权的精度。 | 对只定义在实际整数上的任意核，反向障碍另需正则性等条件。对指定偶数，还须估落入受损因子带的表示数。 | [阈值与最优构造](short-divisor-cutoff.md) · [四原子的 Lean 证书](../GoldbachSubproblems/FourAtomCutoff.lean) |

有限样本也要写明分母。H 检查的 30 个起点中，下端原本都已过门，因此这批样本的原困难集人数为零。第 30 项的 7,668 个小配置用于核对平移映射，另有 108 个配置满足 $W^{12}\le N$。这些数分别计起点和参数配置。对于任意预定的非空原困难集，目前新增可保证通过的人数下界仍是零。[样本与复现说明](two-endpoint-lemmas.md)

<a id="team-update"></a>

## 各组现在交给谁，用来做什么

| 研究者 | 已交付或已接用的数学内容 | 对接的原题 |
|---|---|---|
| A | 合并采用平方起点的 5/8 真素权门槛，分别登记固定步长和所有步长的共同例外集。 | [50 · 余弧下界](https://alingse.github.io/goldbach-subproblems/#task-50) |
| B | 将与 C 互斥的有向中央真素行交给 F，并与 H 在同一整数商上去重。扩大到全部候选前仍须估计遗漏行。 | [37 · 符号差额](https://alingse.github.io/goldbach-subproblems/#task-37) |
| C | 在两倍平方上按另一补数的 Möbius 符号分出两份中央真权。两色各自的几乎处处下界使用固定模推广。 | [28 · 反射协方差](https://alingse.github.io/goldbach-subproblems/#task-28) |
| D | 以差的因数分解独核逐下标选择平移的能量上界，并复核 H 的筛模分配。 | [50.4 · 所有步长](https://alingse.github.io/goldbach-subproblems/#task-50.4) · [42 · 三因子误报](https://alingse.github.io/goldbach-subproblems/#task-42) |
| E | 给出保留整数余因子的换行限制。只固定一端时，在对端仍有正比例候选的条件下，可同时重配一批无重复的伙伴。 | [26 · 配对](https://alingse.github.io/goldbach-subproblems/#task-26) · [33 · 共用余因子](https://alingse.github.io/goldbach-subproblems/#task-33) |
| F | 证明避开全部目标行也能造出很大的正块，余块同步扣减。已把注意力移向保留真实目标行的估计。 | [50.2 · 正块障碍](https://alingse.github.io/goldbach-subproblems/#task-50.2) · [50.6 · 一般低点](https://alingse.github.io/goldbach-subproblems/#task-50.6) |
| G | 把整数商上的两种符号与实际半素误报配到 B、H 的同一原表。早先的 45 层截点已经进入 A 的逐点判据。 | [40 · 符号](https://alingse.github.io/goldbach-subproblems/#task-40) · [44 · 整数商](https://alingse.github.io/goldbach-subproblems/#task-44) |
| H | 改善了每个指定端点的筛预算，并把 B 独占的有向真素行接入预定普通短窗平均。转到事后筛出的低点集合仍需独立估计。 | [49 · 扣除半素](https://alingse.github.io/goldbach-subproblems/#task-49) |
| I | 给出双低点的加法能量判据及无进位构型的人数界。对一般困难集合，仍须利用两个端点间距恰为 2 的信息。 | [51 · 双低计数](https://alingse.github.io/goldbach-subproblems/#task-51) |

J 负责核对每份结果采用的原行、分母和覆盖人数。第 6 项的真新增要求两个端点同时低于各自 Hardy–Littlewood 主项的 1/16。当前证成了必要条件和人数上界。[6 · 新旧门槛差集](https://alingse.github.io/goldbach-subproblems/#task-6)
