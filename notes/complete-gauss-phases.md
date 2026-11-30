# 完整高导子层在两端的相位和目标行符号

设 $N$ 为偶数，$W\ge2$ 为偶平方自由数，$W^{12}\le N$。写 $X=N+W,\ L=\log(2X),\ Z=\lfloor\sqrt X/L^3\rfloor,\ H=\lceil X/Z\rceil,\ U=H/L^{3/2}$。在题设 Dirichlet GRH 下，A 将尖截 Mangoldt 余弧逐端化为 $U<q<2H$ 上全部既约分子的离散和，分母权 $0\le A_q\ll1/(qH)$。这里 $e(t)=\exp(2\pi i t)$，$S(\alpha)=\sum_{m\le X}\Lambda(m)e(m\alpha)$。每个完整导子层包含导子恰为 $s$ 的全部乘积特征。对充分大的 $X$，每条满足 $(pp',q)=1$、$p+p'\equiv N$ 或 $X\pmod q$ 的真实素数对在 $s\ge H^{7/12}$ 的完整层上都有非负实部，逐个特征可以出现负值。这条正性覆盖整数和等于目标或同余于目标的单位素数行。其余行的有符号净额仍待估计。本文给出公式、适用条件和两个可复算的例子。[原 Farey 单元版本](high-conductor-cross-terms.md)

## 从原积分到完整分子和

令 $\mathcal A_0$ 为原题冻结主弧。A 对 $T=N,X$ 分别得到

$$
\int_{\mathcal A_0^c}S(t)^2e(-Tt)\,dt
=\sum_{U<q<2H} A_q\sum_{a\bmod q}^{*}S(a/q)^2e(-Ta/q)+o(X).
$$

固定非零、非负的光滑函数 $w$，其支撑紧含于 $(1,2)$。置 $C=\sum_m w(m/H)$、$A_q=C^{-1}\sum_{q\mid m}w(m/H)/m$（$m$ 取正整数），则 $A_q\ll 1/(qH)$。对原卷积中的偏差 $k=n_1+n_2-T$，有精确恒等式

$$
\mathbf1_{k=0}=C^{-1}\sum_{m\mid k}\bigl(w(m/H)-w(|k|/(mH))\bigr).
$$

$k\ne0$ 时，正约数对合 $m\leftrightarrow |k|/m$ 使两项相消。$k=0$ 时所有正整数均整除 $k$，第一项和为 $C$，第二项为零。用 $\mathbf1_{m\mid k}=m^{-1}\sum_{q\mid m}c_q(k)$ 展开，其中 $c_q$ 是 Ramanujan 和。因 $|k|\le2X$，若 $q>Y=\lceil2X/H\rceil$ 且 $q\mid m$，则 $|k|/(mH)\le1$。这些分母只留下正系数 $A_q$，每个分母求和全部既约分子。[Iwaniec–Munshi 的除数对合，§3](https://www.numdam.org/articles/10.5802/jtnb.724/)

对 $q\le Y$，令 $I=\int_0^\infty w(u)\,du/u$、$g_0(y)=I-\sum_{j\ge1}w(|y|/j)/j$。$c_q(k)$ 的系数为 $(g_0(k/(qH))+D_q)/(qC)$，其中 $D_q\ll_A(q/H)^A$ 来自光滑求和。$g_0$ 是偶 Schwartz 函数且 $\int g_0=\int w$。其周期 Fourier 核在 $v=0$ 处为 $1+O(H^{-2})$，在尺度 $1/(qH)$ 之外快速衰减。逐分母的 GRH 局部均方以该核绝对值加权，把 $S(a/q+v)$ 与 $\mu(q)\sum_{0\le n\le X}e(nv)/\varphi(q)$ 的平方误差控制在 $O(XL^4/H)$（已加齐全部既约分子）。模型平方质量为 $O(X/\varphi(q))$，故平方替换总费 $O(YXL^4/H+XL^2\sqrt{Y/H})=O(X/L)$。$D_q$ 的总费为 $o(X)$。对 $q\le N^{1/10}$ 保留冻结窗，其外模型尾为 $O(X/L^3)$。对其余 $q\le Y$ 使用 $\sum_{q>Q}^{q\le2H}|c_q(T)|/\varphi(q)^2\ll_\epsilon X^\epsilon/Q$。这样低分母逐端恢复冻结主弧到 $o(X)$。[尖截和的局部均方与有理窗](residual-rational-windows.md)

在 $Y<q\le Q_0=\sqrt X/L^{3/2}$ 上，非主特征按分子正交的加权二矩为 $O(XL^4Q_0/H)=O(X/\sqrt L)$，主模型及混合项的有符号总费为 $o(X)$。在 $Q_0<q\le U$，加法大筛给 $O(XL(X/(HQ_0)+U/H))=O(X/\sqrt L)$。剩余范围中，小于等于 $R=\sqrt X/L^{5/2}$ 的单个非主导子总二矩为 $O(X/L^{3/2})$，与原块的交叉费为 $O(X/L^{1/4})$。相等特征的对角项也可用平方映射与 Parseval 移走。对乘积导子 $s\le B$，固定乘积后真系数的绝对和为 $O(XL^4)$，式 (1) 给 $q=d_Tsk_T$、$|G_T|\le d_T\sqrt{s}$。将 $d_T\mid T$、$s\le B$、$k_T\le2H/(d_Ts)$ 求和，得到 $O_\epsilon(X^{1+\epsilon}B^{3/2}/H)$。故 $B=H^{2/3-\delta}$（$\delta>0$ 固定且充分小）时，费用为 $o(X)$。以下逐行公式会明确何处需要保留一个乘积的全部配对。

## 两个完整 Gauss 核

令 $G_T=\sum_{a\bmod q}^{*}\eta(a)e(-Ta/q)$，其中 $\eta$ 由模 $s\mid q$ 的本原特征 $\eta^*$ 诱导。记 $g=(N,W)=(N,X),\ d_T=(q,T),\ Q_T=q/d_T$。单位群投影到模 $Q_T$ 的每个纤维大小为 $\varphi(q)/\varphi(Q_T)$。除非 $s\mid Q_T$，特征在每个纤维的和为零。若 $s\mid Q_T$，置 $k_T=Q_T/s$。在 $k_T$ 平方自由且 $(k_T,s)=1$ 时，

$$
G_T=\frac{\varphi(q)}{\varphi(Q_T)}
    \overline{\eta^*}(-T/d_T)\,\mu(k_T)\eta^*(k_T)\,\tau_s(\eta^*),
\qquad
\tau_s(\eta^*)=\sum_{a\bmod s}^*\eta^*(a)e(a/s).
\tag{1}
$$

其余情况 $G_T=0$。模 $Q_T$ 的频数 $T/d_T$ 是单位，换元给出其共轭特征。把完全 Gauss 和中的互素指示按 Möbius 展开，只剩 $k_T$ 一项，即式 (1)。这也涵盖 $s=1$。

若两核均非零，每个 $p\mid s$ 都有 $v_p(N)=v_p(X)=v_p(q)-v_p(s)$。因此 $n=N/g,\ x=X/g$ 均为模 $s$ 的单位。令 $u=xn^{-1}\bmod s$，则

$$
\frac{G_X}{G_N}
=\frac{\varphi(Q_N)}{\varphi(Q_X)}
 \frac{\mu(k_X)}{\mu(k_N)}\,\overline{\eta^*}(u).
\tag{2}
$$

在模 $s$ 的单位中，由 (1) 得到的有理比为 $(X/d_X)k_N/((N/d_N)k_X)$，代入 $k_T=q/(d_Ts)$ 并约掉公因子恰为 $x/n$。只有一端非零时，直接保留那一端。在同一双端非零导子上，振幅 $a=|G_N|,\ b=|G_X|$ 及 Möbius 符号均与本原特征无关。

## 先切分母，再计算逐导子相位

置 $z=G_X a/(G_N b)$。本原特征数记为 $\varphi^*(s)$。正负谐波互为共轭，故下式取固定正整数 $j$ 即可。模因子上的特征正交及 Möbius 反演给

$$
\sum_{\operatorname{cond}\eta=s}\overline{\eta^*}(u)^j
= \sum_{d\mid(s,x^j-n^j)}\mu(s/d)\varphi(d),
\qquad
\left|\sum_{\operatorname{cond}\eta=s}z^j\right|\le(s,x^j-n^j).
\tag{3}
$$

右端的符号因子在绝对值中消失。所有合法 $W\le N^{1/12}$ 下，$j=1$ 的上界总是 $W/g$。非空本原层满足 $\varphi^*(s)\ge s^{1-o(1)}$。事实上本原数可乘，$p$ 的因子为 $p-2$，$p^e$（$e\ge2$）为 $p^{e-2}(p-1)^2$，故非空时 $\varphi^*(s)\ge s/4^{\omega(s)}$。因此 A 的剩余 $s>H^{2/3-\delta}$（固定 $0<\delta<1/2$）上，无需切分母就有

$$
\sum_{\operatorname{cond}\eta=s}|G_N+G_X|^2
=\varphi^*(s)(a^2+b^2)+O(2ab\,W/g).
$$

对任意固定 $J$，还可让 $1\le j\le J$ 全部接近零。固定 $0<\alpha<\beta<1/3-\delta/2$，从**原始完整分子和**中切掉对某个 $j\le J$ 有 $(q,x^j-n^j)>X^\alpha$ 的分母。由于 $x^j-n^j$ 是非零且至多 $X^J$ 的整数，按其大约数求和，所切分母至多 $H X^{-\alpha+o_J(1)}$ 个。A 的逐模 GRH 界在 $q>U$ 给

$$
A_q\sum_a^*|S(a/q)|^2
\ll\frac{1}{qH}\biggl(\frac{X^2}{\varphi(q)}+qXL^4\biggr)
\ll XL^{O(1)}/H .
$$

两原积分的切除费用分别为 $X^{1-\alpha+o_J(1)}$。随后再在保留分母中应用 A 的主特征及导子截断，这些步骤允许取分母子集。对余下每个双端非零的导子 $s>H^{2/3-\delta}\ge X^\beta$，式 (3) 推出

$$
\max_{1\le j\le J}\frac1{\varphi^*(s)}
     \left|\sum_{\operatorname{cond}\eta=s} z^j\right|
 \le X^{\alpha-\beta+o(1)}.
\tag{4}
$$

对任意预定精度，先取足够大且固定的 $J$，用圆周区间的三角多项式上下逼近（或 Erdős–Turán 不等式），得到区间比例与其弧长比例的误差小于该精度，对每个保留层一致。这里的计数按模 $s$ 的全部本原特征等权。若给每个 $\eta$ 乘上实际素数对系数、或只给定某些 $\chi,\psi$，式 (3) 中的完整正交和会改变。

D 给出可增长谐波的版本。令 $J=\lfloor\exp(L/(1000\log L))\rfloor,\ P=\prod_{j\le J}(x^j-n^j)$。原尖截平方按 $(q,P)\ge X^{1/4}$ 切去整模，逐端只付 $O(X/L^{46})$。证明用 $T_0=\max(e^4,2LJ^2)$ 及 $\sigma=1/\log T_0$ 对 $P$ 的大约数作 Rankin 估计。因 $\log P\le T_0$，有 $\prod_{p\mid P}(1-p^{-1+\sigma})^{-1}\ll(1+\log T_0)^{e^2}$。对 $p\le T_0^2$ 用 $p^\sigma\le e^2$ 及素数倒数和，大素数部分用 $\log P$ 控制数量。乘 $X^{-\sigma/4}$ 后，所切分母数为 $O(H/L^{50})$。剩下每个分母的 $j\le J$ 各阶矩都用 $(s,x^j-n^j)<X^{1/4}$ 控制，例如 $s>H^{7/12}$ 时也可估计随 $X$ 缩小的角窗。

## 非单位分母上的真实目标行

对一条频率和 $t$ 的单位素数行，在分子 $a$ 上展开 $e(ta/q)$，其 $\eta$ 系数为 $\overline{G_q(\eta,t)}/\varphi(q)$。这里按乘积特征 $\eta$ 合并其**全部**配对。F 在两端均为单位时得到每个 $\eta$ 的两端目标行系数均非负。在任意双端非零层上，对 $t=N$ 和 $t=X$，每条原行的两相位合计实部依次为

$$
\frac{a^2+ab\Re z}{\varphi(q)},\qquad
\frac{b^2+ab\Re z}{\varphi(q)} .
\tag{5}
$$

实际每条行还乘自己的正对数权及 $A_q$。两式之和为 $|G_N+G_X|^2/\varphi(q)$，但实际两端的目标行数和权重各自独立。若 $b>a$，较小振幅端的单条谱在 $\Re z<-a/b$ 时取负。

分别从两端取与 $q$ 互素的真素数对，可将相同的对数权配额逐个匹配，全部匹配部分都得到上述非负平方，剩余费用只涉及两端可用总权之差。这里始终使用完整分子权。另一种按非零整数偏差 $k$ 重新加权的分解使两端非目标行的合计实部等于 $-M+o(X)$，其中 $M$ 为两端冻结主弧实部之和。这种改权改变了单个偏差的系数，不能将其总额重复加进本页的离散和。

取 $W=2,\ N\equiv8\pmod{30},\ q=5\ell,\ s=\ell$，其中 $\ell>5$ 为不整除 $NX$ 的素数。此时 $d_N=1,d_X=5,\ a=\sqrt\ell,\ b=4\sqrt\ell$，而 $z=-\overline{\eta^*}(u)$。例如 $N=4118=1039+3079,\ X=4120,\ q=35$，取模 $7$ 的二次特征。两素数皆为模 35 单位，$u=2\bmod7$ 为平方，低端这一条真行在此乘积特征上的归一系数恰为 $-7/8$。该例只检验局部公式。

在渐近原分母范围也有同样现象。固定 $w$ 在 $(1,2)$ 中一段闭区间上严格为正，取 $5\ell/H$ 落在其内，故 $U<5\ell<2H,\ A_{5\ell}>0$。素数定理给 $\gg H/\log H$ 个候选，整除 $NX$ 者为 $O(L)$，固定精度的式 (4) 所切者也只有 $o(H/\log H)$。对任意预定精度，在每个保留模数上，$\Re z<-1/2$ 的本原特征比例在该精度内接近 $1/3$。它们都给低端目标行负谱。取 $N=2p,\ p\equiv19\bmod30$ 的无穷素数列，即有实际原行 $p+p=N$。这些负值出现在个别特征上。父题仍需估计实际带权交叉配对的合计实部。

另一例位于归约的分母范围内。取 $N=995336320,\ W=2,\ s=1000003,\ q=5s$，则 $U<q<2H$。上端 $X=11+995336311$ 是两个模 $q$ 单位素数之和。模 $s$ 的二次特征在 $X/N\equiv4\bmod s$ 上取 $1$，且 $G_N/G_X=-4$。这条上端行的归一实谱为 $-3s/\varphi(q)$。该数针对选定特征和分母，计入离散总和时还要乘 $A_q$ 与原对数权。

## 完整导子层恢复逐行正性

在 $s\ge H^{7/12}$ 的每个非空本原层上，D 得到更强的逐行结论。设 $a_T=|G_T|$，把一条满足 $p+r=T,\ (pr,q)=1$ 的真素行展开，先保留每个 $\eta$ 对应的全部有序特征对，再加齐全部 $\operatorname{cond}\eta=s$。若 $a_T=0$，该层贡献为零。若仅本端非零，该行的归一贡献恰为 $\varphi^*(s)a_T^2/\varphi(q)$。两端均非零时，所求为

$$
\frac{\varphi^*(s)a_T^2}{\varphi(q)}
\left(1+O\!\left(\frac{q(W/g)(\log\log(3s))^2}{s^2}\right)\right).
$$

当 $\varphi^*(s)=0$ 时直接取空和零。对非空层，前述素数幂公式给出 $\varphi^*(s)\gg s/(\log\log(3s))^2$。其中奇素 $p$ 恰出现一次时，$(1-2/p)/(1-1/p)^2=1-1/(p-1)^2$，这些局部修正的无穷乘积为正，$p=2$ 单独计算。由式 (1) 和 $(k_T,s)=1$，两端的振幅比及其倒数都至多 $q/s$。把这一界和式 (3) 的 $|m_1|\le W/g$ 代入式 (5) 即得误差。由 $q<2H,\ W\le X^{1/12},\ s\ge H^{7/12}$，相对误差至多 $O((\log\log X)^2/\sqrt{\log X})$，故充分大时每条本端非零行各自严格为正，两个端点可分别使用。

上述模 35 例中，共有五个模 7 的本原特征。逐特征的 $-7/8$ 计回完整层后，式 (5) 中下端与上端单位行的归一系数分别为 $21/8$、$49/2$。下端有上述已给出的真行，上端数值指任一上端单位行的系数。程序从两端完整 Gauss 和直接验算两个层和。完整乘积纤维或完整本原层若再被截去一部分，需要重估实部。

## 同余目标行及大素数分母

D 的完整导子层结论还适用于 $p+p'\equiv T\pmod q$ 的每条单位素数行，因为 $e((p+p')a/q)=e(Ta/q)$。在 $U<q<2H$ 内有 $q>W$，对应 $N$ 和 $X$ 的两类行互斥。令 $\theta_b=\sum_{p\le X,\ p\equiv b\bmod q}\log p$、$\nu=\#\{b\bmod q:(b(T-b),q)=1\}$。GRH 与特征正交给 $\sum_b^*|\theta_b-X/\varphi(q)|^2\ll XL^4$。于是这类真实有序行的总对数权是

