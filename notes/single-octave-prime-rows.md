# 一段分母为 $d,3d$ 的余弧如何读出两个端点的中央双素权

F 的纸笔归约适用于 Dirichlet GRH、$W=2$、充分大的 $N\equiv2\pmod6$。设 $X=N+2$、$L=\log X$。只用一段位于原冻结余弧的分母，便能把两端中央双素权之和写成一个带符号积分。第 50.6 项若要借此排除一个预先指定的双低点，仍须在该点独立下估这个积分。[第 50 项的冻结余弧与原中央权](central-prime-row-arcs.md)

## 真素权与积分的归一

令 $I=[N/4,N/2]$、$I'=[N/4,N/2-X/L^3]$、$K=[X/2,X]$。在 $T=N,X$ 各端只按首素在 $I$ 的一种次序计

$$
R_I(T)=\sum_{\substack{p\in I,\ p\ {\rm prime}\\T-p\ {\rm prime}}}
          \log p\,\log(T-p).
$$

对固定 $\rho>0$，$P_T$ 收取 $I'$ 中满足 $P^-(T-p)>X^\rho$ 的素数 $p$，其中 $P^-(r)$ 是 $r$ 的最小素因子。写 $e(t)=\exp(2\pi i t)$，并取两份真素多项式

$$
P(\alpha)=\sum_{T=N,X}\sum_{p\in P_T}\log p\,e(p\alpha),\qquad
V(\alpha)=\sum_{v\in K,\ v\ {\rm prime}}\log v\,e(v\alpha).
$$

设 $Q=\lfloor\sqrt X/L^{24}\rfloor$、$\Delta=(\log N)^4/N$。对每个 $Q<d\le2Q$、$3\nmid d$，取分母为 $d,3d$ 的**全部既约分子**，以各自为中心作半宽 $\Delta$ 的圆周窗口，其并记为 $\mathcal V$。分母至多 $6Q$，不同既约中心距离至少 $(6Q)^{-2}$。充分大时这些窗口互不相交，同样避开分母至多 $N^{1/10}$ 的原冻结主弧，且 $|\mathcal V|\ll \Delta Q^2\ll L^{-44}$。

$$
J_\rho=\Re\int_{\mathcal V}2P(\alpha)V(\alpha)
           \big(e(-N\alpha)+e(-X\alpha)\big)\,d\alpha.
$$

**端点公式。** 在上述假设下，

$$
\frac L{\log 2}J_{1/3}=2R_I(N)+2R_I(X)+o(X).
$$

系数 $2$ 来自互不相交的 $I'$、$K$ 在原平方卷积中的两种次序。把 $I'$ 恢复成 $I$ 至多增加 $O((X/L^3+1)L^2)=o(X)$ 真权。固定 $c>0$，若指定成员上 $J_{1/3}\ge cX/L$，其两端中央有序真权合计就至少为 $(c/\log2-o(1))X$。同一积分在该成员能否取得这个正号与量级仍待证明。

## 模三投影和 GRH 误差

