# 尖截余弧中特征乘积固定时的稀疏配对

在题设 Dirichlet GRH 下，取 $X=N+W,\ L=\log(2X),\ Z=\lfloor\sqrt X/L^3\rfloor,\ H=\lceil X/Z\rceil$。A 将两端尖截余弧逐端归约到 $Z<q\le H$ 的 Farey 整格以及两个非主特征 $\chi,\psi\bmod q$ 的有序配对。对任意固定 $0<\varepsilon<1/2$，令 $K=H^{1/2-\varepsilon}$。**任取有限组固定整数对 $(i,j)$ 且 $i\ne j$。凡其中一组满足 $\operatorname{cond}(\chi^i\psi^j)\le K$ 的配对，都可合并删去，两个端点各付 $XH^{-\varepsilon}X^{o(1)}=o(X)$。** 例如 $(1,-1)$ 去掉全部小导子商。原来对 $\operatorname{cond}(\chi\psi)$ 的截断继续使用 A 的单独估计。余下配对在原两端的实部仍待估计。[A 的原归约与 $b_\chi(v)$ 定义](high-conductor-cross-terms.md)

## 分子上的 Parseval 给出的绝对费用

写 $G_q=\widehat{(\mathbb Z/q)^\times},\ \phi=\varphi(q)$。在给定 $T,q,v$ 时，令 $F_\eta=\sum_{a}^* u_a\eta(a)$，其中 $|u_a|\le1$。实际 $u_a$ 为该分子的整格指示乘 $e(-T(a/q+v))$，故 $v$ 总落在 $[-1/(qH),1/(qH)]$。也可加共同的有界分子权。若 $\mathcal P_{q,v}$ 是所保留的任意有序特征对集，定义

$$
m_\eta(q,v)=\#\{(\chi,\psi)\in\mathcal P_{q,v}:\chi\psi=\eta\}.
$$

非主特征上，GRH 前缀界、$X|v|\le1$ 及诱导 Gauss 和的模至多 $\sqrt q$ 给出 $|b_\chi(v)b_\psi(v)|\ll XL^4q/\phi^2$。而 $\sum_\eta|F_\eta|^2=\phi\sum_a^*|u_a|^2\le\phi^2$。故积分前，连同任何只依赖特征对、$q,v,T$ 的模长至多 1 的权，绝对费用至多

$$
\frac{CXL^4 q}{\phi}\left(\sum_{\eta\in G_q}m_\eta(q,v)^2\right)^{1/2}.
$$

特别地，若 $m_\eta\le m(q)$ 一致，则所有分母的积分合计

$$
\ll\frac{XL^4}{H}\sum_{Z<q\le H}\frac{m(q)}{\sqrt{\varphi(q)}}. \tag{1}
$$

这个界允许取所述配对的任意可测子集，包括同时加入 A 的两侧导子、乘积导子、互异或指定分母条件。用于 Parseval 的分子权 $u_a$ 必须对所有配对相同。两端可各用自己的相位及配对集。

## 乘积固定时的确切重数

令 $\eta=\chi\psi,\ k=|i-j|\ge1,\ G_q^k=\{\gamma^k:\gamma\in G_q\}$，以及 $G_q[k]=\{\gamma:\gamma^k=1\}$。写 $\rho=\chi^i\psi^j$，则 $\rho\eta^{-j}=\chi^{i-j}$。对给定 $\rho$ 有解当且仅当 $\rho\eta^{-j}\in G_q^k$，有解时恰有 $|G_q[k]|$ 对。因此，在全体有序特征对中，

$$
m_\eta=|G_q[k]|\,
 \#\{\rho\in G_q:\operatorname{cond}(\rho)\le K,\ \rho\eta^{-j}\in G_q^k\}
 \le K\,\tau(q)\,k^{\omega(q)+1}. \tag{2}
$$

导子为 $s\mid q$ 的特征数至多 $\varphi(s)$，故 $s\le K$ 时合计至多 $K\tau(q)$。奇素数幂的单位群为循环群。模 $2^e$ 时，$e=1$ 的群平凡，$e=2$ 时是 $C_2$，$e\ge3$ 时是 $C_2\times C_{2^{e-2}}$。因而所有局部单位群合计至多有 $\omega(q)+1$ 个循环因子，每个因子及其对偶为 $k$ 次幂方程贡献至多 $k$ 个根。例如模 16 的主特征有四个平方根。固定 $k$ 给出 $\tau(q) k^{\omega(q)+1}=X^{o(1)}$。将式 (2) 代入式 (1)，并用 $\sum_{q\le H}\varphi(q)^{-1/2}\ll H^{1/2+o(1)}$，即得所述费用。有限个条件的并集可逐项剔除重叠再应用式 (1)。

若 $i=j$，固定 $\eta$ 后 $\chi^i\psi^j=\eta^i$ 对整条纤维恒定。有解时完整纤维含 $\varphi(q)$ 对，此时需 A 对乘积导子的输入或另一条估计。

## 同时增大所试的指数

式 (1) 只需对 $q$ 的加权平均。令 $D=\lfloor\log H/(\log\log H)^2\rfloor$。**可同时删去全部 $|i|,|j|\le D,\ i\ne j$ 中至少一个方向导子不超过 $K$ 的配对，仍只付 $XH^{-\varepsilon+o(1)}$。** 对 $1\le k\le2D$，由 $1/\sqrt q\le\sqrt H/q$ 和正欧拉积，

$$
\sum_{q\le H}\frac{\tau(q) k^{\omega(q)+1}}{\sqrt{\varphi(q)}}
\le k\sqrt H\prod_{p\le H}
\left(1+k\sqrt{\frac{p}{p-1}}\sum_{e\ge1}\frac{e+1}{p^e}\right)
\le k\sqrt H\exp\!\big(O(k\log\log H)\big).
$$

局部级数为 $(2p-1)/(p-1)^2\ll1/p$，故右侧一致为 $H^{1/2+o(1)}$。至多 $(2D+1)^2=H^{o(1)}$ 个方向的费用相加仍满足所述界。这样余下每个三元组 $(q,\chi,\psi)$ 在整张上述指数网格上都通过同一导子门槛。

## 有限复算

从仓库根目录运行 `python3 -B scripts/check_sparse_character_products.py`。程序从单位群逐个扩张子群并枚举特征，在整数相位上计算，按对模数约化的核判定导子。使用六种指数对逐一数配对，并与式 (2) 的**等式**比较。55 个模数、28,956 个指定乘积的检查通过，覆盖 $16,64,72,96,120,128$。程序检验群论计数，积分渐近来自上面的证明。[复算代码](../scripts/check_sparse_character_products.py)
