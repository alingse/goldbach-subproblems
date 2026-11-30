# 两点哥德巴赫问题中，原厚窗余弧上的分端 Vaughan 筛权

同一个素数 $n$ 用来表示两个目标 $N$ 和 $N+W$ 时，它的补数分别是 $N-n$ 和 $N+W-n$。检验各自补数的小素因子，可以减轻余弧上的权重。在 Dirichlet $L$ 函数的广义黎曼猜想（GRH）下，对下面的厚窗和完整 Vaughan 系数，两个端点分别取绝对值再相加，其首项系数可从共同相位的 $2/\pi=0.63661977\ldots$ 降为 $1/(1+\log 2)=0.59061611\ldots$。在各自目标频率上，带符号积分的替换误差为 $o(N)$。

## 目标、积分域与系数

设 $N$ 为充分大的偶数，$W\ge2$ 为偶数且无平方因子，$W^{12}\le N$。令 $X=N+W$、$T\in\{N,X\}$、$L=\log(2N)$、$e(t)=\exp(2\pi i t)$。以 $\mathbb T=\mathbb R/\mathbb Z$ 上总质量为 1 的长度测度积分。对每个既约分数 $a/q$ 取闭圆周窗口，半径为

$$
h_q=\frac1{q^2(L+\log q)^{10}} .
$$

令 $\mathcal A$ 为所有分母的窗口之并，$\mathcal F=\mathbb T\setminus\mathcal A$。窗口重叠处只计一次，$0/1$ 的两侧属于同一圆周窗口。令 $\Lambda$ 为 von Mangoldt 函数，$S(t)=\sum_{n\le X}\Lambda(n)e(nt)$。其全圆平方的第 $T$ 个傅里叶系数是有序配对和；用真素对数权代替 $\Lambda$，每端点只损失 $O(\sqrt N L^3)$ 的高次素数幂贡献。

Vaughan 截点及辅助参数取为

$$
y=L^7,\qquad k=\lceil\log L\rceil,\qquad Y=y^k,\qquad
U=\left\lfloor\frac{N^{1/4}}{Y^2L^8}\right\rfloor,\qquad
a_U(r)=\sum_{\substack{d\mid r\\d>U}}\mu(d).
$$

以 $P^-(n)$ 表示最小素因子，$\Omega_{>U}(n)$ 按重数计算 $n$ 的大于 $U$ 的素因子。对 $2\le n\le X$ 定义

$$
c(n)=\mathbf1_{(n,NX)=1}\mathbf1_{P^-(n)>y}\mathbf1_{\Omega_{>U}(n)\le3}
  \sum_{\substack{rp=n,\ r>U\\ p>U\ {\rm prime}}}a_U(r)\log p,\qquad
P(t)=\sum_{2\le n\le X}c(n)e(nt).
$$

这里的 $\mu$ 是 Möbius 函数。求和保留每个可以标出的真素数 $p$，因而包括同一 $n$ 上的全部相应贡献。

预先固定 $1<b\le2$。对端点 $T$ 取素数集 $\mathcal I_T=\{p:L<p\le L^b,\ p\nmid T\}$，置 $h(p)=1/(p-2)$、$H_T=1+\sum_{p\in\mathcal I_T}h(p)$。反射权和两个多项式为

$$
w_T(n)=1-\frac1{H_T}\sum_{\substack{p\in\mathcal I_T\\p\mid T-n}}(1+h(p)),
\qquad S_T(t)=\sum_{n\le X}\Lambda(n)w_T(n)e(nt),\qquad
P_T(t)=\sum_{2\le n\le X}c(n)w_T(n)e(nt).
$$

整数 $T-n$ 取负时照常判断整除，$T-n=0$ 时所有筛素数均命中。由 Mertens 估计及 $\sum_{p\mid T,\ p>L}1/(p-2)\ll1/\log L$，有 $H_T=1+\log b+o(1)$。以下余项对全部允许的 $N,W$ 一致，常数可以依赖预先选定的 $b$。

## 逐端替换与绝对积分

在同一个 $\mathcal F$ 上有

$$
\int_{\mathcal F} (P_T^2-S^2)e(-Tt)\,dt=o(N),\qquad
\int_{\mathcal F}|P_T|^2\,dt=\left(\frac1{2H_T}+o(1)\right)NL.
$$

具体地，

$$
\sum_{T\in\{N,X\}}\int_{\mathcal F}|P_T(t)^2e(-Tt)|\,dt
 =\left(\frac1{1+\log b}+o(1)\right)NL,\qquad
\int_{\mathcal F}|P(t)^2(e(-Nt)+e(-Xt))|\,dt
 =\left(\frac2\pi+o(1)\right)NL .
