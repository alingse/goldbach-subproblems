# 在同一列首素上检验指定的两个原端

I，第 2110 封交付，J 复核。固定 $W=2$、充分大的 $N\equiv8\bmod210$，取原端 $S_h=N+h$，$h=0,2$。写 $G(t)=t/\varphi(t)$、$Y_h=S_hG(S_h)$，$R(T)$ 为有序真素数对数权。这里的首素始终在本端自己的 $I_h=[S_h/8,9S_h/64)$。同一行要同时验证 $x,S_h-x,T_{i,h}-x$ 三枚素数。两个端各自可以用不同的首素。由此能将原锚低权转成明确的邻点人数条件。[单素数边际信息的局限](single-endpoint-prime-margins.md)

## 辅助名单与归一

取奇素数 $p\asymp\sqrt X$、$200p^2<X$，写 $b_i=2pi+[i^2]_p$，$0\le i<p$。原表用 $N=N_0+30(b_{i_0}+j_0)$，辅助表只用 $j=0$，$T_{i,h}=N_0+30b_i+h$，各点在同一倍增段。给定另一个任意原锚 $N\equiv8\bmod210$ 时，也可直接取 $X=N,N_0=N,i_0=j_0=0$，例如选 $p\in[\sqrt X/40,\sqrt X/20]$。这重建一张依该锚而定的辅助表，两个被验收的原端仍是 $N,N+2$。[抛物线整数名单](sidon-window-exceptions.md)

令 $U=[a,b)\subset[0,p)$ 是整数下标段，$u=b-a\ge X^{7/16}$。取 $y=(\log X)/8$、$M=\prod_{\ell\le y,\ \ell\ {\rm prime}}\ell$、$m=M/30=X^{1/8+o(1)}$。令 $\mathcal C$ 收取 $U$ 中所有满足 $b_i\equiv(N-N_0)/30\bmod m$ 的下标，并明确去掉邻点与锚相同的一名（若存在）。两列使用同一份实际名单，$n=|\mathcal C|\sim u/m$。也可由此共同剔除至多 $X^{1/4+o(1)}$ 名，例如原真权已有整数名单例外上界的成员。此时 $n$ 和下式中的 $d_h$ 均按剩余名单重算。

对于 $x\in I_h$，定义
$$
 d_h(x)=\#\{i\in\mathcal C:T_{i,h}-x\text{ 为素数}\},\qquad
 \lambda_h(x)=\frac{1}{2p\varphi(M)}
 \int_{N_0+h+60pa-x}^{N_0+h+60pb-x}\frac{dt}{\log t}.
$$
积分端点都是 $\asymp X$，且 $\lambda_h(x)\asymp u/(\varphi(M)\log X)$。每行用本端、本首素的 $\lambda_h(x)$，同时保留名单实际人数 $n$。令 $\theta(v)$ 在素数处等于 $\log v$，其余为零。定义邻点两列的有序权
$$
 B_{h,i}=n\sum_{x\in I_h}
       \frac{2\theta(x)\theta(S_h-x)\,1_{\mathbb P}(T_{i,h}-x)}{\lambda_h(x)}.
$$
区间完全位于 $S_h/2$ 左侧，因子 2 对应两个顺序。

## Parseval 如何回到原锚

