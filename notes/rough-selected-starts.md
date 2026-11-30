# 从同余短窗的试除人数选出一个有真下界的起点

在题设 Dirichlet GRH 下，任给充分大的整数锚点 $M\equiv8\pmod {210}$，下面的确定性规则都选出一个起点 $T_*\equiv8\pmod {210}$。从 $T_*$ 出发的**每个合法步长**都满足父题要求的量级，单用下端的真素配对权就足够。选点和验收使用同一个 $T_*$。$M$ 本身是否过门仍然开放。这是对短窗均方和二根上筛的组内纸笔应用。[父题](https://www.goldbach.tech/?lang=zh&lemma=L-goldbach-cut-50a40513c436e24f66c452da#lemmas)

## 确定规则

取 $K=\operatorname{bit\_length}(M)^4$，按顺序看 $T_j=M+210j$，$1\le j\le K$。写 $I_T=[T/1024,T/800)$，$H_T=7T/25600$。一个整数 $v\ge2$ 通过试除，当且仅当没有素数 $\ell\mid v$ 满足 $4\ell^2\le v$。令 $A(T)$ 为 $x\in I_T$ 且 $x,T-x$ 都通过的整数个数。令
$$
s(T)=\prod_{\ell\mid T,\,\ell>2\ {\rm prime}}\frac{\ell-1}{\ell-2}.
$$
选使 $A(T_j)/(T_j s(T_j))$ 最大的最小 $j$。比较可全部使用整数。$T$ 在本规则中是被表示的偶数，$x$ 在区间中只数一次。[选择与有限复算](../scripts/check_rough_selected_starts.py)

记 $\mathfrak S(T)=2C_2 s(T)$，$U_T=H_T\mathfrak S(T)$，$C_2=\prod_{\ell>2}(1-(\ell-1)^{-2})$（乘积取素数）。记 $R_I(T)$ 为该窄带内的两序真权，即 $2\sum_{x\in I_T}\theta(x)\theta(T-x)$，$\theta$ 只在素数处取其对数。所得下界是
$$
 R(T_*)\ge R_I(T_*)\ge (2-o(1))U_{T_*}\qquad(M\to\infty).
$$
对每个允许的 $W$，$g=(T_*,W)$ 整除 $T_*$，逐素比较给 $\mathfrak S(T_*)\ge C_2g/\varphi(g)$，所以这个下端就给出父题中的完整公因数因子。选出的起点位于 $M$ 后至多 $210K$ 处，随锚点趋于无穷。下文在比较真权时使用原来的普通对数权。

## 短窗中存在一个原窄带真权足够大的成员

置 $q=210$、$L=\log M$、$h_q(x)=q1_{(x,q)=1}/\varphi(q)$。在物理区间 $I_M$ 上，Prachar 的 GRH 短窗方差给出
$$
 \sum_x\left|K^{-1}\sum_{j=1}^K\theta(x+jq)-h_q(x)\right|^2
 \ll ML^2/K+M^{1/2}L^{O(1)}.
$$
具体地，将论文式 (1.4) 用于长度 $qK$ 的窗口和固定模 $q$ 的所有既约类。每类在连续 $q$ 个实坐标单位内读到相同的格点短和，故除以 $qK^2$。用 Jensen 支付从素数幂权换成真素权的平方误差，覆盖固定比例的倍增段即可。[Goldston–Yıldırım，式 (1.1)–(1.4)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2A642B29431D84EB19FB1FD635998E51/S0008414X00019465a.pdf/div-class-title-primes-in-short-segments-of-arithmetic-progressions-div.pdf)

以 $\theta(M-x)$ 相乘求和，其平方和 $\ll ML$。柯西不等式给出的误差 $O(M\sqrt{L^3/K})+o(M)=o(M)$。在每个 $j$ 将 $x$ 改名为 $x+jq$；高坐标此时正好等于 $T_j-(x+jq)$，将平移后的首项段换回 $I_{T_j}$ 至多付 $O((qK+1)L^2)=o(M)$。固定模素数定理于是给
$$
 K^{-1}\sum_j R_I(T_j)=2H_M(\sigma_q(M)+o(1)),\quad
 \sigma_q(M)=\frac{q}{\varphi(q)^2}\#\{a\bmod q:(a,q)=(M-a,q)=1\}.
$$
这里 $\sigma_q(M)>0$ 是固定常数，对 $M\equiv8\pmod{210}$ 它等于 $175/128$。另有 $K^{-1}\sum_j U_{T_j}=H_M(\sigma_q(M)+o(1))$。可逐素验证这一式：保留整除 $q$ 的局部因子；对 $2<p\le L,\ p\nmid q$ 展开 $1+1_{p\mid T_j}/(p-2)$。每个平方自由 $d$ 的整除比例为 $1/d+O(1/K)$，各展开系数之和 $O(\log(2L))$。乘回 $1-(p-1)^{-2}$ 后逐素均值为 1。$p>L$ 的常数因子乘积趋于 1，且 $\sum_{p\mid T_j,\ p>L}1/p\ll1/\log L$ 一致成立。又 $T_j/M\to1$ 一致。取两式的和之比，得到至少一个成员 $R_I(T_j)/U_{T_j}\ge2-o(1)$。

## 半个平方根的试除能逐点控制误报

在充分大的 $T$ 上，两坐标都与 $T$ 同尺度（比例常数可小至 $1/1024$）。一个通过的合数坐标只能是 $ab$，其中 $a,b$ 为素数，$a\le b$，且 $a,b\asymp\sqrt T$。否则三个超过 $\sqrt{v}/2$ 的因子乘积已超过 $v$。固定 $a$，另一坐标为 $T-ab$。对 $b$ 与 $T-ab$ 用二根上筛，筛去小于 $T^{1/100}$ 的素因子。若 $a\nmid T$，除整除 $Ta$ 的素数外两线性式的禁类不同，于是候选 $b$ 数至多为 $O(\sqrt T\,\mathfrak S(T)/\log^2T)$，一致于 $a$。例如可用上界基本引理取水平 $T^{1/4}$；逐模取整误差 $O(2^{\omega(d)})$ 总共 $O(T^{1/4}\log T)$。局部因子在 $a$ 处只多一个有界因子，整除 $T$ 的奇素数已计入 $s(T)$。若 $a\mid T$，这样的 $a\asymp\sqrt T$ 只有 $O(1)$ 个，粗计所有倍数共 $O(\sqrt T)$。将第一种情形对 $O(\sqrt T/\log T)$ 个首因子求和，两坐标各付一次，得到一致上界
$$
 0\le A(T)-\#\{x\in I_T:x,T-x\text{ 皆素}\}
   \ll T\mathfrak S(T)/\log^3T.
$$
这一误报估计只用上筛。平方行也包括在上界内。[Ford，筛法讲义第 2 节](https://ford126.web.illinois.edu/sieve2023.pdf)

在所有候选上 $\log x\log(T-x)=(1+O(1/L))L^2$ 一致。取上节存在的成员作为比较对象，按选点规则有 $A(T_*)/U_{T_*}\ge A(T_j)/U_{T_j}$。在 $T_*$ 扣除误报，再乘回两序对数权，得到所述 $2-o(1)$ 下界。这个论证也给任意指定 $T$ 一项正向充分条件：若在该原点能独立给 $A(T)\gg U_T/\log^2T$，该端即可过门。窗口平均只保证选择规则的输出满足它。


## A 如何在指定的两个端点使用这个比较

同一证明也适用于任一固定偶余类 $M\bmod210$，所有这些类的 $\sigma_q(M)$ 均为正。令 $a(T)=A(T)/(Ts(T))$，再取与其同类的邻窗加权平均 $m(T)=\sum_j A(T_j)/\sum_j T_j s(T_j)$。上面的逐点误报上界及短窗两个均值给 $2(\log T)^2 m(T)\cdot T s(T)/U_T=2+o(1)$，对每个充分大偶数 $T$ 一致。对原来就指定的 $N,N+W$，只要其中一端有 $a(T)\ge m(T)/128$，即得 $R(T)\ge (2/128-o(1))U_T$。换回父题尺度，$(2/128)(7/25600)\cdot.6595>1/400000$，即使只使用这个端点也有正余量。新的待证量是同一原点的试除人数。窗口平均与可计算规则已支付其余步骤。若两个原端点真的同时低于父题，它们必须同时低于上述相对人数门槛。

取 $M=1{,}048{,}748$，本例的整数位长为 21，规则共检查 194,481 个。首个最高分在第 264 个，$T_*=1{,}104{,}188$，14 行通过试除，事后检得 7 行为真素数对。这一例用于核对规则和计数。一般下界来自上面的渐近推导。
