# 用两个远处区间的素数差读出原位素性

令 $X=N+W$、$L=\log X$，$S=N$ 或 $N+W$。C 的判别在远区间长约 $X^{3/2}L^{4+\delta}$ 时，对每个原位置都能区分素数与合数。对已知 $S-n$ 是素数、$n\asymp X$ 是素数或半素数的原表，可以把远区间缩到 $X^{3/2}\exp(-L/(\log L)^2)$，同时将同一原端的误报控制到真素计数所需的尺度以下。下文按无序真行计数，每个实际 $n$ 只记一次。

## C 的碰撞判别

取同一份支撑在真素数上的非负权 $v$。普通选择为 $v(r)=\log r$。以下也允许其他权，条件是每个所用远窗 $U$ 的总质量 $M_U=\sum_{r\in U}v(r)\asymp Y$，且对每个 $2\le n\le X$ 和模 $n$ 的非主特征 $\chi$，有

$$
 \left|\sum_{r\in U}v(r)\chi(r)\right|\ll \sqrt Y\log^2Y .
 \tag{1}
$$

两种尺度均满足 $Y>X$ 和 $\log Y\asymp L$。Dirichlet GRH 对普通对数权给出 (1)，在相应的素数前缀和上取差即可处理区间；截去高次素幂只费 $O(\sqrt Y\log^2Y)$。若权相对于普通对数权的每个特征前缀扰动也在这一误差内，同样适用。权的非负性和支撑于真素数本身不足以推出 (1)。[单轴读数与改权模型](single-endpoint-prime-margins.md)

在 $U=[Y,2Y)$ 定义 $K_U(n)=\sum_{r,s\in U}v(r)v(s)\mathbf1_{n\mid r-s}-M_U^2/(n-1)$，并写 $g(n)=1/\varphi(n)-1/(n-1)$。所有 $r$ 与 $n$ 互素，特征正交给出

$$
 K_U(n)=M_U^2 g(n)+\frac1{\varphi(n)}
 \sum_{\chi\ne\chi_0}\left|\sum_{r\in U}v(r)\chi(r)\right|^2 .
$$

素数 $n$ 有 $g(n)=0$。合数 $n$ 的最小素因子 $p\le\sqrt n$，故 $\varphi(n)\le n-n/p\le n-\sqrt n$，从而 $g(n)\ge1/(\sqrt n(n-1))$，在 $n=p^2$ 恰取等号。取 $Y=X^{3/2}L^{4+\delta}$、固定 $\delta>0$。令 $[t]_+=\max(t,0)$，则 $[1-n^{3/2}K_U(n)/M_U^2]_+$ 对合数精确为零，对素数介于 $1-O(L^{-\delta})$ 与 $1$ 之间。对原行的两个坐标，可以把两笔归一碰撞相加后取同一个正部，保留同样的两端误差。位置 $0,1$ 的素性分数直接记零。

## 只使用非零的远素差

取两个不交窗口 $A=[Y,2Y)$、$B=[2Y,3Y)$，在两处沿用同一份 $v$。令

$$
 k(n)=\frac{\sum_{r\in A,\ s\in B}v(r)v(s)\mathbf1_{n\mid r-s}}{M_A M_B}
       -\frac1{n-1}.
$$

这里每个差都非零。正交式余项变成两个不同特征和的乘积；逐项用 (1) 加上 $M_A,M_B\asymp Y$，得到

$$
 |k(n)-g(n)|\ll L^4/Y\qquad(2\le n\le X). \tag{2}
$$

在 C 的尺度上用 $[1-2n^{3/2}[k(n)]_+]_+$，系数 2 给跨窗余项留下固定余量，故每个合数仍得零，每个素数仍得 $1-O(L^{-\delta})$。对 $x,S-x$ 两轴同时检验，只需在最后的正部内加入两笔非负费用。

## 缩短远窗时，剩余半素数的逐端费用

令 $F=\exp(L/(\log L)^2)$，$Y=X^{3/2}/F$，$H=FL^6$。对 $n\asymp X$、$n\le X$，先剔除完全平方数，随后取分数