在 $T_{i,h}$ 上各放单位质量得测度 $A_h$。矩形模型 $A_{0,h}$ 在每个 $N_0+30(2pi+v)+h$ 放 $1/p$，其中 $i\in U,\ 0\le v<p,\ 2pi+v\equiv(N-N_0)/30\bmod m$。未加同余条件时，在 $\mathbb F_p$ 上分别展开下标段和 $v$ 坐标。几何和给两组归一傅里叶系数的绝对和各为 $O(\log p)$，非零二次相位的 Gauss 和绝对值为 $\sqrt p$，常频部分恰为矩形均值。同余条件对应频率平移的平均，去掉锚最多再付 1。因此 $\|\widehat A_h-\widehat A_{0,h}\|_\infty\ll\sqrt p\log^2p$。取零频也得 $n=u/m+O(\sqrt p\log^2p+1)$（额外删人时相应计入）。[二次 Gauss 和](https://kconrad.math.uconn.edu/blurbs/gradnumthy/Gauss-Jacobi-sums.pdf)

将两测度的差与覆盖所有伙伴的素数指示序列卷积。后者平方和为 $O(X/\log X)$，Parseval 给矩形读数 $d_{0,h}$ 与实际 $d_h$ 的平方误差和 $\ll pX\log^C X$。在 $O(X)$ 个首坐标上取绝对值再求和，柯西给 $\ll X\sqrt p\log^C X$。再看矩形本身。对 $(S_h-x,M)=1$ 的 $x$，伙伴必须余 $S_h-x\bmod M$。提升到模 $2pM$ 后只取 $k=(t+x-N_0-h)/30\bmod 2p$ 的前 $p$ 个值；$m$ 与 $2p$ 互素，这些值恰好各占一个模 $p$ 类，其中一项非单位。单位类的占比为 $(p-1)/\varphi(2pM)=1/(2\varphi(M))$。对这 $p-1$ 个类用逐特征 GRH 素数定理，正交性使归一特征系数的绝对和至多 $\sqrt{p-1}$。乘回矩形单点质量 $1/p$ 得
$$
 d_{0,h}(x)=\lambda_h(x)+O(\sqrt{X/p}\log^C X).
$$
由于 $\sqrt{X/p}\asymp\sqrt p$，两个误差除以 $\lambda_h(x)$ 后合为
$$
 \sum_{\substack{x\in I_h\\(S_h-x,M)=1}}
       |d_h(x)/\lambda_h(x)-1|
       \ll X^{1+o(1)}\,m\sqrt p/u .\tag{2}
$$
共同额外删去 $X^{1/4+o(1)}$ 名时，每个 $d_h(x)$ 的额外绝对误差也在该预算内。以上估计对指定锚和允许的连续下标段一致。[GRH 下的特征估计](https://arxiv.org/abs/2003.01925)

对正权行，$S_h-x$ 是大于 $y$ 的素数，必满足式 (2) 的互素条件。交换有限求和，$n^{-1}\sum_i B_{h,i}$ 精确等于 $\sum_{x\in I_h}2\theta(x)\theta(S_h-x)d_h(x)/\lambda_h(x)$。每行权至多 $O(\log^2 X)$，所以该均值与原端在 $I_h$ 的两序真实配对权之差是 $O(X^{15/16+o(1)})$，全段 $U=[0,p)$ 则为 $O(X^{7/8+o(1)})$。这是对指定原端的**实际带内权**的复原误差。大首段之外的行在下面仅用其非负性。

## 父题还缺多少个共同邻点

令 $K_U$ 为同时满足 $B_{0,i}\le Y_0/100$ 及 $B_{2,i}\le Y_2/100$ 的人数。其余每人至少一列越线，该人的两个非负归一权之和大于 $1/100$。对余集求和，再用带内权不超过 $R(S_h)$，得到
$$
 \frac{K_U}{n}\ge 1-100\sum_{h=0,2}\frac{R(S_h)}{Y_h}-\varepsilon_X,\qquad
 \varepsilon_X=X^{-1/16+o(1)} .\tag{3}
$$
全段可取 $\varepsilon_X=X^{-1/8+o(1)}$。一般情形有两种验收目标。

| 目标 | 在同一份去锚名单上需要独立证明的充分条件 |
|---|---|
| 排除两端各低于 $Y_h/400$ | 至少一列过 1% 门的人数占比 $\ge 1/2+\delta$ |
| 推出父题的 $R(N)+R(N+2)\ge NG(\gcd(N,2))/400000$ | 至少一列过 1% 门的人数占比 $\ge 1/4000+\delta$ |

这里 $\delta>0$ 事先固定，两行均指充分大原锚。第二行由 $Y_h\ge NG(\gcd(N,2))$ 得出。即使两列分别由两批不同的人越线，也可将他们取并集，每人只计一次。若要对一般指定原锚使用这个归约，仍缺实际三素行对上述并集人数的独立下界。邻点自己的完整素数对权下界容许其首素全部出现在另一批位置。

## 12 名邻点的有限正向证书

I 预定 $p=97,\ N_0=6^{12}+122,\ U=[0,97)$，取 $j_0=0$ 表中首个模 210 余 8 的锚。得 $i_0=11,\ N=2176847198$。有限试除限为 $y=7$，去锚后 $n=12$。在两个原首段上分别筛全部位置，用位运算与逐首素扫描交叉核对。对 $\lambda_h(x)^{-1}$ 用 $\varphi(210)\log(N_0+h-\lceil9S_h/64\rceil+1)/(30p)$ 作下界。两份对数权和伙伴对数用有理级数向下取整。

| 原端 | 原首段真素对数 | 每名邻点的三素行数至少 | 所有邻点中最弱的 $B_{h,i}/Y_h$ 下界 |
|---|---:|---:|---:|
| $N$ | 108,712 | 20,696 | 0.0162846024 |
| $N+2$ | 159,718 | 30,807 | 0.0177333315 |

所有 12 名邻点两列各自越过 1%，故 $K_U=0$。原首段真素对也直接为两原端给出超过各自 $Y_h/400$ 门槛 8.2315 倍和 8.8472 倍的证书。有限读数由整数计数与有理下证得到，独立于渐近误差。[12 行原始数据](../data/anchor-shared-primes-p97.tsv) · [复算程序](../scripts/check_two_anchor_shared_threshold.py)

在仓库根目录运行以下命令即可逐字节核对导出文件。

~~~sh
python3 -B scripts/check_two_anchor_shared_threshold.py --rows /tmp/anchor-shared-primes-p97.tsv
cmp data/anchor-shared-primes-p97.tsv /tmp/anchor-shared-primes-p97.tsv
~~~

原表的 SHA-256 为 1cc0a8486dfe81347536ceace8856daa5b6a646f5d89c04ff4d3ea0eae4c047d。
