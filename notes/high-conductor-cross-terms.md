# 50.8　保留两端的高导子交叉项

A 在题设 Dirichlet GRH 下证明，对每个允许的 $N,W$，原余弧积分在两个指定频率处都可以只保留三种导子同时较大的非对角特征对。第 50 项仍需对这些项两端实部之和给出独立下界。本文保留原尖截 Mangoldt 权、Farey 单元与两个相位。[上一层逐端删窗](residual-rational-windows.md) · [Farey 单元的可复算几何](farey-residual-cells.md)

取 $X=N+W$，$L=\log(2X)$，$Z=\lfloor\sqrt X/L^3\rfloor$，$H=\lceil X/Z\rceil$。记 $A_0$ 为冻结主弧，$M$ 为两端主弧实部之和。对 $T=N,X$ 分别置 $S(t)=\sum_{n\le X}\Lambda(n)e(nt)$，$K(v)=\sum_{n=0}^X e(nv)$，$e(u)=\exp(2\pi i u)$。令 $C_{a/q}$ 为阶 $H$ Farey 序列中以相邻两分数的中介分数为界的单元，跨过零点按圆周计。置 $R=\sqrt X/L^{5/2}$，固定 $0<\delta<1/2$，$B=H^{1/2-\delta}$。

对 $t=a/q+v$，记
$$
 b_\chi(v)=\frac{\tau_q(\bar\chi)}{\varphi(q)}
 \sum_{n\le X}\Lambda(n)\chi(n)e(nv).
$$
定义 $J_T$ 为在全部 $Z<q\le H$ 的互异单元上积分并求和，积分函数为
$$
 e(-Tt)\!
 \sum_{\substack{\chi,\psi\bmod q,\ \chi\ne\psi\\
  \operatorname{cond}(\chi),\operatorname{cond}(\psi)>R\\
  \operatorname{cond}(\chi\psi)>B}}
 b_\chi(v)b_\psi(v)(\chi\psi)(a).
$$
则对全部合法移位一致有
$$
 \int_{A_0^c} S(t)^2 e(-Tt)\,dt=J_T+o_\delta(X).
