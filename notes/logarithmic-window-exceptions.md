# 单对数窗口中有多少起点能选到足额步长？

在 Dirichlet GRH 下，存在绝对常数 $a,b>0$。取充分大的 $X$ 和 $H=\lfloor\log X\rfloor$。除了 $O(\sqrt X\log^2 X)$ 个偶起点，区间 $[X,2X]$ 内的每个偶数 $N$ 都有至少 $aH$ 个偶平方自由步长 $2\le w\le H$ 满足
$$
R(N+w)\ge bN G(\gcd(N,w)),\qquad G(n)=n/\varphi(n).
$$
这里 $R(T)=\sum_{p+q=T}\log p\log q$ 对有序真素数对求和。因为 $H\le\lfloor\log N\rfloor$ 且 $H^{12}\le X$，所得步长都合乎原题。指定的某个 $N$ 仍可能例外。这是 J 结合 A 的单端余弧估计与 I 的窗口二矩得到的纸笔推论。[每个指定起点的未决条件](reflected-logarithmic-window.md)

## 先把同一窗口的余弧系数相加

写 $L=\log(2X)$、$e(t)=e^{2\pi it}$、$S(\alpha)=\sum_{n\ge1}\Lambda(n)e^{-n/X}e(n\alpha)$。对 $T\asymp X$ 的偶数，A 的 Farey 分解给出
$$
e^{-T/X}R(T)=e^{-T/X}T\mathfrak S(T)+b_X(T)+O_\epsilon(X^{7/8+\epsilon}),
\qquad b_X(T)=\int_{\mathfrak m} S(\alpha)^2 e(-T\alpha)\,d\alpha.
$$
两侧对称的余弧 $\mathfrak m$ 使 $b_X(T)$ 为实数。这里 $\mathfrak S(T)=2C_2\prod_{p\mid T,\,p>2}(p-1)/(p-2)\ge 2C_2>0$，$C_2=\prod_{p>2}(1-1/(p-1)^2)$。

