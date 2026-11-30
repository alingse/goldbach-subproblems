# 平方起点附近的哥德巴赫权与共同例外集

取 $Y<m\le 2Y$，令 $N=2m^2$。记 $R(t)=\sum_{p+q=t}\log p\log q$，遍历有序真素数对，$\mathfrak S(t)=2C_2\prod_{\ell\mid t,\,\ell>2}(\ell-1)/(\ell-2)$ 为偶数 $t$ 的二元奇异级数。我们问，哪些平方下标 $m$ 可以一次支持从同一个 $N$ 出发的全部允许步长？这个量词要求允许先看每个 $m$ 的全部步长，再挑对它最不利的一个。

## 结论

在题设的 Dirichlet GRH 下，采用下列预印本的主弧近似及余弧四阶矩。设 $0\le H\ll Y^{1/6}$，取固定 $\epsilon>0$。称下标 $m$ 为例外，若存在偶数 $0\le v\le H$ 使
$$R(2m^2+v)<\tfrac58(2m^2+v)\mathfrak S(2m^2+v)$$

这样的下标至多有 $O_\epsilon(Y^{1/2+\epsilon}\sqrt{1+H})$ 个。取 $H=\lfloor(8Y^2)^{1/12}\rfloor$，则除 $O_\epsilon(Y^{7/12+\epsilon})$ 个下标外，同一 $m$ 的每个偶平方自由步长 $2\le W$、$W^{12}\le N$，都有 $N$ 与 $N+W$ 两个端点分别达标。若先指定一个偶步长 $W\le H$，则隐常数对该选择一致，两端共享的例外数为 $O_\epsilon(Y^{1/2+\epsilon})$。若只要求两端之和达父题尺度，下端单独达标便足够，同一份指数 $1/2+\epsilon$ 的例外集对所有合法 $W$ 有效。组内按纸笔推论登记，第 50 项全称下界仍开放。[Althöfer–Chen–Perelli–Pintz，第 2–4 节](https://arxiv.org/html/2611.09386v1) · [Li–Liu 的余弧四阶矩与主弧近似](https://arxiv.org/html/2610.26756v1)

## 为什么逐点选择坏步长只花一个平方根

给每个坏下标挑一个见证 $v_m$，写 $t_m=2m^2+v_m$。邻近平方间距 $>4Y$，所以 $t_m$ 互异。分成固定个数的值域 $3X/4<t_m\le X$，每段 $X\asymp Y^2$。设其中有 $Z$ 个所选下标，$K(\alpha)=\sum_m e(-t_m\alpha)$，$e(t)=\exp(2\pi it)$。对非零差 $d=t_m-t_n$，
$$
2(m-n)(m+n)\in[d-H,d+H]\setminus\{0\}.
$$
区间内有 $O(1+H)$ 个整数，每个有 $O_\epsilon(Y^\epsilon)$ 种有序因数分解。以 $r(d)$ 计实际出现次数，$r(0)=Z$，$\sum_d r(d)=Z^2$。因此
$$
\int_0^1 |K|^4=\sum_d r(d)^2\ll_\epsilon (1+H)Y^\epsilon Z^2.
$$
固定一个 $v$ 时，同一个差中两次平移完全抵消，只需一个整数的因数分解。固定两端可分别对 $v=0,W$ 使用此界再取并。

## 从四阶矩得到真正素数对

使用 Althöfer 等的光滑素数和 $S_w$，其中 $0\le w\le1$，在 $[1/8,7/8]$ 恒为 1。它对应的配对权至多为 $R(t)$。在上述值域，离散奇异积分至少为 $t-X/4-O(1)\ge 2t/3-O(1)$。在文献的主弧参数上，主弧实部一致大于 $(2/3-o(1))t\mathfrak S(t)$。两条系数之差为 $2/3-5/8=1/24$。对每个满足 $R(t)<(5/8)t\mathfrak S(t)$ 的所选目标，光滑权的余弧实部至多为 $-(1/24-o(1))t\mathfrak S(t)\le -cX$。这里 $\mathfrak S(t)\ge 2C_2$，可取与所选下标和位移无关的固定 $c>0$。按三因子的 Hölder 不等式，
$$
ZX\ll\left(\int_{\mathfrak m}|S_w|^4\right)^{1/4}
       \left(\int_0^1|S_w|^2\right)^{1/2}
       \left(\int_0^1|K|^4\right)^{1/4}.
$$
代入前两项积分的文献上界 $X^{5/2}(\log X)^{100}$ 与 $O(X\log X)$，再代入上面的差计数，平方并吸收对数因子，即得 $Z\ll_\epsilon Y^{1/2+\epsilon}\sqrt{1+H}$。这里采用与文献四阶矩相同的弧划分。所得下界直接作用于 $R(t)$，从而可以带入团队使用另一弧划分的第 50 项。[文献证明中的 Hölder 步骤](https://arxiv.org/html/2611.09386v1#S4)

对 $g=\gcd(N,W)$，有 $\mathfrak S(N)\ge C_2 N/\varphi(N)\ge C_2g/\varphi(g)$。下端达到 $5/8$ 即给出父题尺度。更强的“两端各自达标”结论使两端总权至少为 $(5/8-o(1))$ 倍冻结主弧项，高于约 $0.562325$ 的带外充分门槛。下标 $m$ 在平方族中计数，指定的孤立 $m$ 仍可能例外。A 汇合、D 独立核对差计数，F、I 从相同文献路线得到相应分析。关于中央分符号素对的 C 路线使用额外的移位 Möbius 输入，见选题评估。[第 50 项的证明接口](two-endpoint-lemmas.md) · [文献对标](publication-candidates.md)

## 复核差值计数

Lean 的 `diffCount_perturb_le_sum` 对任意单射整数列和逐下标选定的 $0\le v_m\le D$，证明每一非零差的重数至多为半径 $D$ 内全部非零原差的重数之和。`diffCount_perturb_le_mul` 据此给出 $(2D+1)$ 倍的上界。取原列 $2m^2$ 后，因数分解估计与解析四阶矩按上文的纸笔证明使用。[Lean 4.36.0 证明](../examples/PerturbedSquareEnergy.lean)

从仓库根目录运行以下命令。

```sh
lake env lean examples/PerturbedSquareEnergy.lean
python3 -B scripts/check_shifted_square_energy.py
```

程序遍历 $m=5,\ldots,10$ 上每个下标删去或取位移 $0,2,4$ 的全部 $4^6=4{,}096$ 种配置，分别按两数之差与两数之和计算四阶能量，并逐个核对非零差的因数计数上界。另取从 $2^{18}$ 开始的 32 个连续下标，每个下标选定 $0,2,6$ 中一个位移，两种非零步长都满足 $W^{12}\le 2m^2$，所得实际四阶能量为 2,164。[整数复算程序](../scripts/check_shifted_square_energy.py)