$$
\sum_{(b(T-b),q)=1}\theta_b\theta_{T-b}
=\frac{\nu X^2}{\varphi(q)^2}
+O\!\left(\frac{X^{3/2}L^2\sqrt{\nu}}{\varphi(q)}+XL^4\right)\gg X^2/q .
$$

最后一步使用 $T$ 为偶数及 $q\nu/\varphi(q)^2\ge\prod_{p>2}(1-1/(p-1)^2)>0$，在上述分母范围内两项误差都是相对小量。这些行包括整数和恰为 $T$ 的行和整数和为 $T+jq$ 的行。单个整数目标上分别有多少真权，仍需控制其余和线。

F 对素模 $U<q<2H$ 且 $q\nmid uvNX$ 的有序真素行 $(u,v)$，还保留了单个导子与乘积导子均大的互异特征对。删去单主特征、乘积主特征及相等特征后，每条行在端点 $T$ 的核为 $c_q(u+v-T)+O(1)$。其中相等特征的核恰为

$$
\frac{q}{q-1}\#\{h\bmod q:uh^2-Th+v=0\}-1,
$$

至多两根，其余主特征删项也各为 $O(1)$。故同余匹配时为 $q+O(1)$，其余行逐个仅能负 $O(1)$。在 $H<q<2H$ 内取 $w(q/H)$ 有正下界的一段，并取所选非目标和线 $u+v=T-2j(N,W)q$，$1\le j\le\lfloor L\rfloor$，$u,v>2H$。每条所选行有一个匹配素模提供 $\gg1/H$，而全部大素模的负系数尾至多 $O(\log L/(HL))$。结合短窗内例外和线计数，可选出的非目标行在此素模部分合给 $\gg X(N,W)/\varphi((N,W))$ 的正贡献。真实目标行对与该行及两端互素的大素模也保留正贡献。全部合数模与未选真行的净额仍缺下界，因此这两种正贡献尚不能判定指定双低点通过。

## 运行程序

在仓库根目录运行 `python3 -B scripts/check_complete_gauss_phases.py`，需 Python 3.8 或更新版本，仅用标准库。程序直接枚举单位群，以整数相位组成 Gauss 和，用圆分域内 $P\overline P$ 的迹判断 $P=0$。38 个模数共核验 12,470 个零与非零判据、16,571 个双端比（其中 1,755 个公因数不同）及 11,892 个本原相位矩。两个负例均核查实际所列素数与精确系数，模 35 的样本另求整个导子层的和。渐近范围由正文的解析估计给出。[复算程序](../scripts/check_complete_gauss_phases.py)

若要在同一完整分子和中计入失配行，可按分母的唯一大素因子分组。每组等于两份真实同余配对权之差。G 正检验其中只含一个素分母的情形。[按唯一大素因子合并完整分母](large-prime-denominator-groups.md)
