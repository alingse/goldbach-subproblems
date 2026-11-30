# 固定一个起点，有多少个原合法步长能过门？

任取充分大的偶数 $N$，令 $H=\lfloor N^{1/12}\rfloor$。步长集合是所有 $2\le W\le H$ 的偶平方自由数。$R(T)$ 数有序真素对，每对权重为 $\log p\log q$。固定 $0<\varepsilon<1$。在原题的 Dirichlet GRH 下，除 $O_\varepsilon(\sqrt H\log^3 N)$ 个合法步长外，每个步长的**上端本身**满足

$$
R(N+W)\ge(1-\varepsilon)(N+W)\mathfrak S(N+W)
     \ge(1-\varepsilon)C_2\,N\,G(\gcd(N,W)).
$$

这里 $G(d)=d/\varphi(d)$，$C_2=\prod_{p>2}(1-(p-1)^{-2})$，乘积取遍奇素数。可以先指定一个真权很低的 $N$，再应用这个结论。它对每个这样的起点都成立。指定的某一步长（包括 $W=2$）仍可能落在例外集中。

## 已发表的均方如何给出原权重

记 $R_\Lambda(t)=\sum_{u+v=t}\Lambda(u)\Lambda(v)$，$L=\log N$，$M=\log H$。Languasco 与 Perelli 在 1996 年论文第 5 节修正了早期证明。第 360 页式 (26) 单独以 Dirichlet GRH 为条件。在 $N\le t\le N+H$ 的偶数上，量

$$
e^{-t/N}\big(R_\Lambda(t)-t\mathfrak S(t)\big)+\widetilde F(t/2,N,H)
$$

的平方和 $\ll\sqrt H\,N^2 L^3$，逐点修正项 $\widetilde F\ll NH^{-1/8}(LM)^{1/2}$。论文前文关于零点对相关的附加假设用于另一条估计。[Languasco–Perelli，§5，式 (25)–(26)](https://www.research.unipd.it/bitstream/11577/122141/1/%5B3%5D.pdf#page=12) · [Kaczorowski–Perelli–Pintz，原文符号](https://doi.org/10.1007/BF01301533)

在此幂长窗中，修正项一致为 $o(N)$，且 $e^{-t/N}\ge e^{-2}$。至少一坐标为高次素幂的行只付 $O(\sqrt N\log^3 N)$ 的权重，因为这样的坐标至多 $O(\sqrt N\log N)$ 个，每个坐标在各顺序上至多有一个伙伴。偶数的奇异级数满足

$$
\mathfrak S(t)=2C_2\prod_{p\mid t,\ p>2}\frac{p-1}{p-2}\ \ge\ C_2G(t).
$$

若某个偶数未过第一道门，平方和中该项便至少花费 $c_\varepsilon N^2$。用总预算除以这笔费用，得到例外人数。由于 $\gcd(N,W)\mid N+W$，有 $G(\gcd(N,W))\le G(N+W)$。

## 例外人数的分母

写 $W=2k$。合法等价于 $k$ 为奇平方自由数。对奇 $k\le H/2$ 使用 $\mathbf1_{\rm sf}(k)=\sum_{d^2\mid k}\mu(d)$，每个奇 $d$ 对应的奇倍数个数为 $H/(4d^2)+O(1)$。延长绝对收敛的平方倒数和后得到

$$
\#\{W\le H:2\mid W,\ W\ {\rm squarefree}\}
  =\frac H4\prod_{p>2}(1-p^{-2})+O(\sqrt H)
  =\frac{2H}{\pi^2}+O(\sqrt H).
$$

于是失败比例 $\ll_\varepsilon N^{-1/24}\log^3 N$，趋于零。这个分母容许 $\gcd(N,W)$ 随步长改变。若还指定了公因数，每层的大小、误差与适用范围都要另算。[固定公因数的进程估计](fixed-gcd-step-layers.md)

同一论文还给出靠近 $W=2$ 的一个尺度。给定 $\varepsilon$，取 $H_0=\lceil A(\log N)^6\rceil$。误差修正仍为 $o(N)$，例外比例 $\ll_\varepsilon A^{-1/2}$。取充分大的固定 $A$ 后，$[2,H_0]$ 内至少一半的合法步长已由其上端过门。这些步长沿用各自的原公因数。对指定 $W=2$ 的验收，仍须在 $N,N+2$ 上给出真权或证明这一个步长也脱离例外。[逐点余弧归约](single-octave-prime-rows.md)

## 原编号 2、3、4 的计数

沿用 $\kappa=C_2/16$，称 $R(t)<\kappa tG(t)$ 的偶数为低端。在 $[X,2X]$ 中，对 $H=X$ 应用同一式 (26)，低端至多有 $O(\sqrt X\log^3X)$ 个。分别从每个低端 $N$ 出发，长 $H=\lfloor N^{1/12}\rfloor$ 的窗又至多含 $O(X^{1/24}\log^3X)$ 个低上端。于是第 2 项的双低有序对至多有 $O(X^{13/24}\log^6X)$ 个。把各个 $W$ 的双低人数相加，第 4 项中拥有超过 $K$ 个双低起点的步长数至多为此界除以 $K$。这两个上界也包括用较小的共同因子门槛判出的双低对。

对第 3 项，在任一长 $H\asymp X^{1/12}$ 的窗内按低端位置切开偶数列，得到至多 $O(1+\sqrt H\log^3 X)$ 段。剩余偶数有 $\gg H$ 个，因此最长一段含 $\gg\sqrt H/\log^3 X$ 个连续偶起点。这些起点各自只用下端便可支付全部合法步长。
