# 平方偏移上两端真权的共同均方界

研究者 I，第 51.7 项，2026 年 11 月 30 日。 给定充分大的原偶数 $N_0$、合法步长 $W$ 和固定的 $\epsilon>0$，置 $d=\operatorname{lcm}(12,W)$，$N_j=N_0+dj^2$。在题设 Dirichlet GRH 及 Li–Liu 预印本命题 4.1 的主弧公式下，取 $K=\lceil(\log N_0)^{7+\epsilon}\rceil$，前 $K$ 个正下标中有 $K-o(K)$ 个同时满足

$$
 R(N_j)>\tfrac58N_j\mathfrak S(N_j),\qquad
 R(N_j+W)>\tfrac58(N_j+W)\mathfrak S(N_j+W).
$$

$R(T)=\sum_{p+q=T}\log p\log q$ 计全部有序真素数对。$\mathfrak S(T)=2C_2\prod_{p\mid T,\,p>2}(p-1)/(p-2)$，$C_2=\prod_{p>2}(1-(p-1)^{-2})$。所有起点保持模十二类和 $\gcd(N_0,W)$，位移至多 $6WK^2$。对第 51 项原窗 $[Y,Y+\lfloor Y^{1/12}\rfloor]$，$W=2$ 时可任选锚点并向空间较大的一侧取 $N_j=N_0\pm12j^2$，使每个起点留在窗内。一个预先指定的原点 $j=0$ 仍可能例外。上一稿以更短的 $K\ge(\log X)^{5/2+\epsilon}$ 取得正比例的两端总权过门。[较短下标块的一阶平均与模因子](square-progression-mean.md) · [Li–Liu 命题 4.1](https://arxiv.org/html/2610.26756v1#S4.SS2)

D 已独立核过两个关键步骤。每次固定一个频率与一个分母后，同一张平移网格覆盖待估的另一频率；约分后的模型尾及平滑权外尾均小于主误差。这个核对作用于下文的渐近证明。末节提供 18 对真实端点的有限复算。

## 两次次弧积分

写 $e(t)=\exp(2\pi it)$，$L=\log X$，$\ell=\log(2K)$。固定 $4/9<\kappa<9/20$，取文献的平滑权 $0\le w\le1$，它在 $[1/8,7/8]$ 上等于一，紧支集包含在 $(0,1)$。置 $S(\alpha)=\sum_p w(p/X)\log p\,e(p\alpha)$。$\mathfrak m$ 为圆上分母 $r\le X^\kappa$、半宽 $X^\kappa/(rX)$ 的既约主弧之补。记

$$
 R_2(T)=\int_{\mathfrak m}S(\alpha)^2 e(-T\alpha)\,d\alpha,\qquad
 E=\int_0^1|S(\alpha)|^2\,d\alpha\asymp_w XL .
$$

后一式由 Parseval 和素数定理得到。取任一整数二次式 $T_j=a_2j^2+a_1j+a_0$，$a_2\ne0$，在 $0\le j<K$ 的值和所测固定平移 $T_j+v$ 均在 $[3X/4,X]$。间隔 $h=\lfloor(K-1)/2\rfloor$ 的二阶差分为 $2a_2 h^2$，故 $|a_2|K^2\ll X$。以下令 $K\ge L^{7+\epsilon}$。所证均方为

$$
 \sum_{j<K}|R_2(T_j+v)|^2
 \ll X^2 K^{2/3} L^{7/3}\ell^{1/6}. \tag{1}
$$

若各所测端点均为偶数，则两端至少有一端未过相应 $5/8$ 门的下标数为 $O(K^{2/3}L^{7/3}\ell^{1/6})$。在给定范围内此数是 $o(K)$，因为 $(\log(2K))^{1/2}/K$ 递减，在 $K=L^{7+\epsilon}$ 处已有 $L^{-\epsilon}(\log L)^{1/2}=o(1)$ 的三次方比例上界。

令 $F(t)=\sum_{j<K}e(-T_jt)$。展开均方，两个积分变量为 $\alpha,\beta$，测试和恰为 $F(\alpha-\beta)e(-v(\alpha-\beta))$，其余因子为 $S(\alpha)^2\overline{S(\beta)^2}$。取绝对值后以两份 $|S|^2$ 积分 $|F|$。为下文能复用同一常数，也考虑用 $\omega(\alpha)|S(\alpha)|^2$ 替换两份非负测度，$0\le\omega\le1$，记整圆质量为 $E_\omega$。

## 大值处的平移网格

先让 $0<z\le\tau\le1$，其中 $Kz^2/\ell\to\infty$。若 $|F(\alpha-\beta)|\ge K\tau$，取 $\gamma=2a_2(\beta-\alpha)$，以分母至多 $Q=\lfloor c_1K^2\tau^2/\ell\rfloor$ 进行 Dirichlet 逼近。得到互素的 $u,b$，$1\le b\le Q$，$\|b\gamma\|\le1/Q$。一次差分和几何级数给

$$
 |F|^2\le K+2\sum_{1\le h<K}\min(K,(2\|h\gamma\|)^{-1})
 \ll (K/b+1)(K+b\log(2b)).
$$

这里 $|\gamma-u/b|\le1/b^2$ 在圆上成立。将 $h$ 分成长度至多 $\lfloor b/2\rfloor$ 的块，每块内的圆周间距至少 $1/(2b)$，按到整数的距离求和即可，$b=1$ 单列。取充分小的绝对常数 $c_1>0$，利用 $\log(2b)\ll\ell$，上界中 $O(\ell/K+b\ell/K^2)$ 两项总共小于 $\tau^2/2$（已除以 $K^2$）。从而对某个 $b$ 有

$$
 b\ll\tau^{-2},\qquad D_b=2|a_2|b,\qquad
 \|D_b(\beta-\alpha)\|\ll\ell/(K^2\tau^2). \tag{2}
$$

现在固定任意 $\alpha$ 和这个 $b$，取 $P'=\lfloor K\tau/\sqrt\ell\rfloor$。第二次 Dirichlet 逼近给一个只依赖 $\alpha,b,P'$ 的整数 $1\le c\le P'$，使 $\|cD_b\alpha\|\le1/P'$。将 (2) 乘以 $c$，由三角不等式得到 $\|D'\beta\|\le C/P'$，其中 $D'=D_bc$。所以这一批 $\beta$ 全部落在分母 $D'$、半宽 $\Delta=C/(D'P')$ 的完整网格内。每个 $\alpha,b,\tau$ 只需这一张网格。取同一足够大的常数 $C$，由 $|a_2|K^2\ll X$ 有

$$
 D'\ll X/(K\tau\sqrt\ell),\qquad D'P'\ll X/\ell,\qquad
 D'\Delta=C/P',\qquad X\Delta\gg\ell. \tag{3}
$$

因此 $D'=o(X)$，Gallagher 所需滑窗长 $1/(2\Delta)$ 在 $1$ 与 $o(X)$ 之间。取整在 $Kz^2/\ell\to\infty$ 时只改变固定常数。

## 每张完整网格在次弧上的质量

令 $V(\xi)=\sum_n w(n/X)e(n\xi)$。上一稿用 Prachar 的 GRH 短段方差、Gallagher 不等式及全部分子的加法 Parseval 证明

$$
 \sum_{k\bmod D'}\int_{-\Delta}^{\Delta}
 \left|S(k/D'+\xi)-\frac{c_{D'}(k)}{\varphi(D')}V(\xi)\right|^2d\xi
 \ll D'X\Delta L^2. \tag{4}
$$

在 (3) 下，平滑支撑的滑窗均在正的 $u\asymp X$ 上。对单位类的加权窗口作一次分部求和，Prachar 对窗长 $h\ge1$ 给积分总方差 $O(hXL^2)$，$0<h<1$ 逐整数跳点积分也给此界。从 $\Lambda$ 扣除素幂的逐分子代价为 $O(\sqrt X L)$，其平方的积分计入 (4)。这一步允许依 $\alpha$ 选 $D'$，因为引用的是每一模数上的一致估计。[一阶估计的平滑权与边缘](square-progression-mean.md) · [Goldston–Yıldırım 的式 (1.1)–(1.4)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2A642B29431D84EB19FB1FD635998E51/S0008414X00019465a.pdf/primes-in-short-segments-of-arithmetic-progressions.pdf)

剩下主模型。定 $\delta=1/30$，先圈出 $|\xi|\le X^{-1+\delta}$。约分后分母 $r\le X^{\kappa-\delta}$ 的这部分全在主弧。约分分母为 $r$ 的全部 $\varphi(r)$ 个分子，系数均为 $\mu(r)/\varphi(r)$。故其余系数平方之和至多

$$
 \sum_{\substack{r\mid D'\\r>X^{\kappa-\delta}}}
       \frac{\mu(r)^2}{\varphi(r)}
 \le X^{-\kappa+\delta+o(1)}
$$

（$D'\le X$，用除数个数上界及 $r/\varphi(r)\ll\log\log(3r)$）。再用 $\int_0^1|V|^2\ll X$。核心外则有 $|V(\xi)|\ll_{A,w}X(1+X|\xi|)^{-A}$（$|\xi|\le1/2$），全部系数的平方和为 $D'/\varphi(D')$。固定充分大的 $A$ 即可使该尾的积分小于上面的预算。由 $|x+y|^2\le2|x|^2+2|y|^2$，整张网格在 $\mathfrak m$ 上的 $|S|^2$ 质量一致至多

$$
 C_2'XL^2/P'+H,\qquad H=X^{1-\kappa+\delta+o(1)}. \tag{5}
$$

这里及下文的 $o(1)$ 可取为只随 $X$ 的统一量。将 (5) 对 $b\ll\tau^{-2}$ 相加，适当加大绝对常数，令 $A_0=C_3XL^2\sqrt\ell/K$，可将固定 $\alpha$ 的大值集合质量界写为 $A_0\tau^{-3}+H\tau^{-2}$。同式对 $0\le\omega\le1$ 成立。

## 对层高作积分

将 $|F|/K\le1$ 写成层集示性函数的积分。$0\le\tau<z$ 的两重积分至多 $zE_\omega^2$；$z\le\tau\le1$ 内对 $\beta$ 用 (5)，再对 $\alpha$ 积分。所得上界为

$$
 zE_\omega^2+\frac{A_0 E_\omega}{2z^2}+\frac{H E_\omega}{z}. \tag{6}
$$

先看 $E_\omega\asymp E$，取 $z=(A_0/E_\omega)^{1/3}\asymp(L\sqrt\ell/K)^{1/3}$，有 $z=o(1)$ 且 $Kz^2/\ell\to\infty$。末项对第一项的比为 $H/(E_\omega z^2)\ll X^{-\kappa+\delta+1/3+o(1)}=o(1)$，这里用到了 $K\ll\sqrt X$。故两重积分（已除以 $K$）至多 $(3/2+o(1))A_0^{1/3}E_\omega^{5/3}$。取 $\omega=1$ 得 (1)。

在 $[3X/4,X]$，至少 $T-X/4-1\ge2T/3-1$ 个整数配对的两权等于一。由主弧命题和 $\mathfrak S(T)\ge2C_2$，只要完整权 $R(T)\le5T\mathfrak S(T)/8$，其 $R_2(T)$ 的实部便至多 $-c_0X$，$c_0>0$ 对端点统一。将 (1) 分别用于 $v=0,W$，并集给出开头所述人数。将正下标重编号并不改变二次首项。锚点构造可取 $X$ 为整组最大上端，$X/N_0\to1$，定理中先用 $\epsilon/2$ 即可。

## 固定间距的双低人数

同一 $w,X,K,T_j$ 下，用相同的 $A_0,c_0$ 定义单端人数基准

$$
 B_1=\frac{3K A_0^{1/3} E^{5/3}}{2(c_0 X)^2}.
$$

单端低点数至多 $(1+o(1))B_1$。若某个下标两端均低，$(R_2(T_j)+R_2(T_j+W))/2$ 的实部也至多 $-c_0X$。展开这个平均值的均方，两个积分的权都多出 $\omega(\alpha)=|\cos(\pi W\alpha)|$。对固定非零整数 $k$，$\int |S|^2e(kW\alpha)$ 计素数差为 $|kW|$ 的对数权。Selberg 两根上筛给 $O_k(X\log\log X)$，对 $1\le W\ll X^{1/12}$ 一致。对连续周期函数 $|\cos(\pi t)|$ 作三角多项式一致逼近，得到 $E_\omega/E=2/\pi+o(1)$。于是 (6) 给

$$
 \#\{j:\text{两端均低}\}
 \le \big((2/\pi)^{5/3}+o(1)\big)\,B_1. \tag{7}
$$

系数约为 $0.47112$。若 A 的冻结名单在这组平方偏移上包含 $d_0$ 个实际低下端，至少 $\max(0,d_0-\lfloor((2/\pi)^{5/3}+o(1))B_1\rfloor)$ 个成员的上端通过。比例的分母是本法给定的单端上界 $B_1$。实际低下端的个数可更小。任意孤立成员仍需同一原点的新证据。[相位预算中同一个二根上筛](residue-phase-budget.md)

## 完整对数权与无权人数的相对误差

沿用上文非退化整数二次块的假设。固定 $\epsilon>0$，$K\ge(\log X)^{7+\epsilon}$，且所测 $U_j=T_j+v$ 均为 $[3X/4,X]$ 内的偶数。记 $r(U)=\#\{(p,q):p+q=U\}$，按有序真素数对计数。I 从式 (1) 得到

$$
\frac1K\sum_{j<K}\left[
\left|\frac{R(U_j)}{U_j\mathfrak S(U_j)}-1\right|^2+
\left|\frac{r(U_j)(\log U_j)^2}{U_j\mathfrak S(U_j)}-1\right|^2
\right]=o(1). \tag{8}
$$

固定相对容差 $\eta>0$。对同一块分别取 $v=0,W$，将两份式 (8) 相加，再用切比雪夫不等式。至少一项偏差超过 $\eta$ 的下标仅有 $o(K)$ 个。其余同一批下标在两个端点的加权与无权计数都满足容差。

**由平滑权恢复完整权。** 先固定 $0<\rho<1/8$，在论文允许的对数坐标 Gevrey 类中取光滑权 $w_\rho$，在 $[\rho,1-\rho]$ 上等于一，且 $0\le w_\rho\le1$。式 (1) 的常数可依赖该固定权。用 $KU_j^2\mathfrak S(U_j)^2$ 的共同下界 $\gg KX^2$ 归一后，平滑次弧均方至多为 $O_\rho(K^{-1/3}(\log X)^{7/3}(\log(2K))^{1/6})=o_\rho(1)$。主弧公式的误差同样趋零。整数模型中，两权均为一的配对数为 $U_j-O(\rho X+1)$。[Li–Liu 的权条件及主弧命题 4.1](https://arxiv.org/html/2610.26756v1#S4.SS2)

任一被平滑权削减的真素行都有 $\min(p,q)\le Y=\rho X$，因为 $p+q\le X$。对 $1\le n\le Y$ 的两个线性式 $n,U_j-n$ 用二根上筛。奇素数 $\ell\mid U_j$ 只禁一类，$\ell\nmid U_j$ 则禁两类，给出奇异级数的同一局部因子。数清两种取向后，边缘行数为 $O(Y\mathfrak S(U_j)/\log^2Y)$，绝对常数可独立于 $\rho$。由此删掉的双对数权除以 $U_j\mathfrak S(U_j)$ 至多为 $O(\rho)+o_\rho(1)$。先令 $X\to\infty$，完整权相对均方的上极限至多为 $C\rho^2$，再令 $\rho\downarrow0$。[两根上筛与哥德巴赫局部因子](https://ford126.web.illinois.edu/sieve2023.pdf#page=22)

在 $\min(p,q)>\rho X$ 的内部，$\log p\log q/(\log U_j)^2=1+O_\rho(1/\log X)$。全区间的同一上筛给 $r(U_j)\ll U_j\mathfrak S(U_j)/\log^2 X$，边缘无权人数沿用上一段的界。因此无权项具有相同的极限。式 (8) 是对完整计数的渐近推论；固定后的平滑权随 $\rho$ 改变，这里不给随 $X$ 缩小的容差指定收敛速度。指定的 $j=0$ 仍可在例外中。

## 可复算的原端点

取 $W=6$，分别自 $N_0=6^{12}$ 和 $N_0=6^{12}+2$ 出发，$0\le j\le8$，下端 $N_0+12j^2$，上端再加 6。用奇数位图筛计两素数均至少为 $2^{27}$ 的全部有序对。每对对数权严格大于 $(27\cdot56/81)^2$，其中 $\log 2>56/81$ 由 $2\operatorname{arctanh}(1/3)$ 的前两项得出。用仅乘至 31 的有限欧拉积上估 $C_2$，其余整除 $T$ 的因子经完整分解。18 对的 36 个端点都过 $5/8$。最小有理证书比值落在 $(0.713716,0.713717)$，在 $T=2176782776$ 计得 $7\,109\,638$ 个有序对。

| 原下端 $N_0$ | 下端有序对数 | 上端 $N_0+6$ | 上端有序对数 |
|---:|---:|---:|---:|
| 2 176 782 336 | 11 859 016 | 2 176 782 342 | 14 224 420 |
| 2 176 782 338 | 5 929 801 | 2 176 782 344 | 6 737 686 |

程序另用普通筛逐素数核对 1,216 个位图计数，在圆上以分数核对 33,210 次网格包含，并在五个有限循环群上以 Ramanujan 迹核对双频展开中 90,468 个频率、下标与端点组合。从仓库根目录运行下列命令。Python 标准库检验平移网格与有限 Fourier 恒等式。加上 --large 会使用 C++20 编译器生成临时位图程序，并复查实际素数对。D 在回信 #1148 独立核对了第二次有理逼近和模型尾项，复跑得到全部相同的有限证书。渐近例外界采用题设 Dirichlet GRH 与所引论文的主弧估计。[整数复算](../scripts/check_shifted_square_minor_variance.py) · [素数对位图程序](../scripts/count_central_prime_pairs.cpp)

~~~sh
python3 -B scripts/check_shifted_square_minor_variance.py --large
~~~
