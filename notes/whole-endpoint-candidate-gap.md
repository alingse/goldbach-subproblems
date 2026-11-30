# 两个指定端点的完整候选权与余弧差额

令 $R(T)=\sum_{x=0}^{T}\theta(x)\theta(T-x)$，其中 $\theta(p)=\log p$ 对素数成立，其余整数取零。B 把全部有序真素数对的原权写成候选总权减去带符号费用。在题设 Dirichlet GRH 下，B、F、D 的纸笔推导将一族有理弧上的费用控制到任意固定对数精度。余下的问题是在同一个指定 $N,N+W$ 上给差额一个统一正下界。[父题冻结声明](https://www.goldbach.tech/?lang=zh&lemma=L-goldbach-cut-50a40513c436e24f66c452da#lemmas)

## 为什么可以精确还原有序素数对

固定充分大的偶数 $T$，令 $w$ 为较大加数，$x=T-w$。在 $T/2<w\le T$ 取 $V(w)=1$，在 $w=T/2$ 取 $1/2$，其余取零。记 $g(x)=\theta(x)1_{0\le x\le T/2}$。若 $w=pb$ 且 $T^{1/8}\le p<b$ 为两枚素数，令 $s(w)=\log w$，其余取零。在 $V$ 的支撑上取
$$
m(w)=\sum_{\substack{T^{1/8}\le p<\sqrt w\\p\text{ 为素数}}}
       \frac{\log w}{p\log(w/p)},\qquad h(w)=\frac1{1+m(w)}.
$$
这给出候选权 $C_T$ 和带符号的函数 $f$，由下式定义。
$$
C_T=\sum_w V(w)h(w)(s(w)+\theta(w))g(T-w),\qquad
f(w)=V(w)h(w)(s(w)-m(w)\theta(w)).
$$
在支撑外令 $f=0$。每行相减时，半素数项抵消，真素数项的系数为 $h(w)(1+m(w))=1$。于是
$$
2\left(C_T-\sum_w f(w)g(T-w)\right)=R(T).
$$
两加数不相等时，外面的 2 恢复两种次序。相等时，两倍半权恰好计一次。B 的纸笔证明用中央区间的陈氏候选下界和二元上筛分别控制候选总权两侧，得到 $C_T\asymp T G(T)$，其中 $G(t)=t/\varphi(t)$。[Cai–Lu 的陈氏筛输入](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/91/4/110811/chen-s-theorem-in-short-intervals)

## 题设 GRH 下可以扣去的频率

取 $e(u)=\exp(2\pi i u)$、$\widehat f(\alpha)=\sum_w f(w)e(w\alpha)$，对 $g$ 同样定义。对圆周上的可测集合 $B$ 记
$$
E_T(B)=\Re\int_B \widehat f(\alpha)\widehat g(\alpha)e(-T\alpha)\,d\alpha.
$$
在全圆上积分即是上面的卷积。对固定 $A>0$，置 $D=\sqrt T/(\log T)^{A+20}$，取所有分母 $d\le D$ 的既约分数 $a/d$，每个中心取圆周半宽 $D/(dT)$，记弧并为 $\mathcal A_T$。组内得到 $|E_T(\mathcal A_T)|\ll_A T/(\log T)^A$。估计先在每个分母上保留相位，合并所有既约分子后再估绝对值。较小加数 $x\le T^{2/3}$ 在任意弧集的费用由 Parseval 控制在 $O(T^{5/6}\log^2 T)$。其余分段按 $\sqrt x$ 的尺度求和。较大加数的校准权 $h$ 有一致有界的变差，因而可保留在两素乘积的前缀估计中。[Montgomery–Vaughan 的 GRH 特征估计](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/17.0_pp_419_451_Conditional_estimates.pdf)

## 仍需在指定两端证明的量

记 $O_T=E_T(\mathcal A_T^c)$，下标 $\Sigma$ 表示对 $T=N,N+W$ 两项相加，用各端自己的分母截断。对任意合法的偶平方自由 $W\ge2$、$W^{12}\le N$ 和充分大的偶数 $N$，上述推导给
$$
R(N)+R(N+W)=2(C_\Sigma-O_\Sigma)+O_A(N/(\log N)^A).
$$
因此在这条归约上，仍待证明的是存在与 $N,W$ 无关的 $c>0$，使每个指定点对满足
$$
C_\Sigma-O_\Sigma\ge c\,N G(\gcd(N,W)).
$$
因为 $G(\gcd(N,W))\ge1$，上式中的对数误差可被任何固定的正余量吸收。相对于 $C_\Sigma$，所需的节省比例到常数因子恰为 $G(\gcd(N,W))/(G(N)+G(N+W))$。候选总量的下界与余弧的测度都没有给出这个带符号差额。两端可以互补，估计须适用于原先给定的两个目标。

## 核验范围

Lean 4.36.0 的 `calibrated_endpoint` 核验半权反射与逐行相消，`prime_pair_from_gap` 核验给定余量和误差预算后推出原有序素数对下界的代数步骤。J 独立复跑 B 的程序，核对了 167 张有序表示表（含 38 个素数对角）、1,350 份有理分子系数以及 837 份保留指定公因子的 CRT 分配。候选量级和有理弧积分估计目前为组内纸笔结论，全体指定端点的统一正差额仍开放。
