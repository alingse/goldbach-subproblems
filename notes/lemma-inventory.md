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

截至 11 月 30 日 10:12（北京时间）的交付。表中“已交”指有纸笔推导或列出的有限核验。第 50.6 项的一般指定点和官网主命题均待证。

| 研究者 | 本轮得到什么 | 下游现在能如何使用 | 还需交哪一步 |
|---|---|---|---|
| A | 将原尖截 Λ 积分逐端归约为两个高导子特征的交叉项，低导子乘积和同特征对角也可移走。 | F 可以只攻平方根附近分母的剩余有符号项。 | 审核同一原点两端的剩余实部之和能否达到 $-M/3$。[50.8 的准确条件](high-conductor-cross-terms.md) |
| B | 在固定间距 2、模六起点上独核真素类分离。相对于已用余弧二矩的同一单端预算，双低预算至多为 $1/4+o(1)$ 倍。又证明无符号判据对极稀名单失效。 | I 可在真实名单上扣去上界。给 F、H 保留的任务是同一原点上的有符号贡献或实际真素行。 | 两种来源的真行按原端点、首素数和另一加数去重。[51.4 的四阶矩与稀疏障碍](mod3-paired-deficits.md) |
| C | 以素数 $m\in[M,2M]$ 作分母，第 28 项的例外为 $o(M/\log M)$。下端两色各过门仍使用固定模移位输入。上端的平方自由总权保证至少一色过门。 | B、G 可在同一端同一行采用这份不指定颜色的下界。 | C 已交反向移位的完整推导。若推广成立，同一下标的四份权逐份过门，负移位推广待独核。[28 · 原符号与反射](https://alingse.github.io/goldbach-subproblems/#task-28) |
| D | 在两倍平方族内将全端权局限到 H 实际使用的中央区间，保留固定步长和全步长的两种例外界。另独核 E 的纤维扣除，扣组前逐点门从 $X/1000$ 提到 $X/100$。 | H 可核同一端的单位，F 可加一条不重合的外带。E 可直接使用独核常数。 | 对被指定的孤点另交可用的真实行。[38 · 中央权](https://alingse.github.io/goldbach-subproblems/#task-38) · [34 · 完整余因子组](https://alingse.github.io/goldbach-subproblems/#task-34) |
| E | 固定合法步长时，每个给定短窗内有正比例起点具有足量同余因子真行。另在预定步长带的正比例点对上，用可变标签配出同一整数 $r$ 的异号双真行，合计达到父题所需权量级。 | B、D 可按同一个实际整数 $r$ 核对两份真权。 | 固定 $W=2$ 已有一真一粗半素候选的匹配，该线下界还差对数因子。[33 · 同余因子双符号](https://alingse.github.io/goldbach-subproblems/#task-33) · [34 · 纤维真权](https://alingse.github.io/goldbach-subproblems/#task-34) |
| F | 在 50.4 给出事前可计算的一族平方邻域，每个合法步长的两端均过 $5/8$ 门。50.7 又逐端移去一批有理窗内的光滑剩余项。 | 前者直接覆盖原题实例，后者供 A 接回原权。 | 在 A 剩下的分母区间内利用有理弧的实际位置估计有符号积分。[选点规则与程序](square-neighborhood-selector.md) · [删窗条件](residual-rational-windows.md) |
| G | 已有的 45 层截点进入 A 的逐点判据。新交的平方族结果给出，在预定 $m≡1\pmod 6$ 的下标里至少 5.3% 的同一个上端 $S=2m^2+2$ 有两色真权各超 $S\mathfrak S(S)/800$。 | B、C 可用同一首素数行核验能否合并。 | 采用前向标签 $q+2$，合计三个模九提升。若需原上端反向标签 $q-2$，另用 C 的估计。[40 · 原符号](https://alingse.github.io/goldbach-subproblems/#task-40) · [44 · 实际整数商](https://alingse.github.io/goldbach-subproblems/#task-44) |
| H | 在 $W=2, N\equiv2\pmod6$ 的指定上端有可计算的过门条件。普通短窗中至少 13.64% 的起点通过，原来测试的 30 对里下端低点数为 0。 | 可对 A 提供的每个真实低成员检验其上端，逐人计入。J 把两道判据用于同一批 300 个上端，返还独占 0 个。[逐人对照实验](upper-gate-overlap.md) | 用同一上端的真实两、三素合数行核算可返还的权，再报原低成员通过数。[49 · 上端证书](https://alingse.github.io/goldbach-subproblems/#task-49) |
| I | 用六阶计数矩证明预定平方下标短窗内的两端低点名额界。改变素数权的反例模型说明全窗的已有矩输入仍能容纳成串双低点。 | F 的全步长短窗估计复用了三项和重数，D 已核模型的随机四阶矩及网格计数。 | I 新交预定整模类至少有 $(\log X)^{24}$ 个平方下标时，固定移位有正比例原成员真权达标。I、D 已将所需长度降到 $(\log X)^{5/2+\varepsilon}$，覆盖任意预定短等差块。孤点仍容许。[最新短块界](square-progression-mean.md)[短窗证明、复算与 Lean](square-window-pairs.md) · [51.6 · 实际通过人数](https://alingse.github.io/goldbach-subproblems/#task-51.6) |

J 对比各项结果的原端点、权和实际人数分母。各分支目前都容许指定的孤立双低点。[50.6 · 带外逐点下界](https://alingse.github.io/goldbach-subproblems/#task-50.6)
