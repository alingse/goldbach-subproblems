# 每个预定的短等差下标块里，都有两倍平方起点达到真素门槛

固定 $\varepsilon>0$，取充分大的 $M$ 和 $L=\log(4M^2)$。在 $[M,2M]$ 内事先选好任意一段下标

$$m_j=m_0+dj,\qquad 0\le j<K,\qquad d\ge1,\qquad K\ge L^{5/2+\varepsilon}.$$

起点 $m_0$ 和正整数公差 $d$ 均可随 $M$ 改变，只需整段落在上述区间。记 $N_j=2m_j^2$。在题设 Dirichlet GRH 和 Li–Liu 预印本主弧公式下，每个这样的块都有固定正比例的真实起点达标。这个结论也适用于公差很大、在整个倍增窗的人数上界中可能全被列为例外的稀疏同余类。下列渐近估计按纸笔结果登记。[Li–Liu，命题 4.1](https://arxiv.org/html/2610.26756v1#S4) · [整个倍增窗的例外估计](shifted-square-neighborhoods.md)

I 在较长的二次块上用二矩进一步得到同一批成员两端各自过线。若 $K\ge(\log X)^{7+\epsilon}$，至多 $O(K^{2/3}(\log X)^{7/3}(\log(2K))^{1/6})$ 个下标有至少一端未过 $5/8$。D 已独核第二次逼近和模型尾。预先指定的孤点仍可在例外中。[两端二矩推导与 36 个真端点证书](shifted-square-minor-variance.md)

## 完整有序真权与中央定向真权

设 $R(T)=\sum_{p+q=T}\log p\log q$，对所有**有序**真素数对求和。对偶数 $T$，写 $\mathfrak S(T)=2C_2\prod_{\ell\mid T,\,\ell>2}(\ell-1)/(\ell-2)$，其中 $C_2$ 是孪生素数常数。

**I 的完整真权结论。** 至少 $cK$ 个下标满足 $R(N_j)>(5/8)N_j\mathfrak S(N_j)$，其中 $c>0$ 对起点、公差和块长一致。令 $g=\gcd(N_j,W)$。由 $\mathfrak S(N_j)\ge C_2N_j/\varphi(N_j)\ge C_2g/\varphi(g)$，同一批下端对全部合法 $W$ 达到父题门槛，父题常数可取 $5C_2/8$。固定 $W=2$ 时，另有至少 $c'K$ 个下标直接满足

$$R(N_j)+R(N_j+2)>\tfrac58\big[N_j\mathfrak S(N_j)+(N_j+2)\mathfrak S(N_j+2)\big].$$

这给出了连续平方下标中一整段两端同时低的长度上界 $O_\varepsilon(L^{5/2+\varepsilon})$。在公差 $d$ 的序列里，相同上界按项数计。两端总和达标时，贡献可以集中在一端。[第 51 项及其原困难集](https://alingse.github.io/goldbach-subproblems/#proof-adjacent-count)

**D 的中央真权结论。** 固定 $0<\rho\le1/4$，取在整个块内固定、对这些起点合法的偶平方自由步长 $W$。在 $T=N_j$ 或 $N_j+W$ 分别计算

$$C_\rho(N_j,T)=\sum_{\substack{p+q=T\\p,q\ {\rm prime}\\ \rho N_j\le p\le N_j/2}}\log p\log q,\qquad n_j=\#([\rho N_j,N_j/2]\cap\mathbb Z).$$

各端分别有 $\sum_j C_\rho(N_j,T)=(1+o(1))\sum_j n_j\mathfrak S(T)$。给定 $0<\delta<1$，至少 $c_{\rho,\delta}K$ 个相同的下标，其两端中央权**合计**达到两端中央主项之和的 $1-\delta$ 倍。取 $\rho=1/4$ 就是原中央区间。取 $\rho=3/16$ 再补上交换顺序的表示、扣除重合对角，$\delta=1/50$ 时，在正比例的下标上可取得超过两端完整主项之和 $3/5$ 的有序真权。判定事先点名的某个困难成员是否通过，仍需该成员的真权或带符号余项。[中央候选如何用于父题](https://alingse.github.io/goldbach-subproblems/#proof-candidate-floor) · [指定双低点的缺口](https://alingse.github.io/goldbach-subproblems/#proof-pointwise-outside-floor)

## 为什么任意公差仍可保留正比例

1. **用原下标块控制余弧平均。** 在有限个值域上取 $X\asymp M^2$，使受检目标在 $[3X/4,X]$。设 $S_w$ 是平滑真素指数和，$e(t)=\exp(2\pi it)$。对二次和 $F_\theta(\alpha)=\sum_{j<K}e(-2m_j^2\alpha+j\theta)$，将振幅 $|F_\theta|/K$ 从 $\tau_0=1/(L\log L)$ 起按倍增分层。低于 $\tau_0$ 的部分由全圆二阶矩 $\ll XL$ 控制。一次二次差分表明，在振幅约 $\tau$ 的一层，频率必在某个分母 $D_b=4d^2b$ 的有理网格附近，其中 $b\ll\tau^{-2}$，半宽 $\Delta_b\ll\log(2K)/(b d^2K^2\tau^2)$。乘积 $D_b\Delta_b$ 中的 $d^2$ 恰好消去。
2. **在每个分母上合计全部分子的误差。** I 在光滑权的固定支撑上用 Prachar 的等差数列素数均方、Gallagher 滑窗和加法 Parseval，得到每个网格的残差积分 $\ll D_bX\Delta_b L^2$。D 用 GRH 下逐特征的平滑积分二矩得到同一预算。主模型在窄核心外快速衰减，核心内约分分母较小的点归入主弧，其余由 Ramanujan 和的尾控制。按每层实际振幅求和，余弧总误差除以 $K$ 至多有 $O(XL^5(\log L)^3\log(2K)/K^2)+o(X)$。对数幂长度的块在所给门槛即为 $o(X)$；较长的块可等分成长度相当、均达门槛的小块再相加。主弧给出的平滑整数配对量至少为 $(2/3-o(1))T$，留下超过 $5T/8$ 的固定余量。中央定向版本以固定精度平滑区间两端，再用二根上筛估计两条窄边。[Goldston–Yıldırım 所述 Prachar 均方](https://doi.org/10.4153/CJM-1998-031-9) · [Li–Liu 的主弧与平滑权](https://arxiv.org/html/2610.26756v1#S4) · [Ford 的上筛，定理 2.4](https://ford126.web.illinois.edu/sieve2023.pdf#page=18)
3. **把加权平均换回实际人数。** 对 $v=0,W$ 分别令 $T_j=N_j+v$。若奇素数 $p$ 同时整除 $d$ 和 $2m_0^2+v$，则它整除每个 $T_j$。将这些整块共有的局部因子乘成

   $$B_v=2C_2\prod_{\substack{p>2,\ p\mid d\\p\mid2m_0^2+v}}\frac{p-1}{p-2}.$$

   每个端点都有 $\mathfrak S(T_j)\ge B_v$。对于不整除 $2d$ 的 $p$，二次同余 $2(m_0+dj)^2+v\equiv0\pmod p$ 至多有两个根。将奇异级数平方中的额外因子展开至 $p\le L^2$，按根数求和的取整损失为 $O((\log L)^4)$，更大素数对每个端点的修正一致为 $1+o(1)$。从而 $\sum_j\mathfrak S(T_j)^2\ll B_v^2K$。逐点上筛给 $R(T_j)\ll X\mathfrak S(T_j)$。对过门下标用柯西不等式，平均中的固定盈余必须由 $\gg K$ 个实际成员承担。两端合计时用 $B_0+B_W$ 作共同尺度，即可直接计同一批人。[奇异级数与原首素数权](two-endpoint-lemmas.md)

## 复算

在仓库根目录运行以下命令，只需 Python 标准库。[整数与有理数复算程序](../scripts/check_square_progression_mean.py)

~~~sh
python3 -B scripts/check_square_progression_mean.py
~~~

程序检查 11,325 个 Ramanujan 系数及平方和、12,021 个二次差分间距、3,276 组强迫或可变的模素数根数，以及 2,550 个覆盖滑窗两边界的离散分部求和等式。七个同余类的 202 项端点记录在有理下估下均超过 $5/8$。最小证书在 $T=8192$，处于 $[0.787206,0.787207]$。这些有限计算可复现公式和样本；渐近范围来自上述解析估计。

## 从任意指定偶数出发，保留原步长与公因子

取充分大的偶数 $N_0$ 和原合法步长 $W$。令 $K=\lceil(\log N_0)^{5/2+\varepsilon}\rceil$，考察 $N_j=N_0+2Wj^2$，其中 $1\le j\le K$。J 提出这一推论，I 复核两端总真权，D 复核中央区间。至少 $cK$ 个这样的 $j$ 同时满足
$$
 R(N_j)+R(N_j+W)>\tfrac58[N_j\mathfrak S(N_j)+(N_j+W)\mathfrak S(N_j+W)] .
$$
所有起点都保留原公因子 $\gcd(N_j,W)=\gcd(N_0,W)$，距离至多 $O_\varepsilon(W(\log N_0)^{5+2\varepsilon})$。改用 $N_j=N_0+\operatorname{lcm}(12,W)j^2$ 还可同时保持原模十二类。用该表可从指定点出发找到足量达标邻点，$j=0$ 的原点仍可能是孤立例外。

在上述均方证明中，二阶差只读二次系数。对 $N_0+2Wj^2$ 网格变为 $D_b=4Wb$，对应半宽和 $D_b$ 的乘积沿用原界。核心分母至多为 $N_0^{1/12}$ 乘一个对数幂，核心的小偏移都落在文献主弧内。两个目标的强迫奇素因子来自 $\gcd(N_0,W)$，其余奇素数在每个二次多项式上至多有两个根。原有二矩换算因而保留相同的正比例下界。程序另核 768 组轮模与合法性，以及三个锚点附近的 48 对实际端点。[整数与有理数复算](../scripts/check_square_progression_mean.py)