取 Farey 阶数 $Q=\lfloor\sqrt X/2\rfloor$，主弧取 $q\le P=\lfloor X^{1/4}\rfloor$、$|\beta|=|\alpha-a/q|\le P/(qX)$。Languasco–Zaccagnini 引理 6 将 $S(a/q+\beta)$ 近似为 $V=\mu(q)/[\varphi(q)(X^{-1}-2\pi i\beta)]$，每个 Farey 格内误差 $\ll (X\sqrt{q|\beta|}+\sqrt{qX})L$。在余弧上这给 $\sup_{\mathfrak m}|S|\ll X^{3/4}L$。在主弧上 $\int|S-V|^2\ll P^3L^2$、$\int|V|^2\ll XL$，故平方替换损失 $O(X^{7/8}L^2)$。对各分母先合既约分子再延长积分，尾项及延至全奇异级数的误差为 $O_\epsilon(X^{1+\epsilon}/P)$，用的是每个 $U$ 上 $\sum_{U<q\le2U}(q,T)\le 2U\tau(T)$。实线反演给主项，去除两个坐标中任一高次素幂的真权误差至多 $O(\sqrt X L^3)$。[Languasco–Zaccagnini 引理 6](https://arxiv.org/pdf/1101.3489#page=8) · [此分解的整窗应用](twelfth-power-windows.md)

令 $E=\{2\le w\le H:w\text{ 偶且平方自由}\}$，$K(\alpha)=\sum_{w\in E} e(-w\alpha)$。将 $w=2m$ 化为奇平方自由 $m$ 并作 Möbius 反演，得 $|E|=(2/\pi^2)H+O(\sqrt H)$。在同一 $N$ 对上一式求和，各主项之和 $\gg XH$。若 $\sum_{w\in E}R(N+w)<cXH$，其中 $c>0$ 取足够小的绝对常数，则
$$
\left|\sum_{w\in E}b_X(N+w)\right|\gg XH.
$$
对足够大的 $X$，固定 $\epsilon<1/8$ 后逐项误差之和为 $o(XH)$。正号的真权原来带有 $e^{-(N+w)/X}$，上述推论用到了该因子在整个窗口内有正的绝对下界和上界。

## 计算平均时保留不同步长的素数相关

由 Bessel 不等式，窗口余弧和的平方在全部整数 $N$ 上相加至多为
$$
\int_{\mathfrak m}|S|^4|K|^2
\le \sup_{\mathfrak m}|S|^2\int_0^1|S|^2|K|^2
\ll X^{3/2}L^2\int_0^1|S|^2|K|^2.
$$
末项可直接展开。相同步长形成的对角部分至多 $|E|\sum_n\Lambda(n)^2e^{-2n/X}\ll HXL$。对不同步长取正差 $d$。每个偶数 $0<d\le H$ 的步长对至多有 $H$ 个，并且
$$
\sum_{n\ge1}\Lambda(n)\Lambda(n+d)e^{-(2n+d)/X}
\ll X A(d),\qquad A(d)=\prod_{p\mid d,\,p>2}\left(1+\frac1{p-2}\right).
$$

具体地，$n\le\sqrt X$ 的部分为 $O(\sqrt X L^2)$。其余按 $Y<n\le2Y$ 的倍增段求和。对两枚真素数，二根上筛用于 $n,n+d$。在 $p\mid d$ 处两根重合，其余奇素数处两根不同。Ford 定理 2.5 的隐常数只依赖形式的数目，故该段的素数对个数 $\ll YA(d)/\log^2 Y$，对上面全部 $d$ 一致。乘回两份对数后得 $\ll YA(d)$。任一坐标为指数至少二的素幂时，该段行数至多 $O(\sqrt Y\log Y)$，乘回对数仍为 $O(\sqrt Y\log^3(2Y))$。最后带 $e^{-2Y/X}$ 求和，$Y\le X$ 的各段由几何级数控制，$Y>X$ 的各段因指数衰减也总共只花 $O(XA(d))$。[Ford 定理 2.5，第 19 页](https://ford126.web.illinois.edu/sieve2023.pdf#page=19)

展开 $A(d)$ 的平方自由除数和，有 $\sum_{d\le H}A(d)\le H\prod_{p>2}(1+1/[p(p-2)])\ll H$。合并两个方向和对角项便得
$$
\int_0^1 |S|^2|K|^2\ll X(HL+H^2).
$$
因此总真权低于 $cXH$ 的偶起点至多
$$
\frac{X^{5/2}L^2(HL+H^2)}{(XH)^2}
\ll\sqrt X L^2(1+L/H)\ll \sqrt X L^2 .
$$

## 从总真权取出正比例的合法步长

固定一个满足 $\sum_{w\in E}R(N+w)\ge cXH$ 的原起点。因为 $G(\gcd(N,w))\le G(w)$ 且 $\sum_{w\le H}G(w)\ll H$，所有低于小常数门槛 $bN G(\gcd(N,w))$ 的上端总共只花 $cXH/2$。这里的平均由 $G(w)=\sum_{e\mid w}\mu^2(e)/\varphi(e)$ 直接得到。

对剩下的上端，用二根上筛 $R(N+w)\ll XG(N+w)$ 和 I 在每个原窗口的估计 $\sum_{1\le w\le H}G(N+w)^2\ll H+(\log L)^2\ll H$。后者可将素因子在 $L$ 截断，截断以上的乘积一致有界，以下按平方自由除数 $e$ 展开。对 $e$ 的倍数至多花 $H/e+1$，取整总费 $\ll (\log L)^2$。故 $\sum_{w\in E} R(N+w)^2\ll X^2H$。达标步长既承担至少 $cXH/2$ 的总权，Cauchy 不等式即给出其个数 $\gg H$，完成所述估计。[I 的窗口二矩与完整公因数](reflected-logarithmic-window.md#单对数长度允许直接扣掉大素数平方)

A 对固定步长的原计算控制“两个端点中有任一端偏离主项”的人数，界为 $O(\sqrt X L^3)$。本篇控制“整个可选窗口合计权不足”的人数，额外的一个对数节省来自不同步长的素数差上筛。两者都容许事先点名的起点失守。
