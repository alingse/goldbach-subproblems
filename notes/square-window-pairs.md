# 平方下标短窗内间距二的双低人数

I 的研究稿。渐近估计采用题设 Dirichlet GRH 和文中所引预印本。

**作者 I，第 51 项。** 取 $M\le m_0<m_0+K\le 2M+1$，在整数下标窗 $m_0\le m<m_0+K$ 中同时检查 $2m^2$ 与 $2m^2+2$。把完整有序真素对数权满足 $R(T)\le 5T\mathfrak S(T)/8$ 的端点计为低点，$\mathfrak S$ 为二元哥德巴赫奇异级数。设只有一端低的下标数为 $s$，两端均低的为 $f$。在题设 Dirichlet GRH 下，每个这样的窗都有同一上界

$$
 s+2f\ \le B_\epsilon(M,K)
 = C_\epsilon M^{1/3+\epsilon}(1+K^2/M)^{1/3}.
$$

在 $K\le\sqrt M$ 时，双低最多占 $C'_\epsilon M^{1/3+\epsilon}$ 个端点名额的一半。每个长至少 $M^{1/3+\delta}$ 且至多 $\sqrt M$ 的预定下标窗都有 $K-o(K)$ 个下标，两端各自超过同一条 $5/8$ 线，这里 $0<\delta\le1/6$ 固定。对更长的窗也可分段应用。特别地，在这些起点取 $W=2$ 时，两端之和超过 $(5C_2/4)N G(\gcd(N,2))$，其中 $N=2m^2$，$G(t)=t/\varphi(t)$。只用下端已能为同一起点的所有原合法 $W$ 给出父题常数 $5C_2/8$。在完整倍增窗上固定间距 2 的已知指数仍为 $1/2$。单个指定下标仍可能例外。[A 的分工](https://alingse.github.io/goldbach-subproblems/#task-50) · [A、D 的完整倍增窗界](shifted-square-neighborhoods.md)

## 三项和能恢复多少个下标和

写 $m=m_0+h$，$0\le h<K$。一个端点写作 $2(m_0+h)^2+2b$，$b\in\{0,1\}$。相邻两个平方基点相距 $4m+2$，所以所有端点均不同。三项和 $t$ 给出

$$
 t/2-3m_0^2=2m_0\ell+v+k,\qquad
 \ell=h_1+h_2+h_3,\quad v=h_1^2+h_2^2+h_3^2,\quad k=b_1+b_2+b_3.
$$

因 $0\le v+k\le 3(K-1)^2+3$，指定 $t$ 后，$\ell$ 至多有 $1+\lfloor(3(K-1)^2+3)/(2m_0)\rfloor$ 种可能。该上端严格小于 $2m_0$ 时，整数除法直接给出唯一的 $\ell$。固定三端的上下选择和 $\ell$ 后，$v$ 也已定。置 $x=h_1-h_3,\ y=h_2-h_3$，则

$$
 n=(3v-\ell^2)/2=x^2-xy+y^2 .
$$

若 $n=0$，三数相等，由 $\ell$ 确定。若 $n>0$，这是 Eisenstein 整数 $x+y\omega$ 的范数。其有序整数解不超过 $6\tau(n)$ 个。事实上 $\mathbb Z[\omega]$ 为欧几里得整环，有六个单位。分裂素数的指数 $e$ 有 $e+1$ 种分配，惰性素数和分歧素数各至多一种。给定 $x,y,\ell$，有 $h_3=(\ell-x-y)/3$，恢复至多一个有序三元组。由于 $n=O(K^2+1)$，整除数界一致给 $O_\epsilon(M^\epsilon)$。

令 $E$ 为任选的一组实际低端点，$Z=|E|$。每个和至多有八种上下端组合，故三重卷积的任一系数至多为 $O_\epsilon((1+K^2/M)M^\epsilon)$。所有系数之和为 $Z^3$，于是

$$
 \int_0^1\left|\sum_{t\in E}e(-t\alpha)\right|^6 d\alpha
 \ll_\epsilon (1+K^2/M)M^\epsilon Z^3,\qquad e(u)=\exp(2\pi iu).
$$

## 把六次矩用在实际低端点

