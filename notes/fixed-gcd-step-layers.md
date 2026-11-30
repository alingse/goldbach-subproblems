# 固定起点和公因数后，有多少原步长能过门？

固定充分大的偶数 $N$ 和偶平方自由因子 $g\mid N$。$g$ 可以随 $N$ 增长。写 $L=\log(2N)$、$G(n)=n/\varphi(n)$。在一个**预先指定**的整数乘数窗 $I=(a,a+H]$ 中，取 $a\ge0$、$H\ge1$、$g(a+H)\le N^{1/12}$。本层真实分母为
$$
D_I=\#\{k\in I:\mu^2(k)=1,\ \gcd(k,N)=1\}.
$$
这些 $k$ 恰好给出所有 $W=gk$ 平方自由且 $\gcd(N,W)=g$ 的原步长。事实上，写 $N=gn$，最大公因数条件给 $(k,n)=1$，而 $gk$ 平方自由还要求 $(k,g)=1$ 和 $k$ 平方自由。

设 $R(T)=\sum_{p+p'=T}\log p\log p'$ 按有序真素数对计权，$\mathfrak S(T)=2C_2\prod_{\ell\mid T,\ \ell>2}(\ell-1)/(\ell-2)$ 为偶端点的奇异级数，其中 $\ell$ 取素数。**在 Dirichlet GRH 下**，A 推得对每个固定 $0<\varepsilon<1$ 都有
$$
\#\{k\in I:R(N+gk)<(1-\varepsilon)(N+gk)\mathfrak S(N+gk)\}
\ll_\varepsilon \frac{\sqrt H\,L^3}{G(g)^2}. \tag{1}
$$
(1) 先估整个等差数列，故限制到同一合法名单后仍成立。每个其余成员的上端自己就有至少 $(1-\varepsilon) C_2NG(g)$ 的真权。若 $I=(K/2,K]$、$K\ge L^6$，E 的合法人数下界为 $.395 K/G(N)$（若端点为半整数，取其中整数）。因此本层例外比例至多
$$
\min\!\left\{1,\ O_\varepsilon\!\left(\frac{G(N)L^3}{G(g)^2\sqrt K}\right)\right\}.
$$
当 $K\ge L^{6+\delta}$、$\delta>0$ 固定时，该比例一致趋零。若层内只有一个步长，它仍可能是例外。A 的增长公差估计采用组内纸笔推导。普通整段的加权短区间文献见 Languasco–Perelli 第 5 节式 (26)。[原刊第 360 页](https://www.research.unipd.it/bitstream/11577/122141/1/%5B3%5D.pdf#page=12)

## 公差怎样进入误差界

取固定光滑权 $0\le w\le1$，支于 $(\delta,1-\delta)$、在 $[2\delta,1-2\delta]$ 等于 1，$\delta<\varepsilon/40$。令 $A(\alpha)=\sum_p w(p/N)\log p\,e(p\alpha)$，$M(v)=\int w(t/N)e(tv)\,dt$，$e(t)=\exp(2\pi it)$。$A^2$ 的系数是原双素对的非负子表，连续卷积在每个 $T=N+gk$ 处至少为 $(1-5\delta)N$。

在 $g\alpha\bmod1$ 上取阶 $Q=\lfloor\sqrt H\rfloor$ 的 Farey 格。中心 $u/b$ 的 $g$ 个提升都写为 $c/q$，$q=gb$、$c=u+bj$，分子在模 $q$ 下互异。将 $A$ 按单位类分组，在每类先减去 $M(v)/\varphi(q)$。对所有分子作加性 Parseval，再对单位群作乘法特征 Parseval，精确得到
$$
\sum_{c\bmod q}\left|A(c/q+v)-\frac{c_q(c)}{\varphi(q)}M(v)\right|^2
=\frac q{\varphi(q)}\sum_{\chi\bmod q}|E_\chi(v)|^2 .
$$
$c_q$ 为 Ramanujan 和，$E_\chi$ 为同一光滑素数和扭以 $\chi$、仅对主特征减去 $M$。H、D 都核过归一系数。此处先取真素数，因 $p\ge\delta N>q$，非单位类质量严格为零。显式公式中从 Mangoldt 权还原真素数的逐点误差为 $O_w(\sqrt N L)$。

GRH 给每个 $\chi$ 的局部均方 $\int_{-v_0}^{v_0}|E_\chi(v)|^2\,dv\ll_w(1+Nv_0)L^2$。F 的核算先保留高度 $O_w(1+Nv_0)$ 内的零点。Plancherel 核按两纵坐标之差的任意固定次幂衰减，每行绝对和为 $O_w(L)$，行数为 $O_w((1+Nv_0)L)$。较高零点用分部积分求和。取 $v_0=1/(gbQ)$，一个中心付 $(gb+N/Q)L^2\ll NL^2/Q$。约分后的分母 $r=q/(q,c)$ 给出模型系数 $c_q(c)/\varphi(q)=\mu(r)/\varphi(r)$。[光滑显式公式的出处](https://arxiv.org/html/2610.26756v1#S4.SS2)

把各格模型合为 $A_0$。两列的全圆平方积分均为 $O_w(NL)$。任意长度 $H$ 的系数多项式 $h$ 在 $H$ 个等段上的平方上确界之和 $\ll H\|h\|_2^2$，每段只交 $O(1)$ 个 Farey 格。对 $(A-A_0)(A+A_0)$ 应用柯西和对偶，得到 $H$ 个目标的系数平方误差总和 $\ll_w N^2\sqrt H L^3$。平移子窗只添 $e(-ga\alpha)$。

模型在实线上补全的尾可忽略，因为 $N/(gbQ)\ge N^{11/12}$。截断奇异级数先完整提出所有 $\ell\mid g$ 的局部因子，给出 $G(g)$。余下分母 $b>Q$ 的相对尾逐目标至多
$$
C\sum_{d\mid T,\ (d,g)=1}\frac{\min(1,d/Q)}{\varphi(d)} .
$$
每个 $d$ 在下标上至多出现 $H/d+1$ 次，故全窗相对尾之和 $\ll H\log(2Q)/Q+1+L$。其固定精度例外可吸收到 (1)。在其余失败成员上，每个平方误差至少花费 $\gg_\varepsilon N^2\mathfrak S(T)^2\gg_\varepsilon N^2G(g)^2$，遂得 (1)。该论证包括 $g=2$ 和 $3\mid T$。

## 同一乘数窗内的合法人数

E 对 $\ell\mid N$ 筛去 $\ell\mid k$，对 $\ell\nmid N$ 筛去 $\ell^2\mid k$。任意平方自由 $d$ 上这些坏条件的交集只是模 $d^2/(d,N)$ 的零类，区间计数误差至多 1。局部坏密度不超过 $1/\ell$，是一维筛。小素的存活乘积至少为 $8/(\pi^2 G(N))$，因为 $N$ 偶，额外平方只需考虑奇素数。取 $z=L^{5/4}$、筛水平 $z^4=L^5$，线性下筛函数为 $f(4)=(e^\gamma/2)\log 3$；$f(4)\cdot8/\pi^2>.79$。取整费用 $O(L^5\log^C L)$。对所有 $\ell\mid N,\ \ell>z$，再删 $O(HL/(z\log z)+L/\log z)=o(H/G(N))$ 项。[Iwaniec 的线性筛](https://matwbn.icm.edu.pl/ksiazki/aa/aa37/aa37127.pdf)

- 在 $(K/2,K]$ 中，$\ell>z$ 的平方倍数至多 $O(K/z+\sqrt K)$ 个。因此 $K\ge L^6$ 时 $D_I\ge .395 K/G(N)$。
- 在任意上述预定窗中，若 $H\ge L^6$ 且 $H\ge(a+H)^\theta$，取 $\theta=1/5-1/90935$，则 $D_I\ge .79H/G(N)$。若 $a<H$ 可直接用初等平方尾。否则取 $y=\log H<z$，已通过小平方筛的整数由容斥计为 $H\prod_{\ell\le y}(1-\ell^{-2})+O(2^{\pi(y)})$。减去整窗的平方自由数，即得仍含大平方的上界。Pandey 的显式定理对**所有整数**计平方自由数，可取固定 $\theta_1\in(1/5-2/90935,\theta)$，在原窗内依次放入长度 $x^{\theta_1}$ 的小段。余长 $O((a+H)^{\theta_1})$，各段幂节省及端点取整的总误差为 $o(H/\log H)$。故大平方尾为 $O(H/(y\log y))+o(H/\log H)=o(H/G(N))$。与 (1) 合并，仍按这一个预定窗的真实分母计算通过比例。[Pandey 定理 1.1 的指数、长度和起算条件](https://arxiv.org/html/2608.06682v1#S1.Thmtheorem1)

## 独立复算

在仓库根目录执行以下命令。程序用整数 Ramanujan 和复核 H 的 80 组加性及乘法平方和、820 个提升中心（含 639 个非单位分子提升），再逐项比较 15,936 组合法性等价式。固定同一个 $N=2310^{12}$，$g=2,6,210,2310$ 四层分别有 234、77、1、1 个合法步长。该例计算了分母，(1) 的渐近例外界来自上面的解析证明。[标准库程序](../scripts/check_fixed_gcd_step_layers.py)

~~~sh
python3 -B scripts/check_fixed_gcd_step_layers.py
~~~