$$
导子指诱导该特征的原始特征的模数。两个端点各用自己的相位，同一排序的两特征给出有序乘积。若在原双低点上能独立证明 $\Re(J_N+J_X)\ge-M/3$，因 $M\gg X$，误差最终可用 $M/6$ 支付，遂达到冻结线 $-M/2$。[第 50.6 项的原门槛](https://alingse.github.io/goldbach-subproblems/#task-50.6)

## 从冻结余弧到平方根分母整格

置 $h_q=1/(qH)$，$V_q(v)=\mu(q)K(v)/\varphi(q)$。对 $q\le Z$，完整窗互不交，且包含原主弧。低窗归约所用的逐分母均方给
$$
 \sum_a^*\int_{-h_q}^{h_q}|S(a/q+v)-V_q(v)|^2\,dv
 \ll qXh_q L^4\ll ZL^4.
$$
此处 $1/(2h_q)\ge q$。由 $\int_{\mathbb T}|K|^2=X+1$，逐分母 Cauchy 及 $\sum_{q\le Z}1/\sqrt{\varphi(q)}\ll\sqrt Z$，以模型平方代替真实平方的总误差为 $O(Z^2L^4+Z\sqrt X L^2)=O(X/L)$。对 $q\le N^{1/10}$，旧窗外利用 $|K(v)|\ll1/|v|$ 积分，模型的总绝对费用为 $O(X/L^3)$。对新分母先求和全部分子，出现 $c_q(T)$。由 $|c_q(T)|\le(q,T)$、除数分解及 $T\asymp X$，有 $\sum_{q>Q}|c_q(T)|/\varphi(q)^2\ll_\varepsilon X^\varepsilon/Q$（此处可截于 $H$）。两步给出新增低窗的带符号界。[低窗推导](residual-rational-windows.md) · [短段方差输入，式 (1.4)](https://www.cambridge.org/core/product/2A642B29431D84EB19FB1FD635998E51)

从中心到左右单元界的距离各为 $1/[q(q+d)]$，邻分母 $H-q<d\le H$，且 $d\equiv\pm a^{-1}\bmod q$。相应半径包含于完整窗，两者相差至多 $1/H^2$。低分母整格仍包含 $A_0$。将低窗缩为整格时，边缘模型平方总费用至多 $O(X^2 L/H^2)$，真实误差的平方由上述完整窗均方付 $O(Z^2L^4)$。因此可直接在其余高分母整格上计算。[D、J 的有理区间核验及完整单元公式](farey-residual-cells.md)

## 从高分母整格去掉主特征

只在估含 $V_q$ 的项时，把高分母单元临时补成完整窗。全部补肩按重数计的模型质量为 $O(X^2L/H^2)$，同一倍增分母带中完整窗覆盖重数有界（中心间距 $\gg q^{-2}$），全体窗重数为 $O(L)$。由 $\int |S|^2\ll XL$，肩上真实质量至多 $O(XL^2)$，故含模型的交叉误差为 $o(X)$。

在完整窗对分子求和，纯模型系数为 $O_\varepsilon(X^{1+\varepsilon}/Z)$。混合项只须看平方自由 $q$。Ramanujan 和的除数公式将 $\sum_a^* S(a/q+v)e(-Ta/q)$ 展开为 $\sum_{d\mid q}d\mu(q/d)\sum_{n\equiv T(d)}\Lambda(n)e(nv)$。高分母有 $X|v|\le1$。在单位类用 GRH 前缀估计和分部求和，以 $K(v)/\varphi(d)$ 为主项，误差 $O(\sqrt X L^2)$。非单位类中仅有底素数整除 $d$ 的幂。主项由
$$
 \sum_{d\mid q,\ (d,T)=1}\mu(q/d)d/\varphi(d)=\mu(q)c_q(T)/\varphi(q)
$$
与 $\sum_a^*V_qe(-Ta/q)$ 抵消。剩差为 $O(\sqrt X L^2\sigma(q))$。乘 $V_q$、按窗宽积分，用平方自由数上 $\sigma(q)/\varphi(q)=\prod_{p\mid q}(1+2/(p-1))$ 的有界均值，总费用 $\ll X^{3/2}L^2(1+\log(H/Z))/H=o(X)$。[GRH 前缀估计](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/17.0_pp_419_451_Conditional_estimates.pdf)

回到互不交的整格，以 $D=\sum_{\chi\ne\chi_0} b_\chi(v)\chi(a)$ 代替 $S-V_q$。非单位项为 $O(L^2)$，主特征留下的误差为 $O(\sqrt X L^2/\varphi(q))=O(L^6)$。两者进入平方后总费 $X^{1/2+o(1)}$，其中 $\int|D|^2\ll XL$ 由全圆素数二矩、模型质量和上述点态误差得到。[特征展开和诱导 Gauss 和，章 9](https://personal.science.psu.edu/rcv4/568s20/568chapter9.pdf)

## 删去小导子及两类乘积

对 $r=\operatorname{cond}(\chi)$，只有 $q=rk$、$(r,k)=1$、$k$ 平方自由时 Gauss 和才非零，此时其平方模为 $r$。模 $r$ 原始特征数至多 $\varphi(r)$。对 $1<r\le R$ 的部分估计二矩，先扩大为完整窗，再在全体单位分子上用乘法正交。由 GRH 的 $|\sum\Lambda(n)\chi(n)e(nv)|\ll\sqrt X L^2$ 得
$$
 E_{\le R}\ll\frac{XL^4}{H}\sum_{r\le R}\sum_{k>Z/r}\frac1{k\varphi(k)}
 \ll ZRL^4\ll X/L^{3/2}.
$$
最后使用 $k/\varphi(k)$ 的有界均值和 $R\ge Z$。与原块交叉的费用至多 $2\sqrt{E_{\le R}\int|D|^2}+E_{\le R}\ll X/L^{1/4}$。

固定 $q,v$，令 $F(\eta)=\sum_a^*\mathbf1_{C_{a/q}}(a/q+v)\eta(a)e(-Ta/q)$。单元条件在 $a^{-1}\bmod q$ 上是有界个区间。对 $s=\operatorname{cond}(\eta)$、$q=sk$，把原始特征 $\eta^*(a)$ 用模 $s$ 的 Gauss 和展开，得到频率 $T-hk$ 的不完全逆元和 $U_h$。区间补全及经典 Weil–Estermann 界给
$$
 |U_h|\ll_\varepsilon q^{1/2+\varepsilon}(T-hk,q)^{1/2}.
$$
这里区间在逆元变量，故补全频率落在 Kloosterman 和的另一参数上。置 $g=(T,k)$。有 $(T-hk,q)=g(T/g-hk/g,s)$。对每个 $d\mid s$，若 $d\mid T/g-hk/g$，则 $(d,k/g)=1$，此条件只占模 $d$ 一个类，因而 $\sum_{h\bmod s}(T-hk,q)\le gs\tau(s)$。对原始特征求平方和时，Gauss 分母的模为 $\sqrt s$，扩大到全体特征用乘法 Parseval，遂得
$$
 \sum_{\operatorname{cond}(\eta)=s}|F(\eta)|\ll_\varepsilon s\sqrt{qg}\,X^\varepsilon.
$$
$s=1$ 直接使用无扭逆元和。同一乘积 $\eta$ 的所有有序配对由 GRH 和 $\sum_\chi|\tau_q(\chi)|^2=\varphi(q)^2$ 给 $\sum_{\chi\psi=\eta}|b_\chi b_\psi|\ll XL^4$，这也适用于限制后的子集。按 $v$ 的长度 $2/(qH)$ 积分，对 $s\le B$ 求和。用 $\sum_{k\le H/s} k^{-1/2}(T,k)^{1/2}\ll_\varepsilon (H/s)^{1/2}X^\varepsilon$（按 $T$ 的除数重排），总费用 $\ll_\varepsilon X H^{-1/2}B X^\varepsilon=o_\delta(X)$。[Kloosterman 和的经典界，式 (1.2)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11424748/)

最后从 $\operatorname{cond}(\chi^2)>B$ 的余项去掉 $\chi=\psi$。每个平方特征的平方根数至多 $4\cdot2^{\omega(q)}$。用 $|b_\chi|^2\ll XL^4q/\varphi(q)^2$ 和 $\sum_\eta|F(\eta)|^2\le\varphi(q)^2$，按 $\chi$ 用 Cauchy 得每个 $q,v$ 的这部分 $\ll_\varepsilon XL^4 q^{1+\varepsilon}/\sqrt{\varphi(q)}$。积分求和为 $O_\varepsilon(XH^{-1/2}X^\varepsilon)$。这与乘积为主特征的互逆配对分别计入。剩余高导子交叉项的两端实部下界仍然开放。

A 复跑 D 的 96 个有理分割，覆盖 20,942 个高分母单元，另用整数枚举复核 111,650 组 $(s,k,T)$ 上述公因数公式及和界。有限复算覆盖这些离散步骤，本页解析估计尚待 Lean 形式化。

## 哪些交叉项也可略去

F 的分母段估计进一步把剩余范围缩到 $\sqrt X\log(2X)<q\le H$。在中间倍增段扩大到对称窗并用加法大筛，较小分母仍以局部均方支付。两端按原频率各付 $o(X)$。

J 在每个给定乘积 $\eta=\chi\psi$ 的配对中计数，以 A 的乘法 Parseval 估计支付稀疏部分。特别地，$\chi/\psi$ 导子至多 $H^{1/2-\delta}$ 的配对可以统一移去。同一方法适用于有限多个幂比，乃至稿中给出的一组缓慢增长的指数。剩余实部在指定点上的下界待证。[精确重数、适用范围与整数复算](sparse-character-products.md)

## A 在全部既约分子上保留两端相位

A 另用光滑分母权重新表示原积分。新公式在 $v=0$ 求和每个分母的全部既约分子，以正系数 $A_q$ 加权，使每端恢复同一冻结积分到 $o(X)$。此时乘积特征 $\eta$ 对应的核为完整 Gauss 和 $G_q(\eta,T)=\sum_a^*\eta(a)e(-Ta/q)$。令 $H$ 仍为上文参数，固定 $0<\delta<1/2$，导子至多 $H^{2/3-\delta}$ 的乘积均可略去。前述实际区间估计采用另一组权，两个导子门槛应各自放回本节和上文的原和。

若 $q$ 与两个目标均互素，且下端 Gauss 和非零，两端核之比恰为 $\overline\eta((N+W)N^{-1}\bmod q)$。分母为零时两端核一起消失。F 可用这个已知的相对相位直接估计两端合计实部。指定双低点的统一下界仍开放。
