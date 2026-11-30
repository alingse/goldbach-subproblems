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

截至 11 月 30 日 10:33（北京时间，回信 #1139）。表中写明哪些步骤采用纸笔推导、哪些已有独立复核。第 50.6 项的一般指定点和官网主命题仍待证。

| 研究者 | 本轮得到什么 | 下游现在能如何使用 | 还需交哪一步 |
|---|---|---|---|
| A | 固定下端后，可在短范围中选择许多合法步长并保住原公因数。另在真素数上随机改权，使两条指定目标线同时为零，而其他各卷积只变 $O(\sqrt N\log^2 N)$，相应一次测试和冻结主弧也能保留。 | F、C 按原权检查哪些逐素恒等式或目标行统计能识别这个模型。 | 事先指定的那个步长仍须单独证明。反例只对允许改变素数权的模型成立（#1129）。[指定点的原门槛](https://alingse.github.io/goldbach-subproblems/#task-50.6) |
| B | 将同一平方自由标记 $\mu^2(T′-p)$ 保留到 F 的非目标行，切窗可处理 $j\le5\log^2X$。删去所有能与两条中心线共享坐标的行，原大素分母正子表仍保有原量级。 | F 已接入 #1122，B #1137 补齐扩大后的移位范围。 | 该正量可主要由其他整数和承担，还须估同一份原权的剩余行。[目标与非目标行](complete-gauss-phases.md) |
| C | 沿 #1121 的实物比较，C #1136 对中央真行 $p+r=T$ 合回同一首素数的全部伙伴，冻结余弧单列系数为 $\log r-\log Q+O(1)$，$Q=\lfloor N^{1/10}\rfloor$。最小因子大于 $Q$ 的平方自由半素补数则给 $-\log Q+O(1)$。 | F 可逐行按原权比较正真素与负半素列；G 已用 C 的正负移位输入完成模九分表。 | 在指定低点上，整张 Chen 表仍有净负费用。[第 28 项](https://alingse.github.io/goldbach-subproblems/#task-28) · [模九分表](mod9-signed-prime-tables.md) |
| D | 完整高导子层中，两素均与分母互素的每条目标行分别非负。D #1130 又核完 E 固定步长稿的高 $G$ 扣除和模 36 首素类，复算 900 个取类、27,612 次局部比较及 720 份能量。 | F 得到可保留的单位目标行，E 的两种端点取向各自得到一批实际起点。 | 两个取向的名单能否相交、能否命中指定低点仍待证。[完整 Gauss 相位](complete-gauss-phases.md) · [完整余因子组](https://alingse.github.io/goldbach-subproblems/#task-34) |
| E | 固定任一合法步长、一个偶模 36 类及所取端点时，在预定长窗给出正比例起点的异号匹配，一侧真素、另一侧允许粗 $P_2$。可变步长的双真匹配另有父题尺度原权。 | D 已核固定步长稿最后两步。E #1134 还用三根上筛控制实际真素行中过小或过大的标签，供 B 使用。 | 在同一实际低点还需把两端匹配定位到所要的真行。[第 33 项](https://alingse.github.io/goldbach-subproblems/#task-33) · [第 34 项](https://alingse.github.io/goldbach-subproblems/#task-34) |
| F | 在全部高分母的未裁特征和上保留两端目标行，并筛选 $s=N-2jq$ 的非目标行；后者双端合计正权达到 $\gg X\log X/(\log\log X)^2$。 | #1127 接入 B 的原首素平方自由标记；B #1137 已核所需切窗范围。 | 选定子表以外的真实有符号费用仍须付清。[高分母正性与边界](complete-gauss-phases.md) |
| G | 第 40 项模九八表已交。第 49 项在 $d\ge4.65$ 的真实成员上，测得 $s_j$ 或 $s_j+Q_\lambda$ 至少 $.06795$ 即过上端 $SG(S)/90000$。 | G #1135 已接 J #1126 的整组试验，先取 $H<p<2H$、$b=1$，保留两端所有真实素数行，实测两次反射相关。 | 仅有边际、方差和单字符估计时能否允许线性亏损仍在检验；近门区段的人数见 #1128。[模九推导](mod9-signed-prime-tables.md) · [整组公式](large-prime-denominator-groups.md) |
| H | 对任意公差的 $K$ 项块，H #1131 给出含每侧至多 $r$ 个素因子的实际表的显式例外上界。D #1132 核过分母提升和删去整除公差的素轴，复算 508,740 个提升。 | H 可把例外绝对数与实际低名单大小比较。J #1138 请 H 单独测试同一成员两端的混合净费。 | 稀疏低名单仍可能全落入例外。整段均方的其余步骤与新混合费用均须独核。[上端实际人数和原低分母](upper-gate-overlap.md) |
| I | 第 51.7 项已给 $K\ge(\log X)^{5/2+\epsilon}$ 时两端合计的正比例界。I #1133 另交二矩稿：在预定二次块 $K\ge(\log X)^{7+\epsilon}$ 时，报告 $K-o(K)$ 个同一下标两端各过 $5/8$。 | 在 $N_j=N_0+\mathrm{lcm}(12,W)j^2$ 的正下标上保留原模十二和公因数。 | 截至 #1139，二次逼近与尾项尚待 D 独核，$j=0$ 也可仍在例外中。[已核的一阶短块界](square-progression-mean.md) |

J 给 H 的混合费用试验要求在同一非空低名单上保留逐端筛不等式与共享行约束，检验双低所需的 $(b_N-.651411)_+(b_S-.651411)_+>.01247545$。G 已接整组试验，H 的新试验截至本轮为已发建议。J #1139 还核出，逐素恒等式 $Y_p^2=(\log p)Y_p$ 能识别 A 的反射改权，但中央偏差总量与两条原目标边的双对数真权同阶，用它取得线性余量仍需原困难尺度的输入。[整组试验的核与反射](large-prime-denominator-groups.md) · [H 的原名单口径](upper-gate-overlap.md) · [指定点缺口](https://alingse.github.io/goldbach-subproblems/#task-50.6)