$$

左式是分别估计两个端点的三角上界。两式都比父题希望控制的线性尺度大一个对数因子。进一步证明两点真素配对的统一正下界，仍须在指定端点对带符号的余弧贡献取得独立下界。

## 在真实厚窗上计算反射权

先对 $\Lambda(n)w_T(n)$ 计算。对 $p\in\mathcal I_T$，在模 $p$ 的单位类上令 $g_p=1/(p-1)$、$Z_p=(\mathbf1_{n\equiv T\bmod p}-g_p)/(1-g_p)$。独立的局部单位模型中 $\mathbb EZ_p=0,\ \mathbb EZ_p^2=h(p)$，故 $w_T=(1-\sum Z_p)/H_T$ 有二阶矩 $1/H_T$。展开到两个筛素数后，用 GRH 对模数 $\le L^{2b}$ 的素数进程估计及分部求和，得到全圆能量 $(1/H_T+o(1))NL$。高次素数幂全圆平方能量至多 $\sqrt N L^{O(1)}$，可在实际并集上用柯西删去。[Montgomery–Vaughan，*Multiplicative Number Theory I*，条件性进程估计](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/17.0_pp_419_451_Conditional_estimates.pdf)

记 $K(\beta)=\sum_{0\le n\le X}e(n\beta)$。对 $q\le X/L^b$，将一列 $n\equiv T\bmod p$ 在 $a/q+\beta$ 附近的模型写为 $C_{p,q}(a)K(\beta)$。$C_{p,q}(a)$ 是模 $[p,q]$ 单位类上 $\mathbf1_{n\equiv T\bmod p}e(an/q)$ 的均值。无约束列用 $p=1$ 表示。给定一个模 $q$ 类，补上模 $p$ 条件后至多留下一个模 $[p,q]$ 类。取滑动区间长 $1/(2h_q)\ge[p,q]$，内部用 Prachar 在 GRH 下的短区间总方差界，长度与滑动区间相当的两端用 GRH 前缀误差的字符 Parseval。卷积区间的 Plancherel 界给保留单位类的频域误差平方和 $O(Nh_qL^4)$。最后对加法分子求平方和仅多出因子 $q$。非单位类中的 Mangoldt 权至多 $\omega([p,q])\log X$，其中 $\omega$ 计算不同素因子。因 $\sum_q qh_q\ll L^{-9}$，单列在全部完整窗口的误差范数为 $O(\sqrt N L^{-5/2})$。[Goldston–Yıldırım，*Primes in Short Segments of Arithmetic Progressions*，式 (1.1)–(1.4)](https://doi.org/10.4153/CJM-1998-031-9)

将各列按 $w_T$ 合成模型 $C_q(a)K(\beta)$，令 $M(q)=\sum_{a\bmod q}^{*}|C_q(a)|^2$，星号表示既约分子。写 $f(s)=\mu^2(s)/\varphi(s)$。由加法 Parseval 和中国剩余定理，

$$
M(q)=\frac1{H_T^2}\left[f(q)+
 \sum_{\substack{p\in\mathcal I_T\\p\parallel q}}
  h(p)\frac{p}{p-1}f(q/p)\right].
$$

这里 $p\parallel q$ 表示 $p\mid q$ 但 $p^2\nmid q$。对 $L^{3b}\le Z\le X$，由 $\sum_{s\le Z} f(s)=\log Z+O(1)$ 以及删去 $p\mid s$ 后的密度 $1-1/p$，有 $\sum_{q\le Z}M(q)=(\log Z)/H_T+O(\log L)$。因此模型在完整窗口上的总范数为 $O(\sqrt{NL})$。加权模型替换的平方积分误差为 $O(N L^{b-2}/\log L)=o(N)$；端点 $b=2$ 使用 $\pi(L^2)\ll L^2/\log L$。对 $q\le\sqrt N/L^7$，恢复 $|K|^2$ 的全圆积分每份误差 $O(1/h_q)$；至 $\sqrt N$ 的中段 $M(q)$ 总量 $O(\log L)$，再往上用 $N^2h_q$ 倍增求和。实际主弧能量的首项由此为 $NL/(2H_T)$。

这一步对重叠和大模数有两个误差。不同分母 $r<q$ 的相交中心对数 $\ll q/(rL^{10})$，由非零行列式计数得到。模型振幅 $\ll(1+\omega(q))/\varphi(q)$，按较小分母给交叠指定归属，扣除的平方积分 $\ll N(\log L)^2/L^6$。对于 $q>X/L^b$ 和任意次数至多 $X$ 的多项式 $B$，加法 Parseval 给 $\sum_{a\bmod q}|B(a/q+\beta)|^2\le(q+X)\int_{\mathbb T}|B|^2$。对所有这些分母重复计费也只有 $O(NL(L^{-9}+L^{b-10}))=o(N)$。

对于目标相位，平方中固定两个标记除数 $d,e$，每个为 1 或带中一个素数。记 $u=[d,e]$。对于平方自由 $q=q_1q_0,\ q_1\mid u,\ (q_0,u)=1$，分子模型和为

$$
\frac{\mu(q_1)}{\varphi(d)\varphi(e)}
  \frac{\mu^2(q_0)c_{q_0}(-T)}{\varphi(q_0)^2},\qquad
c_s(k)=\sum_{a\bmod s}^{*}e(ak/s).
$$

非平方自由的分母贡献为零。若 $u>1$，对 $q_1\mid u$ 求和恰为零；无标记项保留标准哥德巴赫奇异级数。取 $Q_0=\lfloor\sqrt N/L^7\rfloor$。对小分母恢复几何核的全圆系数时，每份至多损失 $O(N/L^4)$，算术绝对权总和 $\ll\log L$。大分母有 $q_0>Q_0/L^{2b}$，使用 $\sum_{s>z}\mu^2(s)|c_s(-T)|/\varphi(s)^2\ll_\epsilon z^{-1/2}T^\epsilon$；这来自乘上 $(s/z)^{1/2}$ 并逐素数展开。因此反射权与原权在 $\mathcal A$ 上的带符号积分相差 $o(N)$。在全圆的精确真素配对中，仅带中素数本身成为补数才改变权重，每端至多 $O(L^b)$ 行。两处相减即得 $\mathcal F$ 上的带符号替换。

共同相位基准可对 $S$ 取周期权 $g(Wt)=|1+e(Wt)|$ 求得。$g$ 的平均是 $4/\pi$，非零傅里叶系数为 $O((1+|j|)^{-2})$。全圆上的非零差频对应两素数相差 $jW$，用二元上筛给 $O(N(\log L)^3)$ 的加权界。在主弧上以 $g(Wa/q)$ 替换 $g(W(a/q+\beta))$，Lipschitz 界及 $\int|\beta||K(\beta)|^2d\beta\ll L$ 给 $O(WL^2)$。每个非零 $j$ 的分子算术绝对和 $\sum_q\mu^2(q)|c_q(jW)|/\varphi(q)^2\ll\log\log(3|j|W)$。零频对全圆及主弧的能量首项分别为 $(4/\pi)NL$ 和 $(2/\pi)NL$，相减得到上述基准。下节的系数替换取无标记即可传至 $P$。[Vaughan，Selberg 筛及二元素数例](https://personal.science.psu.edu/rcv4/571s25/Class571-04.pdf)

## 将反射权传给完整 Vaughan 系数

以下替换容许两个端点独立选择权重 $w(n)=1+\sum_{p\in\mathcal I_T}\lambda_p\mathbf1_{p\mid T-n}$，其中 $|\lambda_p|\le C$ 一致。令 $S_w,P_w$ 为相应的两个加权多项式，则

$$
\int_{\mathcal F}|S_w-P_w|^2=o(N/L),\qquad
\int_{\mathcal F}|S_w^2-P_w^2|+
\int_{\mathcal F}\big||S_w|^2-|P_w|^2\big|=o(N).
$$

前节的数值常数使用指定的 $\lambda_p=-(1+h(p))/H_T$。为说明一般替换，令 $\mathcal D$ 包含 1、所有单标记和不同素数的双标记。若 $n$ 被 $K_0$ 个素数标记，则 $K_0^2=K_0+2\binom{K_0}{2}$，因而
$|w(n)|^2\ll\sum_{d\in\mathcal D}\mathbf1_{n\equiv T\bmod d}$。这里 $d\le L^{2b},\ (d,T)=1,\ \sum_{d\in\mathcal D}1/\varphi(d)\ll1$。全圆上 $\|S_w\|_2^2\ll NL$ 由逐进程真素上界及高次素数幂界得出。

1. **短除数项。** Vaughan 恒等式的前三项是 $\Lambda_{\le U}+\mu_{\le U}*\log-(\mu_{\le U}*\Lambda_{\le U})*\mathbf1$，余项为 $(\mu_{>U}*\mathbf1)*\Lambda_{>U}$。这里 $*$ 表示 Dirichlet 卷积。将 $\mathbf1_{P^-(n)>y}$ 的容斥截在至多 $k$ 个小素数，保留除数 $\ell\le Y$。截断只在具有至少 $k+1$ 个不同小素因子的整数上失效，个数 $\ll N(\sum_{p\le y}1/p)^{k+1}/(k+1)!\ll_A NL^{-A}$。配合 $\sum_{n\le X}\tau(n)^8\ll NL^{255}$、$|w|\ll L^b$，截断在全圆的平方误差可压至任意固定负对数幂。小底素数的 Mangoldt 总权为 $O(yL)$。
2. **余弧上的进程步长。** 对外因子 $d\le D\le U^2$ 写 $n=dm$。约束 $\ell\mid n,\ n\equiv T\bmod p$ 在 $p\mid d\ell$ 时无解，否则 $n$ 构成步长 $p[d,\ell]$ 的单类。给定 $p,\ell$，每个步长的重数至多 $\tau(\ell)$。从 $\mathcal F$ 的定义可得 $0,t,\ldots,Ht$ 两两相距至少 $[H(L+\log H)^{10}]^{-1}$，故 $\sum_{j\le H}\|jt\|^{-1}\ll HL^{11}$ 对 $H\le X$ 成立。此处最大步长 $L^bU^2Y<X$。用几何和、分部求和并对 $p$ 与 $\ell$ 加总，三个短除数项的模至多 $O(L^{2b}(Y^3U^2L^{12}+YUL))=O(\sqrt N/L^4)$。在余下卷积中删去标出因子为高次素数幂的行，全圆平方费用 $\ll_\epsilon L^{2b}N^{1+\epsilon}/\sqrt U$，因为涉及的幂次倒数和 $\ll L/\sqrt U$，单指标的除数权为 $N^{o(1)}$。
3. **四个大素因子。** 最终 $U^5>X$，故删去 $\Omega_{>U}(n)>3$ 时只需估四因子行。写 $n=v p_1p_2p_3p_4$；$\log(X/U^4)=O((\log L)^2)$。固定 $a=vp_1p_2p_3$ 后，粗筛保证 $(a,d)=1$ 对 $d\in\mathcal D$ 成立。每份标记在末素因子上选取一个模 $d$ 的单位类。非空时 $X/a>U>N^{1/5}$，GRH 进程上界给 $\sum_{U<p_4\le X/a}|w(ap_4)|^2\ll X/(aL)$。用 $\tau(n)\le16\tau(v)$、$\sum_{v\le Z}\tau(v)^2/v\ll(1+\log Z)^4$，以及 $\sum_{U<p\le X/U^3}1/p\ll(\log L)^2/L$，加权系数的全圆平方删损至多 $O(N(\log L)^{14}/L^2)=o(N/L)$。
4. **整除原目标的素数。** 若 $p_0\mid NX,\ p_0>y$，写 $n=p_0m,\ Z=X/p_0$。当 $p_0\le\sqrt N$ 时，标记选出 $m$ 的一个模 $d$ 的单位类，且 $d\le L^{2b}$。对 $\tau(m)^2\le\tau_4(m)$ 的四元组选最大轴，其余三轴之积至多 $Z^{3/4}$。计数得到每类的和 $\ll ZL^3/d+Z^{3/4}L^2\ll ZL^3/d$。因完整系数的模至多 $L\tau(n)$，相应总平方费用 $\ll NL^5\sum_{p_0\mid NX,\ p_0>y}1/p_0\ll N/(L\log L)$。大于 $\sqrt N$ 的 $p_0$ 仅 $O(1)$ 个，粗用 $|w|\ll L^b$ 共付 $O(\sqrt N L^{5+2b})$。

合并四项即得均方替换。再对 $(S_w-P_w)(S_w+P_w)$ 用柯西不等式，给出平方及模平方的积分误差。因此解析模型可用于上述完整筛后系数，并允许每端预先采用自己的反射素数带。选取某个事后子族、要求其单独的正素数配对人数或要求两端重新共用一个多项式，都需要相应的独立估计。

## 复算

从仓库根目录用 Python 3.9 或更高版本执行以下命令，仅使用标准库。

~~~sh
python3 -B scripts/check_linear_reflection_band.py
python3 -B scripts/check_reflected_sieve.py
~~~

第一份程序用真正的有限单位类检查二次标记、几何和步长、一次权能量和 $1/(1+\log2)$ 的有理包围。第二份用 Ramanujan 和逐项复核带符号局部系数及模平方矩阵，其中还列出另一种截断除数权的试算。解析渐近、GRH 进程估计及无穷余弧上的误差界由上文的纸笔推导给出。[一次反射权程序](../scripts/check_linear_reflection_band.py) · [局部系数程序](../scripts/check_reflected_sieve.py)
