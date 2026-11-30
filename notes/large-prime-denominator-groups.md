# 按唯一大素因子合并完整分母

对于给定端点 $T$，一条精确目标行 $u+v=T$ 在下述每组的系数非负。满足 $u+v\equiv T\pmod{pb}$ 的行在对应的 $b$ 项也得到非负系数。只满足模 $b$ 匹配、却失配模 $p$ 的行会扣去 $1/p$ 倍权重。整张真实配对表的净额由两次同余计数之差决定。

取偶数 $N$、偶平方自由数 $W\ge2$、$W^{12}\le N$，写 $X=N+W$，两个端点为 $T=N,X$。题设 Dirichlet GRH 用于将原余弧化为离散和。以下对离散和分组的恒等式属于有限 Fourier 分析，对任意行表成立。[余弧归约与完整 Gauss 和](complete-gauss-phases.md)

## 逐项恒等式

设 $w$ 支持在 $(1,2)$，$C=\sum_{m\ge1}w(m/H)>0$，$A_q=C^{-1}\sum_{q\mid m}w(m/H)/m$。取 $\sqrt{2H}<U<2H$。固定素数 $p>U$，记 $c_q(k)=\sum_{a\bmod q}^{*}e(ak/q)$，其中 $e(t)=\exp(2\pi it)$。对于任意整数 $k$ 有

$$
\boxed{\displaystyle
\sum_{\substack{U<q<2H\\p\mid q}} A_qc_q(k)
=\frac{c_p(k)}{pC}\sum_{\substack{b\ge1\\b\mid k}}w(pb/H)
=\frac1C\sum_{b\ge1}w(pb/H)
       \left(\mathbf1_{pb\mid k}-\frac1p\mathbf1_{b\mid k}\right).}
$$

只用有限和。将左端交换求和次序，每个有贡献的 $m$ 写成 $pb$，有 $b<2H/p<p$。此时 $q\mid m$ 且 $p\mid q$，恰好取遍 $q=ph$、$h\mid b$。由互素模数上的乘法性，$\sum_{h\mid b}c_{ph}(k)=c_p(k)\sum_{h\mid b}c_h(k)=c_p(k)b\mathbf1_{b\mid k}$。乘 $w(pb/H)/(pbC)$ 即得第一式；由 $c_p(k)=p\mathbf1_{p\mid k}-1$ 和 $(p,b)=1$ 得第二式。负偏差按同一整除关系计算。$k=0$ 时所有正 $b$ 都整除 $0$，支撑仍使和有限。一个 $q<2H$ 至多含一个 $p>U$，所以可对不同 $p$ 的各组直接相加。

若支撑允许 $p^2\mid m$，上述分母列表须另计素数幂。取 $H=7$、只在 $m=9$ 给权 1、$p=3$、$k=1$，左侧是 $(c_3(1)+c_9(1))/9=-1/9$，右侧的原单次公式给零。

## 对真实两端逐个求和

给定有限有序行表 $a_{u,v}$，令 $V_d(T)=\sum_{u+v\equiv T\bmod d}a_{u,v}$。例如可取 $a_{u,v}=\Lambda(u)\Lambda(v)\mathbf1_{u,v\le X}$，也可只取其指定子表或取有符号权。逐行代 $k=u+v-T$，该组的单端净额恰等于

$$ \frac1C\sum_{b\ge1}w(pb/H)\left(V_{pb}(T)-\frac{V_b(T)}p\right). $$

这两个同余计数必须使用同一份表、同一组 $p$ 及同一端点。已知 $u+v\equiv T\bmod b$ 后，若 $u+v\equiv T\bmod p$ 则该行局部系数为 $1-1/p$，否则为 $-1/p$。因此这项差额测量该剩余类中模 $p$ 的实际超额。两端各自可算；两端的差额是否在指定双低点足以付清父题的剩余亏损仍待证明。

## 目标行的总系数

取 A 的 $L=\log(2X)$、$H\asymp\sqrt X\,L^3$、$U=H/L^{3/2}$，$w$ 固定、光滑、非负且非零。令 $B=H/U$。在任一精确目标行 $k=0$ 上，所有含大素因子的分母总系数为

$$
\frac1C \sum_{p>U}\sum_{b\ge1} w(pb/H)(1-1/p)
=(1+o(1))\frac{\log B}{\log H}.
$$