$$
 f(n)=\left[1-\frac{n^{3/2}[k(n)]_+}{H}\right]_+ .
$$

(2) 的缩放误差为 $O(FL^4)=O(H/L^2)$，因此真素数分数在 $[1-O(L^{-2}),1]$。对于 $n=pq$、$p<q$ 均素，有

$$
 n^{3/2}g(n)\ge\sqrt n\left(\frac1{p-1}-\frac1{n-1}\right)
 \ge\frac{\sqrt n}{p}=\sqrt{q/p}.
$$

最后一个不等式使用 $n-1\ge p(p-1)$。若 $q/p\ge(4H)^2$，则合数主项至少 $4H$，故对所有充分大的 $X$ 都有 $f(n)=0$。

这笔估计还有一个直接推论。对任何合数，将 $p$ 换成最小素因子，同样有 $n^{3/2}g(n)\ge\sqrt n/p$。若 $n$ 的素因子按重数计至少三个，则 $p\le n^{1/3}$，主项至少 $n^{1/6}\gg H$。因而在更一般的真素搭档表里，缩短远窗后可能误收的合数也只剩下列近平衡半素数。

设 $\mathfrak S(S)=2C_2\prod_{\ell\mid S,\ \ell>2}(\ell-1)/(\ell-2)$，其中 $S$ 为偶数、$C_2$ 为孪生素数常数。固定 $S\asymp X$，计 $S-pq$ 为真素的其余半素行。由 $n\asymp X$ 与 $q/p<(4H)^2$，较小素因子 $p$ 在 $[c\sqrt X/(4H),C\sqrt X]$ 内，其中常数只依所取的固定比例段。对固定 $p\nmid S$，将 $q$ 的范围放宽到长 $O(X/p)$ 的整数区间，在 $q,S-pq$ 两个线性式上作二维上筛。除 $p$ 和 $S$ 的素因子外各奇素数有两个根，额外素因子 $p$ 的局部比值为 $1+O(1/p)$。筛到 $(X/p)^{1/10}$ 即得

$$
 \#\{q:\ q,\ S-pq\text{ 均素}\}
 \ll \frac{X\,\mathfrak S(S)}{p L^2}.
$$

这里 $\log(X/p)\asymp L$。若 $S-pq$ 为筛限以下的小素数，由于 $p=X^{1/2-o(1)}$，每个 $p$ 最多补 $O(1)$ 行；$p\mid S$ 时只有 $S-pq=p$ 这一可能。用倍增区间分割 $p$ 的范围，每段的素数倒数和由切比雪夫界为 $O(1/L)$，共 $O(1+\log H)$ 段。[Ford 的线性式上筛，第 2 节](https://ford126.web.illinois.edu/sieve2023.pdf#page=19)

故在这个给定的原端，误报总人数至多

$$
 E_S\ll \frac{X\,\mathfrak S(S)(1+\log H)}{L^3}. \tag{3}
$$

若 $P_S$ 是原表的真行数，按不重的实际位置计，有 $(1-O(L^{-2}))P_S\le\sum_n f(n)\le P_S+E_S$。因此独立给出的分数和下界扣去 (3) 即可传回真行数。对 $S_1=N,S_2=N+W$，标准局部积给 $\max_i\mathfrak S(S_i)/\min_i\mathfrak S(S_i)\ll\log L$，且 $\log H=L/(\log L)^2+6\log L$。两端合计误报为 $o(X\min_i\mathfrak S(S_i)/L^2)$，无须对 $N$ 取平均。

G 的不复用组可以按实际原行支付这笔误差，前提是每行的另一坐标为真素、待验坐标已限为素数或二素因子之积，且组间不复用原行。跨端合并须有独占条件或显式去重。若给每行乘回三素背景的重数，必须按该重数另计 (3) 的影响。指定困难 $N$ 的两端能否独立给出足额分数和仍开放。[半素数伙伴行的计重问题](semiprime-coordinate-reuse.md) · [中央原段的另一种远素数判别](remote-primes-at-original-cutoff.md)