从 $a/d$ 起平移 $0,1/3,2/3$，三个既约中心的分母恰为 $d,3d,3d$，并遍历 $\mathcal V$ 的中心。对 $p\in P_T$，$p$ 和 $T-p$ 模三均为单位，另一端 $T'$ 满足 $3\mid T'-p$。由于 $v\in K$ 都是大于 3 的素数，三次平移平均对每个 $e((v+p-T')\alpha)$ 给零。因此在单端积分中，另一端首素表的贡献精确消失。

令 $K_0(\beta)=\sum_{n\in K\cap\mathbb Z}e(n\beta)$。在 $a/q+\beta$，以 $\mu(q)K_0(\beta)/\varphi(q)$ 近似 $V$。GRH 对每个模 $q$ 特征的真素 $\theta$ 和给出 $O(\sqrt X L^2)$ 前缀误差。分部求和后增加 $1+X|\beta|$ 因子。先在单位群用乘法 Parseval，再在全部分子上用加法 Parseval，误差平方的分子总和至多 $O(qXL^4(1+X|\beta|)^2)$。此处 $v\ge X/2>6Q$，每个真素频率与 $q$ 互素。积分 $|\beta|\le\Delta$ 并求和 $q\le6Q$，得到 $O(Q^2L^{16})$。故实际与模型的整圈 Fourier 系数误差 $\ell^2$ 范数为 $O(QL^8)$（两函数均乘窗口指示）。每端的 $T-p$ 互异，按 Cauchy，乘回 $L\log p$ 求和最多花 $O(L^2\sqrt X\, QL^8)=o(X)$。[Montgomery–Vaughan，第 13.7 定理，式 (13.20)](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/17.0_pp_419_451_Conditional_estimates.pdf#page=7)

在 $r=T-p$ 处，模型还带因子 $\int_{-\Delta}^{\Delta}K_0(\beta)e(-r\beta)\,d\beta=1+O(1/L)$。整数 $r$ 到 $K$ 边界的距离至少 $X/L^3-O(1)$，故由 Dirichlet 核尾界即可得此式。对 $p,T-p$ 两线性式作上筛到小固定幂，得 $\#P_T\ll_\rho XG(T)/L^2$，其中 $G(T)=T/\varphi(T)\ll1+\log L$。下述分母和一致有界，故该几何误差归一后为 $o(X)$。[Selberg 上筛及线性式应用](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/)

## 为什么分母和能分辨真补数

令 $c_q(r)$ 为 Ramanujan 和，$g(m)=\mu^2(m)/\varphi(m)$。在 $3\nmid r$ 的本端行，分母和可写为

$$
C(r)=\sum_{Q<d\le2Q,\ 3\nmid d}
    \sum_{q=d,3d}\frac{\mu(q)c_q(r)}{\varphi(q)}
 =\frac32\sum_{h\mid{\rm rad}(r)}
       \frac{\mu(h)h}{\varphi(h)}
       \sum_{\substack{Q/h<m\le2Q/h\\(m,3h)=1}}g(m).
$$

这是把 $g(d)\sum_{h\mid(d,r)}\mu(h)h$ 展开，再利用 $3d$ 项是 $d$ 项的一半。每个 $r$ 至多有 $1/\rho$ 个素因子，倍增段的 $g$ 质量有界，故 $C(r)=O_\rho(1)$。卷积分解给

$$
\sum_{m\le t,\ 3\nmid m}g(m)=\frac23\log t+c_3+O(t^{-1/5}).
$$

具体地，$g=(1/n)*u$，$u(p)=-u(p^2)=1/[p(p-1)]$，$u(p^k)=0$ 对 $k\ge3$。再卷积支在 $3^j$、值为 $(-1/2)^j$ 的序列去掉素数 3。两个辅助序列绝对 $n^{1/3}$ 矩均收敛，其总和分别为 $1$ 和 $2/3$。当 $h$ 的每个素因子都大于 $X^\rho$，再删去 $(m,h)>1$ 至多费 $O_\rho(LX^{-\rho})$。所以 $Q/h\ge L^{20}/2$ 时，内层质量乘 $3/2$ 为 $\log2+O_\rho(L^{-4}+LX^{-\rho})$，而 $h>2Q$ 时内层为空。

有任一因子 $u\in[\sqrt X/L^{44},2\sqrt X]$ 的 $r$ 合计仅 $O_\rho(XG(T)\log L/L^3)$ 行。固定 $u$ 后写 $r=uv$，此处 $(u,T)=1$，否则 $(u,T)$ 的某素因子必整除中央素 $p=T-uv>u$。对 $v,T-uv$ 两线性式上筛得到 $O_\rho(XG(T)G(u)/(uL^2))$ 行。退化根只在整除 $2uT$ 的素数处出现。可取筛限 $X^\epsilon$，其中 $\epsilon>0$ 足够小且小于 $\rho$，使各模的取整误差在长度 $X^{1/2+o(1)}$ 上可吸收。$u$ 为 $X^\rho$ 粗数，故 $G(u)=1+o(1)$。该范围共 $O(\log L)$ 个倍增段，逐段用一维上筛给粗 $u$ 的倒数和共 $O_\rho(\log L/L)$。另有平方素因子的 $r$ 至多 $O(X^{1-\rho}+\sqrt X)$ 行。乘以每行 $O_\rho(L^2)$ 后，两笔费用合计 $o(X)$。

其余行的平方根以下因子均落在 $h<\sqrt X/L^{44}$，平方根以上因子则 $h>2Q$。每个保留因子满足 $h/\varphi(h)=1+O_\rho(X^{-\rho})$。由此，若

$$
U(r)=\sum_{h\mid r,\ h^2<r}\mu(h),\qquad
Z(r)=\frac1{\log2}\Re\int_{\mathcal V}V(\alpha)e(-r\alpha)\,d\alpha ,
$$

则 $L\sum_{T=N,X}\sum_{p\in P_T}\log p\,|Z(T-p)-U(T-p)|=o_\rho(X)$。在 $\rho=1/3$ 时，余下的 $r$ 只可能是真素或两个不同素数之积，分别给 $U=1,0$。对真素行使用 $\log r=L+O(1)$ 即得端点公式。

筛限降至 $\rho=.205$ 时，平方自由的 $r$ 至多有四个素因子。两素及四素形状都给 $U=0$，因为互补除数的 Möbius 值相同且全和为零。三素 $r=abc$、$a<b<c$ 时，$c^2<r$ 给 $U=-2$，$c^2>r$ 给 $U=0$。若 $\mathcal B_T$ 收取 $P_T$ 中前一种三素行，同一归一即给

$$
\frac L{\log2}J_{.205}
  =2R_I(N)+2R_I(X)-4L\sum_{T=N,X}\sum_{p\in\mathcal B_T}\log p+o(X).
$$

## 可以删去真补数附近的素数

每一行可另用自己的 $V_p$，从 $V$ 中删去距 $N-p$ 或 $X-p$ 不超过 $H=\sqrt X L^{12}$ 的所有素数。把 $P V$ 逐行改为 $\sum_{T,p\in P_T}\log p\,e(p\alpha)V_p(\alpha)$ 后，两条端点公式依旧成立。这样构造的伙伴观测只用远离两个目标补数的实际素数。

记 $\kappa(k)=\int_{\mathcal V}e(k\alpha)\,d\alpha$，则 $\kappa(0)=O(\Delta Q^2)$。对非零整数 $k$，每一中心给同一宽度因子，其绝对值至多 $2\Delta$。分子和为 $\sum_d(c_d(k)+c_{3d}(k))$，由 $|c_d(k)|\le(d,k)$、$c_{3d}(k)=c_3(k)c_d(k)$ 及 $\sum_{Q<d\le2Q}(d,k)\le 2Q\tau(|k|)$，得 $|\kappa(k)|\ll\Delta Q\tau(|k|)$。两端仅相距 2，故被删频率相对任一目标都落在 $|k|\le H+2$。使用 $\sum_{k\le H+2}\tau(k)\ll H\log(2H)$，删除的每行伙伴读数至多改变

$$
O\!\left(L\Delta Q^2+L\Delta QH\log(2H)\right)=O(L^{-6}).
$$

乘回 $L\log p$ 后总费用仍为 $o(X)$，而错端积分对每个留下的真素依然精确为零。

## 有限复算

从仓库根目录运行以下命令，使用 Python 标准库。

~~~sh
python3 -B scripts/check_single_octave_prime_rows.py
~~~

程序用整数和有理数核对 1,085 个三点轨道、39,992 个分母和恒等式及 3,035 个半区间除数和。在 $N=550004$ 的完整中央区间 $I$，两端 $.205$ 粗且平方自由的真素首行分别有 3,747 和 2,844 条，平衡三素行分别有 326 和 253 条。此尺度的理论 $Q$ 为零，离散检查取非空试验段 $Q=31$。渐近公式的依据是上文的纸笔估计。[独立运行程序](../scripts/check_single_octave_prime_rows.py)

<a id="mod-four"></a>

## 全部合法步长的模四窗口

设 Dirichlet GRH 成立。对每个充分大的偶数 $N$ 和每个偶平方自由步长 $2\le W\le N^{1/12}$，重置 $X=N+W$、$L=\log X$，沿用上文的 $I,I',K,Q,\Delta$。合法步长都满足 $W\equiv2\pmod4$，故 $N,X$ 分属两个不同的偶剩余类。对 $T=N,X$，取首素 $p\in I'$ 且 $P^-(T-p)>X^{1/3}$，伙伴素数 $v\in K$ 须满足 $p+v\equiv T\pmod4$。把所选各对的 $\log p\log v\,e((p+v)\alpha)$ 相加，记作 $B_4(\alpha)$。同一个首素可以属于两端，两端选择的有序对互不重合。

取 $Q<d\le2Q$ 中所有奇数 $d$，以 $d,2d,4d$ 的全部既约分数为中心作半宽 $\Delta$ 的窗口，记其并为 $\mathcal V_4$。F 得到对所有上述 $W$ 一致的纸笔归约
$$
J_4=\Re\int_{\mathcal V_4}2B_4(\alpha)\big(e(-N\alpha)+e(-X\alpha)\big)\,d\alpha,
\qquad
\frac L{\log2}J_4=2R_I(N)+2R_I(X)+o(X).
$$

每个中心 $a/d$ 与其三个四分之一圈平移恰好遍历四个中心。因而积分核在 $4\nmid k$ 时严格为零。对任一所选坐标对，错端频率 $p+v-T'$ 模四等于 2，其贡献消失。在本端补上所有未选伙伴也只添零项，于是可沿用上文完整真素多项式 $V$ 的 GRH 二范数估计。对奇补数 $r=T-p$，令 $b_q(r)=\mu(q)c_q(r)/\varphi(q)$，有 $b_d+b_{2d}+b_{4d}=2b_d$。而 $\sum_{m\le t,\ 2\nmid m}\mu^2(m)/\varphi(m)=(\log t)/2+c+O(t^{-1/5})$，故倍增段的归一仍为 $\log2$。奇数调和和给出系数 $1/2$，其余奇素数上的卷积修正与上文相同。平方因子和靠近平方根的除数仍按每个本端付 $o(X)$。若将筛限降至 $X^{.205}$，等式右端仍须扣去实际平衡三素行的 $4L\sum\log p$。

每行还可删去距两个补数不超过 $\sqrt X L^{12}$ 的全部伙伴素数。此时对任一补数，删除的频率绝对值至多 $\sqrt X L^{12}+W$，而 $W\le N^{1/12}$，故上文每行 $O(L^{-6})$ 的删除误差一致有效。对全部奇 $d\le63$ 的独立有限复算核过 825 个四点轨道、4,096 个整数核及 2,048 个奇频系数。有限计算核验的是投影与归一。要对剩余每个原成员支付父题真权，仍需一个与成员无关的 $c>0$，使该点 $J_4\ge c XG(\gcd(N,W))/L$。当公因数可变时，门槛带有其轮因子 $G(g)=g/\varphi(g)$。