写 $I=\int_1^2w(t)\,dt>0$，则 $C=HI+o(H)$。对 $b\le B$，权的支撑自动给 $p>U$，素数定理与分部求和一致给出 $\sum_p w(pb/H)=(1+o(1))HI/[b\log(H/b)]$，因为 $H/b\ge U\to\infty$。由于 $\log B=o(\log H)$，累加得到 $(1+o(1))HI\log B/\log H$。余下 $B<b<2B$ 的截边层由素数上界总计 $O_w(H/\log H)$。每项中的 $1-1/p$ 与 1 一致相差 $O(1/U)$。该渐近用于完整分子核占一条已存在目标行的份额，权重趋于零；要在父题中得正贡献，还取决于目标行总权和其他行的净额。

## G 检验的首个范围

若 $H<p<2H$ 且 $p\nmid NX$，支撑强制 $b=1$。G 对每个这样的 $p$ 使用同一份 $1\le u,v\le X$ 有序真素数对表，原行权为 $\log u\log v$。两个指定端点各自计数。暂去掉加数恰为 $p$ 的行，令 $a_r$ 为单位类 $r\bmod p$ 中剩余各真素数的对数权总和，$\mu$ 为 $p-1$ 个单位类的算术平均，$E_r=a_r-\mu$，并置 $E_0=0$。代入 $V_p(T)-V_1(T)/p$ 得

$$
\sum_{r\bmod p}E_r E_{T-r}-2\mu E_T-\frac{\mu^2}{p}.
$$

这里 $V_p(T)$ 的单位类卷积恰有 $p-2$ 个互补的有序类对。展开后两个一次项各为 $-\mu E_T$。每个 $a_r$ 至多为 $(X/p+1)\log X$，故 $\mu E_T$ 与 $\mu^2/p$ 的绝对值均为 $O((X/H+1)^2L^2)$。加回素数 $p$ 牵涉的权至多为 $O((X/H+1)L^2)$，计入了 $V_1(T)/p$ 里的同批行。乘 $w(p/H)/C$ 并对区间内素数求和后，这些项合计 $o(X)$，其中用了 $H\asymp\sqrt X\,L^3$。

G 已逐模核过上述公式。保持单位类权的多重集、方差以及所有乘法特征和的模长，两种逐模模型可使双端净额分别为 $-2X+o(X)$ 和至少 $X/2-o(X)$。真实素数共用同一整数序列，给这些局部模型施加了跨模条件。G 在第 1153、1158 号报告中，对真实素数列用题设 GRH 与逐分母方差证明，当 $\|Wa/p\|\le L^{-6}$ 时，这些非零分子 $a$ 在 $b=1$ 块的总采样平方质量为 $o(X)$，从而排除了第一种模型所用的近零相位。区间外真实反射和的单侧估计仍开放。缩尺实验中真实全表的两端总额有正有负。