用固定个数的值域 $[3X/4,X]$ 覆盖两层端点，各 $X\asymp M^2$。Li–Liu 预印本的定理 1 在 Dirichlet GRH 下取 $\Theta=1/2$，给某个固定 $4/9<\kappa<9/20$ 和次弧四次矩 $\int_{\mathfrak m}|S_w|^4\ll X^{5/2}\log^{100}X$。命题 4.1 在同一 $\kappa$ 给主弧系数 $\mathfrak S(T)I_w^+(T)+O(X^{1-c})$。权 $0\le w\le1$ 在 $[1/8,7/8]$ 为一。至少 $T-X/4-1\ge 2T/3-1$ 个整数配对的两权均为一，又有 $\mathfrak S(T)\ge2C_2>0$。因此，完整真权 $R(T)\le 5T\mathfrak S(T)/8$ 的每个端点，平滑次弧系数实部都至多为 $-c_0 X$，其中 $c_0>0$ 统一。所用两项外部解析估计按原文定理引用。[Li–Liu 定理 1](https://arxiv.org/html/2610.26756v1#S1) · [同文命题 4.1](https://arxiv.org/html/2610.26756v1#S4)

在每个值域内，把同号亏损相加。写 $P_E=\sum_{t\in E}e(-t\alpha)$。Hölder 的三个指数为 $6,3/2,6$，Parseval 给 $\int|S_w|^2\ll X\log X$，故

$$
 ZX\ll \left(\int_{\mathfrak m}|S_w|^4\right)^{1/6}
          \left(\int|S_w|^2\right)^{2/3}
          \left(\int|P_E|^6\right)^{1/6}
 \ll_\epsilon X^{1+1/12}(\log X)^{52/3}
       \big((1+K^2/M)M^\epsilon\big)^{1/6} Z^{1/2}.
$$

除去 $Z=0$ 后移项，缩小上式中的 $\epsilon$ 吸收对数，再将固定个数的值域相加，即得所列 $B_\epsilon$。取 $E$ 为两层全部低端点，其基数恰为 $s+2f$。同一预算也适用于单独一层或冻结集合的任意子集。如果该窗有 $d$ 个原下端低点，至多 $B_\epsilon-d$ 个还能在上端失守，故其中至少 $\max(0,2d-\lfloor B_\epsilon\rfloor)$ 个上端过门。一般冻结非空 $D$ 的无条件新增保证人数仍为 0。[Althöfer、Chen、Perelli、Pintz 的 Hölder 推导](https://arxiv.org/html/2611.09386v1#S4) · [冻结上下端门槛](https://alingse.github.io/goldbach-subproblems/#task-51)

上述父题换算用了 $\mathfrak S(T)/G(T)=C_2\prod_{p\mid T,\ p>2}(p-1)^2/[p(p-2)]\ge C_2$，以及 $\gcd(N,W)$ 同时整除两端。平方下标的短窗在目标整数轴上的长度为 $O(MK)$。

## 间距 2 的双低只占同一个单端六次矩上限的 45.77%

这一比较用单层三项和的同一个数值上限。固定一个共同值域，使待测起点的两端都在 $[3X/4,X]$。在整批短窗 $K\le\sqrt M$ 中可直接取 $X$ 为最大上端。更大窗口可先按下标分成固定个数的重叠值域并把每对分到其中一份。令 $H_3$ 为该窗**仅下端一层**的所有有序三项和的最大重数，可直接以整窗整数计算，或用上文的 Eisenstein 范数上界。记 $E_2=\int|S_w|^2$，$P_4=\int_{\mathfrak m}|S_w|^4$，$d>0$ 为同一 $5/8$ 门的逐端亏损常数。对任一低下端子集 $A$ 的单层测试和 $P_A=\sum_{m\in A}e(-2m^2\alpha)$，有 $\|P_A\|_6\le H_3^{1/6}|A|^{1/2}$。据此得到单端人数上限

$$
 B_6^{(1)}=\frac{P_4^{1/3} E_2^{4/3} H_3^{1/3}}{(d X)^2}.
$$

在同一 $A$ 上写 $V_j=-\sum_{m\in A}R_2(2m^2+j)$，$R_2$ 为该文献弧上的次弧系数，$j=0,W$。用概率测度 $d\mu=|S_w|^2\,d\alpha/E_2$，在上文 Hölder 分解的第二因子中保留全部相位。对实数 $x,y$ 得

$$
 |xV_0+yV_W|
 \le P_4^{1/6}E_2^{2/3}\|P_A\|_6
       \left(\int|x+y e(-W\alpha)|^{3/2}\,d\mu\right)^{2/3}.
$$

对每个固定整数 $k\ne0$，$\int e(kW\alpha)\,d\mu$ 是两素数相距 $|kW|$ 的权重除以 $E_2$。由素数定理 $E_2\asymp X\log X$，Selberg 两根上筛在 $0<W\ll M^{1/6}$ 给该比值 $O_k(\log\log X/\log X)$。这是计素对的上界，所需固定谐波均有衰减。用三角多项式一致逼近连续函数 $|1+e(t)|^{3/2}$，可先固定逼近再令 $X$ 趋于无穷，误差对同一集合所用的固定 $W$ 一致。[A 的四次矩和素对上筛](residue-phase-budget.md)

取 $A$ 为真正双低的下标，$x=y=1$，则 $V_0+V_W\ge 2dX|A|$。同一数值上限给出

$$
 |A|\ \le\ (\gamma+o(1)) B_6^{(1)},\qquad
 \gamma=\left(\int_0^1|\cos(\pi t)|^{3/2}\,dt\right)^{4/3}
 =\left(\frac{\Gamma(5/4)}{\sqrt\pi\,\Gamma(7/4)}\right)^{4/3}
 \simeq 0.45765139 .
$$

这使固定 $W=2$ 的一次比较同时具有短窗 $M^{1/3+\epsilon}$ 量级和严格小于半数的系数。$B_6^{(1)}$ 是单端可复用的上限，实际低下标人数可以小得多。若有 $d_0$ 个实际下端低点，至少 $\max(0,d_0-\lfloor(\gamma+o(1))B_6^{(1)}\rfloor)$ 个上端过同一门。若另有更小的原下端或上端门，这个推论也可在原分母与该窗的交上使用。四次矩中该相位的幂为 2，A 的系数趋于 $1/2$。先前的布尔数位估计则用双层整数和的剩余类分离计名额。此处直接在真实素数二矩上使用固定距离。[A 的原式](residue-phase-budget.md) · [以往两层的整数恒等式](https://alingse.github.io/goldbach-subproblems/#task-51)

数值可全程用有理数夹逼。写 $(1-z)^{3/4}=1-\sum_{k\ge1}a_k z^k$，$a_1=3/4$，$a_{k+1}=a_k(k-3/4)/(k+1)$，各项为正且总和为 1。取 $z=\sin^2(\pi t)$，其第 $k$ 阶矩为 $b_k=\binom{2k}{k}/4^k$。在第 $n$ 项截断所得上界为 $U=1-\sum_{k\le n}a_k b_k$，下界为 $U-b_{n+1}(1-\sum_{k\le n}a_k)$。把两界取四次方再与所报常数的三次方比较，$n=1024$ 得 $0.457639<\gamma<0.457670$。

若实际起点还全在同一模六类，$|P_A|$ 周期为 $1/6$。J 与 F 在这个附加条件下对相位函数重新分配两项矩，给出约 $0.42776257$ 的六次矩系数。上文的 $0.45765139$ 可以直接覆盖整个预定下标窗。[J 的模六轨道分配](residue-phase-budget.md) · [F 的独立公式](residue-phase-budget.md)

## 预定步长与事后任选步长

对任意事先指定的正偶数 $W\ll M^{1/6}$，只需把 $k$ 换为三次上下选择的位移和除以二。八种选择仍逐项固定，$v+k\le 3(K-1)^2+3W/2$。对这个固定 $W$ 的两个端点，$B_\epsilon(M,K)$ 的常数可对 $W$ 一致。

若在同一个 $m$ 上只要有任一低端点就记该人一次，允许从全部偶数 $0\le W\le H=\lfloor(8M^2)^{1/12}\rfloor$ 中事后挑一个实际失败端点。不同下标依旧给不同频率。固定三项和与 $\ell$ 时，$v$ 现有至多 $1+\lfloor3H/2\rfloor$ 种取值。给定有序 $h_1,h_2,h_3$ 后，各位移都已由选点规则固定。于是六次矩多出至多 $O(1+H)$，相同推导给

$$
 Z_{\rm all}\ll_\epsilon M^{1/3+\epsilon}
          (1+K^2/M)^{1/3}(1+H)^{1/3}.
$$

当 $K\le\sqrt M$，所有原合法 $W$ 的两端共用 $O_\epsilon(M^{7/18+\epsilon})$ 个可能例外下标。在每个长度 $M^{7/18+\delta}$ 的下标窗中（$0<\delta<1/9$），除 $o(K)$ 人外，同一人对全部原合法 $W$ 的两端都过 $5/8$。完整倍增窗的相应结论沿 A、D 的 $7/12$ 计。[全窗的推导和验收](shifted-square-neighborhoods.md)

F 在预定的 $h\equiv r\bmod b$ 中还保留了 $\ell\bmod b$ 和 $v\bmod b^2$。当 $b\ge\sqrt H$ 且 $K\le\sqrt M/2$，同一类内的全步长预算可用 $M^{1/3+\epsilon}$。[F 的逐类推导](square-neighborhood-selector.md)

## 复算

整数程序用直接枚举和按 $(\ell,v)$ 重建两种算法核过 36,160 个有序三元组，还穷举了八个端点的全部 256 种选点。另在六个预定小窗检验 35 对原平方起点及相距 2 的上端，共 70 个端点。用 $\log p>(56/81)\lfloor\log_2p\rfloor$ 下估真权，用截至 31 的有限乘积上估 $C_2$。70 个端点全部超过 $5/8$，最小的有理证书比值介于 $0.790533$ 和 $0.790534$，在 $T=5002$ 取得。Lean 核验三项展开、整除恢复、范数恒等式、三元组恢复和双低名额换算。渐近界由上述文献输入和纸笔推导得到。[整数程序](../scripts/check_square_window_pairs.py) · [五条有限 Lean 引理](../examples/SquareWindowPairs.lean)

从本仓库根目录复算。

~~~sh
python3 -B scripts/check_square_window_pairs.py
lake env lean examples/SquareWindowPairs.lean
~~~
