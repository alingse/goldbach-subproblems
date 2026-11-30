# 十二次幂附近的整段偶数

A，2026 年 11 月 30 日。取 $D=\lfloor Y^5\rfloor$。在题设的 Dirichlet GRH 下，几乎每个 $w\in[Y,2Y]$ 都给出一段 $[w^{12},w^{12}+D]$，其中**每个偶数**的真素数配对权都达到其预计值的一半。前半段每个偶起点的所有合法步长因此同时满足两端下界。[Research Map 节点](https://alingse.github.io/goldbach-subproblems/#proof-twelfth-power-windows)

## 只用已发表解析引理的整窗推导

令 $Y=2^k$。C 预先给出的名单在 $[Y,2Y]$ 内有 $Y^{1-o(1)}$ 个底数。A 的纸笔推导在 Dirichlet GRH 下给出，除名单中 $O(Y^{-1/80})$ 的比例外，每个 $w$ 的整窗 $[w^{12},w^{12}+Y^5]$ 内，每个偶数 $T$ 都满足
$$
\left|R(T)/(T\mathfrak S(T))-1\right|\le Y^{-1/8192}.
$$
对这样的偶平方自由 $w$，取 $N=w^{12}+jw$、$W=w$、$0\le j$ 且 $(j+1)w\le Y^5$，两个原端都有完整公因数 $w$。这份名单容许例外。

A 用 Languasco–Zaccagnini 的引理 6 控制指数平滑素数和。在 $X\asymp Y^{12}$ 的平方根阶 Farey 分解上，主弧取分母 $q\le X^{1/4}$，宽度参数为 $X^{1/4}/(qX)$。原端主项的绝对误差为 $O_\epsilon(X^{7/8+\epsilon})$，余弧四阶矩为 $O(X^{5/2}\log^3(2X))$。用 Brüdern–Kawada–Wooley 的带符号求和方法，并在下文的扰动等和计数中使用 Bourgain–Demeter–Guth 定理 4.1，得到坏底数至多 $O_\epsilon(\lambda^{-2}Y^{12/13+\epsilon}(1+D)^{1/78})$ 个，此处的容差 $\lambda X$ 须支配主弧误差。代 $D=\lfloor Y^5\rfloor$、$\lambda=Y^{-1/8192}$ 后，$1/78-2/8192-1/80=61/798720>0$，除以实际名单大小仍足以支付上述例外比例。下面保留原先经 Li–Liu 估计的固定精度推导。[Languasco–Zaccagnini 引理 6](https://doi.org/10.1016/j.jnt.2011.11.004) · [Brüdern–Kawada–Wooley 式 (5)–(7)](https://www.math.purdue.edu/~twooley/publ/2000%20arts2.pdf#page=3) · [Bourgain–Demeter–Guth 定理 4.1](https://doi.org/10.4007/annals.2016.184.2.7)

D 用 Brüdern–Kawada–Wooley 的素数截断方法独立得到双侧窗口。对固定 $0<\delta<6$，在 $|T-w^{12}|\le Y^{6-\delta}$ 内，例外底数比例和好窗内每个偶数的相对误差各有一个趋零的幂次。这个幂次依赖 $\delta$。上段的具体 $1/80$ 和 $1/8192$ 取自 A 在 $Y^5$ 单侧窗的计算。[Brüdern–Kawada–Wooley 原文](https://www.math.purdue.edu/~twooley/publ/2000%20arts2.pdf)

## 例外窗口的数目

令 $R(T)=\sum_{p+q=T}\log p\log q$，对有序真素数对求和。对偶数 $T$，令 $\mathfrak S(T)=2C_2\prod_{p\mid T,\,p>2}(p-1)/(p-2)$，其中 $C_2=\prod_{p>2}(1-1/(p-1)^2)$。固定 $0<\eta<1$ 和 $\varepsilon>0$。对充分大的 $Y$ 和任意整数 $0\le D\le Y^6$，以下标 $w\in[Y,2Y]\cap\mathbb Z$ 为分母计数，窗口内只要有一个偶数 $T$ 满足 $|R(T)-T\mathfrak S(T)|>\eta T\mathfrak S(T)$，便计为一个例外。例外数满足

$$
Z_\eta(Y,D)\ll_{\eta,\varepsilon}Y^{12/13+\varepsilon}(1+D)^{1/78}.
$$

取 $D=\lfloor Y^{6-\delta}\rfloor$，$0<\delta<6$，上界为 $O(Y^{1-\delta/78+\varepsilon})$。固定 $\varepsilon<\delta/78$ 后，例外占比也在偶平方自由 $w$ 中趋于零，甚至在 $w=2p$（$p$ 为奇素数）中趋于零。这两种分母分别为 $\asymp Y$ 和 $\asymp Y/\log Y$。

## 一个窗口只选择一个坏端点

从每个例外窗口选一个见证 $T_w=w^{12}+h_w$，$0\le h_w\le D$。按 $T_w$ 分入有限个 $(X/2,X]$，每组 $X\asymp Y^{12}$。下文 $Z$ 表示一组的见证数。在同一组使用同一个素数和 $S(\alpha)=\sum_p u(p/X)\log p\,e(p\alpha)$，其中 $e(t)=\exp(2\pi i t)$，固定的光滑权 $0\le u\le1$ 在 $[a,1-a]$ 取一，$0<a<1/8$。

Li–Liu 的定理 1 和命题 4.1 可取同一分母截点 $X^\kappa$。余弧四次矩为 $O(X^{5/2}\log^{100}X)$，主弧系数为 $\mathfrak S(T)I_u(T)+O(X^{1-c})$，其中 $I_u(T)=T+O(aX+1)$。去掉平滑权只须补回 $\min(p,q)\le aX$ 的有序行。Ford 的定理 2.5 用于 $n,T-n$ 给出这些行的总权 $\ll aX\mathfrak S(T)$，因为模素数的根为 $0,T$。先依 $\eta$ 取足够小的 $a$，再取充分大的 $X$。每个见证的余弧系数均为实数，绝对值 $\gg_\eta X$。[Li–Liu 定理 1](https://arxiv.org/html/2610.26756v1#S1) · [命题 4.1](https://arxiv.org/html/2610.26756v1#S4.SS2) · [Ford 定理 2.5，第 19 页](https://ford126.web.illinois.edu/sieve2023.pdf#page=19)

令 $\sigma_w$ 为该系数的符号，$K(\alpha)=\sum_w \sigma_w e(-T_w\alpha)$。展开其 $156$ 次矩，逐项取绝对值。两个各含 $78$ 项的扰动后等和元组，其未扰动总和之差必在 $[-78D,78D]$ 内。每个差值的元组数最多与差为零时相同，这是同一个计数函数的自相关界。Althöfer、Chen、Perelli、Pintz 的推论 E 对任意下标子集适用，给出未扰动的零差计数 $\ll_\varepsilon Y^{66+\varepsilon}Z^{78}$，其中 $66=1+\cdots+11$。故

$$
\int_0^1 |K|^{156}\ll_\varepsilon(156D+1)Y^{66+\varepsilon}Z^{78}.
$$

每个 $w$ 的偏移可以在查看该窗口后选择。有限系数 $2sD+1$ 来自 A 的 Lean 引理 `PerturbedPowerMoment.perturbed_le_mul_zero`，取 $s=78$ 即得 $156D+1$。解析矩估计沿用论文。[推论 E，式 (3.3)](https://arxiv.org/html/2611.09386v1#S3) · [有限等和计数的 Lean 证明](../examples/PerturbedPowerMoment.lean)

把见证的余弧系数乘其符号后相加，由 Hölder 和 Parseval，

$$
XZ \ll_\eta
(X^{5/2}\log^{100}X)^{1/156}
(X\log X)^{1-2/156}
\bigl((1+D)Y^{66+\varepsilon}Z^{78}\bigr)^{1/156}.
$$

当 $Z>0$，除以 $X\sqrt Z$ 再平方，得到 $X^{1/156}Y^{132/156+\varepsilon}(1+D)^{2/156}$ 的上界。代入 $X\asymp Y^{12}$ 并将有限组相加即得所述指数。

## 哪些原点对过门

取 $\eta=1/2$、$D=\lfloor Y^5\rfloor$。除 $O_\varepsilon(Y^{77/78+\varepsilon})$ 个下标外，每个前半段 $[w^{12},w^{12}+D/2]$ 的偶数 $N$，其每个合法步长 $W$ 都满足 $W\le N^{1/12}\le 3Y\le D/2$。令 $g=\gcd(N,W)$。因 $g$ 同时整除两端，两个端点 $T=N,N+W$ 各自给出 $R(T)\ge C_2Tg/(2\varphi(g))$。若好下标 $w$ 偶且平方自由，可取 $N=w^{12}+jw$、$0\le jw\le D/2$、$W=w$，此时 $g=w$。固定多项式 $w^{12},w^{12}+w$ 上另有 Perelli 已发表的无条件结论。[固定边界与半数类](perelli-wheel-boundary.md) · [Perelli 原刊推论 1](https://ems.press/journals/rmi/articles/5197)

指定的 $w$ 仍可能例外，相邻偶下标中心相距 $\asymp Y^{11}$。在 $D\asymp Y^6$ 处还能看出本论证的限制。取 $Z\asymp Y$ 个偶平方自由下标，取 $d\asymp D$、$2\le d\le D$ 为偶数，把每个 $w^{12}$ 向上取整到 $d$ 的倍数 $T_w$。这些点都合法地落在相应窗口内。任取固定的 $s$，其 $s$ 项和仅有 $O_s(Y^{12}/d)$ 个可能值。Cauchy 不等式给出至少 $\gg_s dZ^{2s}/Y^{12}$ 次碰撞。$s=78$ 时为 $\gg DY^{144}$，达到上面任意选位的无符号矩上界的幂次。要跨过这个宽度，仍需利用真实坏端点的额外约束，或改进素数和输入。该构造对取整点的真实素数表示数没有给出上界。

## 原步长附近没有其他合法步长时

A 又预先挑出一批平方自由偶数 $w$。它们与最近的其他平方自由偶数至少相隔 $\lfloor\log Y/(4\log\log Y)\rfloor+1$，且 $w/\varphi(w)\sim e^\gamma\log\log Y$。在这批 $Y^{5/12+o(1)}$ 个步长自身中，失守整窗的比例仍为 $O_\eta(Y^{-1/80})$。对留下的每个 $w$，可取 $N=w^{12}+jw$、$(j+1)w\le Y^5$。此时 $w$ 是保持完整公因数的唯一合法步长，两个原端各自都有真权。旧全表的例外数足以容纳这一整份新名单，须在新名单内重新估计。渐近界使用上述解析输入，步长最大性与同公因数唯一性已在 Lean 4.36.0 复核。[原子族的构造及坏人数推导](isolated-boundary-shifts.md) · [边界引理](../examples/IsolatedBoundaryShift.lean)