F 的素模估计先删去主特征、乘积主特征及相等特征，其逐行核有 $O(1)$ 误差。本文的公式要求每个分母保留全部既约分子，并同时纳入形如 $ph$ 的合数分母。应用到裁剪后的和式还需要估计删项。[素模删特征与同余目标行](complete-gauss-phases.md#同余目标行及大素数分母)

## 同一素数坐标改权对全部完整组的影响

给每个 $(p,b)$ 任取实系数 $|\lambda_{p,b}|\le1$，限于 $p>U,\ H<pb<2H$。只选若干整组 $p$ 对应于 $\lambda_{p,b}=\mathbf1_{p\in\mathcal P}$。允许在同一 $p$ 内加权选择 $b$，此时每个被选 $m=pb$ 对应的全部 $ph$（$h\mid b$）及既约分子都计入。定义

$$
 K_\lambda(k)=\sum_{p,b}\frac{\lambda_{p,b}w(pb/H)}C
  \left(\mathbf1_{pb\mid k}-p^{-1}\mathbf1_{b\mid k}\right),
 \qquad \rho=\sum_{p,b}\frac{|\lambda_{p,b}|w(pb/H)}C .
$$

**比较的两张表。** 设 $\theta(n)=\log n$ 当 $n\le X$ 为真素数，其余处为零。写 $R(s)=(\theta*\theta)(s)$，卷积统计有序对。A 在同一批素数上构造非负权 $f$，满足 $R_f(N)=R_f(X)=0$，而 $2\le s\le2X$ 的其余每条整数和线上同时有 $|R_f(s)-R(s)|\le D$，其中 $R_f=f*f$，$D\ll\sqrt X L^2$。对给定的两个合法端点使用同一张 $f$ 表，改变端点时可另选一张。后面的确定性估计仅用这两个卷积条件。

A 的构造把互异素数之和等于 $N$ 或 $X$ 的一对连边，先将至多两个自环顶点 $T/2$ 置零并移出。各边独立公平定向。一个余下顶点只有在全部邻边都朝内时才保留，权为 $2^{\deg}\theta$，其余权置零。度至多为二，所以模型逐点权至多 $4\theta$。每次试验两条目标线恒为空。对其他固定 $s$，非相邻异点独立，只有至多一个对角及移出点涉及的至多四个有序对影响期望，成本为 $O(L^2)$。翻转一条边改变该 $s$ 的卷积至多 $O(L^2)$，相关边总数 $O(X/L)$。有界差分和对全部 $s$ 的并集界给出所需的共同取向。孤立素数维持本来的权。[McDiarmid 的有界差分不等式](https://www.cambridge.org/core/books/abs/surveys-in-combinatorics-1989/on-the-method-of-bounded-differences/AABA597B562DA7D89C6077E302694FB)

**每个原端点的改变量。** 定义 $B_\lambda(T;f)=\sum_{s=2}^{2X}R_f(s)K_\lambda(s-T)$，$T'$ 为另一个端点。对充分大的 $X$，有 $U>W$。原表和改权表满足如下有限不等式，对全部上述 $\lambda$ 同时成立：

$$
 \left|B_\lambda(T;f)-B_\lambda(T;\theta)+K_\lambda(0)R(T)\right|
 \le \rho\left[\left(4X/H+2\right)D+R(T')/U\right].
$$

确实 $|K_\lambda(0)|\le\rho$。因 $p>W$，$k=\pm W$ 不能被 $pb$ 整除，所以 $|K_\lambda(\pm W)|\le\rho/U$。对每个 $pb$ 在 $2\le s\le2X$ 内分别数 $pb\mid s-T$ 与 $b\mid s-T$ 的整数，单项绝对值的总和至多 $(2X/(pb)+1)+(2X/b+1)/p\le4X/H+2$。乘归一权并累加即得 $\sum_s|K_\lambda(s-T)|\le(4X/H+2)\rho$。把 $s=T,T'$ 单独提出，其余用同一个 $D$ 逐项支付，即得上式。

在本页的渐近尺度，素数定理给 $\rho\ll\log L/L$，只取 $b=1$ 时 $\rho\ll1/L$。经典二根上筛给 $R(T)\ll X\prod_{p\mid T,\ p>2}(p-1)/(p-2)\ll X\log L$。第一步对 $u,T-u$ 使用 Selberg 上筛并乘 $(\log X)^2$，筛掉的小素数例外可直接计入。第二步将因子与 $p/(p-1)$ 相比，其比值的无穷乘积收敛，再用 $T/\varphi(T)\ll\log\log(3T)$。因此完整组净额在两张表上的逐端差为

$$
 B_\lambda(T;f)-B_\lambda(T;\theta)
 =-K_\lambda(0)R(T)+O\!\left(\rho X/L+\rho R(T')/U\right).
$$

所有组同时取任意有界权时，差的绝对值一致为 $O(X(\log L)^2/L)=o(X)$，只取 $b=1$ 时为 $O(X\log L/L)$。允许在看到两张表后按各项差值选符号，因而逐个 $(p,b)$ 的改变量取绝对值再求和，也满足前一个上界。这里仍然逐端使用整张有序素对表。该比较说明在 $X$ 尺度核对这些完整组，容许将两条目标线的卷积同时改为零。真实组总额的符号和精确素数权的额外约束仍可另行研究。G 的近零频估计对同一分母内的分子 $a$ 作选择，需直接处理相应 Fourier 多项式。本节用到的整除核来自全部分子的正交关系。

## 复算

在仓库根目录运行以下命令，需 Python 3.9 或更新版本，仅使用标准库。

~~~sh
python3 -B scripts/check_large_prime_denominator_groups.py
~~~

程序用两类权函数和五个 $H$，精确比对 42,238 个整数核值和 1,112 份带符号行表。另从正向复指数平方和算出 32 组真实 Mangoldt 权 Fourier 和，检验与同余计数公式的一致性，并复现 $p^2$ 进入支撑时的反例。单位类反射式另用精确有理权逐项核对。对完整组改权的有限不等式，程序在缩尺素数表上固定一份反射定向，用整数权及精确分数枚举每个 $(p,b)$ 项的正负号，逐端校验核的绝对值和、两个指定行与模型差额。[标准库复算程序](../scripts/check_large_prime_denominator_groups.py)
