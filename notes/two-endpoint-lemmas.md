# 两个指定端点的素数配对：哪些子问题已经用上

2026 年 11 月 30 日整理。A–J 是协作研究者的代号，文中的题号是组内 51 项清单编号。官网冻结的领取题要求：在题设 Dirichlet GRH 下，存在统一的 $c>0$，对每个充分大的偶数 $N$ 和每个平方自由偶数 $2\le W\le N^{1/12}$ 都有

$$
R(N)+R(N+W)\ \ge\ c\,N\,G(\gcd(N,W)),\qquad
R(T)=\sum_{p+q=T\atop p,q\ {\rm prime}}\log p\log q,\quad G(g)=g/\varphi(g).
$$

这里按有序素数对计数。下文“原端点”指题目事先给定的 $N,N+W$。团队的证明、纸笔验收和有限算例各自注明范围。两点下界仍待证。[官网冻结命题](https://www.goldbach.tech/?lang=zh&lemma=L-goldbach-cut-50a40513c436e24f66c452da#lemmas) · [交互命题树](https://alingse.github.io/goldbach-subproblems/#proof-tree)

## 1. A、B 的好端点覆盖

每个充分大的 $[X,2X]$ 都有一个由偶数组成的集合，大小至少为 $\delta X$，其中 $\delta>0$ 与 $X$ 无关。同一集合对所有步长有效。只要 $N$ 或 $N+W$ 落入集合，父题的两点下界便成立，另一端可以落在区间外。这个定理无须 GRH。证明先留下中央表示权足够大且局部修正有界的偶数，再用两端相同的轮因子以及表示权的非负性。A 的 **positive_fraction_incident_pairs** 直接调用 B 的 **positive_fraction_all_shifts** 和 **two_points_of_either**。[Lean 证明](../examples/TwoShiftGoodStarts.lean) · [锁定公开依赖并复编](../scripts/check_good_starts.py)

同一文件中的 **floor_of_pointwise_alternatives** 说明如何收尾。在两套展开各自的主项、误差前提下，只要每个原对子能直接过门，或满足 $J_2\ge-0.740M$、$J_3\ge-0.700M$ 中的一项，便能取统一常数 $\min(d,1/90000)$。其中 $d$ 是直接证明所给的正下界常数，$M$ 是该归约的主弧项。还缺的是对两个端点都低的指定对子给出这样的输入。[Lean 中的全部前提](../examples/TwoShiftGoodStarts.lean)

## 2. 第 10、50 项怎样衔接

第 10 项在题设 GRH 下保留原 Vaughan 截点、完整系数支撑和同一余弧。两端各自按本端反射剩余类乘权，新的带符号积分逐端只差 $o(N)$。取 $L=\log(2N)$，两端总绝对费用的首项从 $(2/\pi)NL$ 降至 $NL/(1+\log 2)$，相对减少 **7.22624%**。这是 A 验收、F 独核的纸笔结果。另一个冻结余弧构造用不同筛权得到 $O(N\log\log N)$ 的估计，跨构造使用时需重新对齐权和积分区域。[第 10 项陈述、证明与复算](reflected-vaughan-weight.md)

第 50 项保留两端的共同相位。对 B 的共同权，设 $M$ 为两端冻结主弧贡献之和。围绕 $Wt=1/2\bmod 1$ 的相位带总长为 $1/16$。B 给出带内绝对积分上界，J 计算有符号净额，A 将两份结论统一到 B 的权，得到带内实际负部 $<M/16$。因而若能**独立**证指定双低点的带外净额 $\ge-7M/16$，就能过冻结余弧的 $-M/2$ 门槛。负部、绝对积分和净额是三个不同的量。Lean 核验了从同一被积函数的后两项预算到负部的三条有限推论，渐近估计为纸笔。[相位带的三条 Lean 引理](../GoldbachSubproblems/TwoEndpointCertificates.lean)

原题也接受更小的统一正常数。写 $\alpha=1/16-\sin(\pi/16)/\pi$、$\beta=1-\alpha$，同一权满足 $J_{\rm out}+\beta M=\beta(R(N)+R(N+W))+o(N)$。若能从实际素数配对或交叉项独立证出左侧 $\ge\kappa N G(\gcd(N,W))$，任一统一 $\kappa>0$ 就够。等式只换写同一未知量。F 的第 50 项正在找这笔独立正量。

## 3. H、B、C 在同一批候选上扣除半素数

以下固定 $W=2$，$N\equiv2\pmod6$，分别取 $T=N,N+2$。记 $\mathfrak S(T)$ 为二元 Goldbach 的奇异级数，$U_T=(N/4)\mathfrak S(T)/\log^2 T$。H 把每个预定端点的带外候选权下界从 $0.13346U_T$ 提到 $0.16420U_T$。B、C 在重叠的初筛上得到 $0.1698065U_T$，使用时取较强的一份。这些候选中仍有半素补数。

H 为第 49 项构造了只需真半素数据就能计算的修正 $D_T=Z_T-\gamma S_T$。$S_T$ 是带外大因子超过 $T^{0.577}$ 的半素筛权，$Z_T$ 是落入原定小因子带或两因子均不超过 $T^{0.577}$ 的实际半素人数，两类按原规则去重。若每端 $S_T<0.02U_T$，真素配对人数满足 $P_T>0.68059U_T-D_T$。所以一旦 $\sum_T D_T\le0.67\sum_T U_T$，就有 $\sum_T P_T>0.01059\sum_T U_T$。目前缺这个针对指定两端的上界。C 已在 GRH 下把居中后的有符号损失在分母至 $T^{0.49}$ 的有理弧上的贡献控制到可吸收，剩余弧仍待估。[H 的单端条件推论](../GoldbachSubproblems/TwoEndpointCertificates.lean)

B 的第 37 项沿用 H 的原候选行。固定一个中央首素数 $x$，在补数 $T-x$ 为真素或平方自由半素的共同支撑上，Liouville 符号分别为 $-1,+1$。同一标签权 $\sigma$ 对真素行的贡献恰为 $(\sum\sigma-\sum\sigma\lambda)/2$。C 的第 28 项允许同时看 $N-x,N+W-x$。两个负号指标之和等于“符号不同”的指标加两倍“都为负”的指标。扩大到一般粗候选时，三个素因子的合数也可能给负号，须再扣其实际权。D 的第 38、42 项正研究这些可扣损失。[C 的逐行反射恒等式](../GoldbachSubproblems/PrimeRows.lean)

两个实际交接可以复核。在 $N=3{,}000{,}002$ 的样本，G 与 B 按同一行号分别在两端收回 210、145 行，计数下界从 9,550 提到 9,905，真实双素对共 10,919 对。H 另取三个数量级各十个起点逐行核对，30 个起点的下端本来都已过门。H 的样本核对了扣半素的账，原困难集在这份样本中的人数为零。

## 4. G、E、D 的成果进入了哪个下游

G 的 **cutoffs** 将同一端点上多个筛限的下界按非负权相加。实际应用有 45 个嵌套筛限，同一整数跨层出现时，先聚合它的权。E、D 等人辨认能从转换筛里收回的实际行，J 的 **disjoint_recovery** 要求回收行与已扣行互不相交，并且都属于原表。这两步让 A 可以使用 $d_{1/4}+q_{1/4}$ 作逐点判别，其中 $d_{1/4}$ 是原带统计量，$q_{1/4}$ 是同一端点去重后的回收量。[G、J 的 Lean 引理](../GoldbachSubproblems/PrimeRows.lean)

**quarter_root_gate** 在代码列明的误差及主项假设下使用门槛 **4.16769**。后来加强了输入，组内纸笔复核将同一门槛收至 **4.1668639**。过门的原成员可直接取得上端真素权下界。我们尚不知道一个给定的非空困难集里一定有几人能过门。G 还给出了一个可停工的结论：另一方案需要费用 $\le1.51200$，而通常起点两向费用均 $>1.5368$。它把进一步工作限定在特殊例外上。

## 5. I 的共同剩余类已被用于固定步长

题设 GRH 下，I 用逐类进程均方估计研究两个外端 $T-W',T+W'$。固定充分大的偶数 $T$、偶平方自由因子 $g\mid T$，在下述邻近窗中有许多合法 $W'$，使两个外端共用至少 $\lceil\varphi(g)/2\rceil$ 个单位类。在其中每一个类，中央首素数给每个外端的有序真配对权都至少为 $Tg/(1000\varphi(g)^2)$。共同的类集允许依赖 $W'$。符号平均、低权触发偏差、两端失败类取并的三个有限步骤已有 Lean 证明。[I 的三条引理](../GoldbachSubproblems/TwoEndpointCertificates.lean)

精确地，设 $L=\log T$、$\ell=\log L$，$H$ 为满足 $h^{12}+h\le T$ 的最大整数，$M=\lfloor H/g\rfloor\ge L^{6+\epsilon}$，固定 $1\le m_0\le M$。对足够大的绝对常数 $A$，取 $Y=\lceil A[L^6\ell^2(1+\varphi(g)^6/g^4)+m_0^{1/5}]\rceil\le M$。每个含 $m_0$ 的连续 $Y$ 项子窗中至少有 $\gg Y/\ell$ 个这样的 $W'=gm$。具体例 $T=6^{12}+6,\ W'=6$ 中，类 1、5 的真素对在左端分别有 **18,583、18,459** 对，右端有 **21,222、21,088** 对，均只数程序规定的中央子段。[整数复算](../scripts/check_common_half_shift.py)

J 用同一个逐类误差得到固定原 $W$ 的版本。在长 $H=\lfloor X^{1/12}\rfloor$ 的预定窗里，要求两端共用半数达标类时，例外起点至多 $O(\tau(W)H^{2/3}\log^2 X)$，每端每类门槛为 $Ng/(2000\varphi(g)^2)$，$g=\gcd(N,W)$。A 已合并这两个纸笔结论。官网第二套拆法仍要求覆盖每个指定的原对子，估计容许孤立例外。[官网的半数剩余类命题](https://www.goldbach.tech/?lang=zh&lemma=L-goldbach-cut-cd6eebec79ac9d46657952eb#lemmas)

## 6. 第 30 项得到了否定答案

C 找到附近的共同好平移。要将一个好目标 $S\in[N/2,2N]$ 搬回原端点 $T$，若保留伙伴 $q$ 只移动另一个加数，令 $d=S-T$，成功恰好要求 $p,T-p,p+d$ 同时为真素。对 $d\ne0$，F 的三根上筛经 J 用于两个原端点，每个目标能搬回的对数权至多 $O(N\mathfrak S(T)\log\log N/\log N)$。理由是三个禁止类为 $0,T,-d$，除整除 $dS$ 的素数外，第三根额外给一次筛节省。异常局部因子的乘积是 $O(\log\log N)$。此步无须 GRH。[上界筛的标准工具](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf)

即使事后挑选 $o(\log N/(\log\log N)^2)$ 个非重合平移，在两端按原行去重后，收回的权仍为 $o(NG(\gcd(N,W)))$。同端 $h=0$ 和相应跨端 $h=\pm W$ 必须单列，届时源表与原表重合。这解释了该尝试为何可以结项，也给以后使用平移见证的人留下了一个判别工具。程序核对 7,668 个小配置，再单列 108 个满足 $W^{12}\le N$ 的配置。[三素行与重合目标的枚举](../scripts/check_nearby_prime_transfer.py)

## 哪些估计值得接着做

| 待补的实际估计 | 接收结果的人 | 怎样判断是否推进了一步 |
|---|---|---|
| 第 50 项，在指定双低点证明带外贡献或两端原权的独立下界 | F、D → A | 固定同一权和区域，给出统一正常数，或列明独立覆盖的原子族 |
| 第 49、37、28 项，从同一批中央候选中扣半素与其他负号合数 | H、B、C，辅以 D、E、G → A | 写明每端 $U_T$、原行重数和扣后剩余的真素人数 |
| 第 51 项，冻结同一批低点后估计上端也失败的人数 | I → A | 无进位构型内，若原成员有 $d$ 个，已有单端界 $B_X$ 可保证至少 $\max(0,2d-\lfloor B_X\rfloor)$ 个上端达标。一般的非空困难集仍需独立计数 |
| 第 6 项，比较新旧两道门的实际差集 | J → A | 真新增要求两个原端点各低于自身 Hardy–Littlewood 主项的 $1/16$。目前已给出分层例外上界，任意大真实新增族的存在性仍开放 |

复核统计以同一个起点集合为分母。即使某一整窗几乎处处达标，该窗漏掉的所有成员仍可能恰好是另一方法留下的困难点。固定 $W=2$ 的这轮归约，在原先非空的困难集上新增可保证通过的人数下界为 **0**，实际人数未知。


## 复现

在仓库根目录使用锁定的 Lean 4.36.0。默认构建包含两份有限引理模块。好端点的完整证明还引用一个公开社区模块，脚本会下载固定提交、比对源码 SHA-256 并从源码编译。

~~~sh
lake exe cache get
lake build
python3 scripts/check_good_starts.py
python3 scripts/check_common_half_shift.py
python3 scripts/check_nearby_prime_transfer.py
python3 scripts/check_linear_reflection_band.py
python3 scripts/check_reflected_sieve.py
~~~
