# 最大合法步长上的无条件两端下界

令 $W$ 为偶平方自由数，$N=W^{12}$，$R(T)=\sum_{p+q=T}\log p\log q$ 计有序真素数对。对任意固定 $A>0$，在 $Y\le W\le2Y$ 内，除至多 $O_A(Y/(\log Y)^A)$ 个例外，两个原端点分别满足

$$
 R(W^{12})\gg W^{12}\frac{W}{\varphi(W)},\qquad
 R(W^{12}+W)\gg W^{12}\frac{W}{\varphi(W)}.
$$

这是 Perelli（1996）推论 1 对本项目的直接应用，无需 GRH。原文对每个固定整数多项式给出加权哥德巴赫表示数的几乎处处渐近式。[Perelli，定理 1、推论 1，第 478 页](https://content.ems.press/assets/public/full-texts/serials/rmi/12/2/5197/online/10.4171-rmi-205.pdf)

分别取 $F_0(w)=w^{12}$ 和 $F_1(w)=w^{12}+w$。两份例外集合并后仍满足上述上界，限制到偶平方自由下标保留这个绝对数。原文的权包含高次素数幂，删除至少有一个加数是高次素数幂的行只付 $O(\sqrt T\log^3 T)$。对这两个偶端点均有 $W\mid T$，其奇异级数满足 $\mathfrak S(T)\ge C_2 W/\varphi(W)$，因为每个奇素数 $p\mid W$ 都有 $(p-1)/(p-2)\ge p/(p-1)$；这里 $C_2=\prod_{p>2}(1-1/(p-1)^2)>0$。这就得到原题要求的共同素因子修正。较短的下标窗 $[Y,Y+K]$ 在 $Y^{1/3+\varepsilon}\le K\le Y$ 时，两端同时失败或其中一端未达标的总人数也至多为 $O_{A,\varepsilon}(K/(\log Y)^A)$。

固定其中一个达标的下端点 $N=W^{12}$，它还一次覆盖这个 $N$ 的**所有合法步长** $W'$。因为 $W'$ 平方自由，$g=\gcd(W^{12},W')$ 整除 $W$，所以 $g/\varphi(g)\le W/\varphi(W)$。仅下端的 $R(N)$ 就达到父题所需的 $cNg/\varphi(g)$。这里对每个 $W'$ 保证的是两端总和；在原边界步长 $W'=W$ 上另有上端单独达标。

这个子族只取 $N=W^{12}$。例外上界允许事先点名的一个 $W$ 两端都低，也没有涵盖相同 $W$ 与其他起点的搭配。研究图将这条边界登记为已知定理的应用。父题的逐点门槛见[第 50.6 项](https://alingse.github.io/goldbach-subproblems/#task-50.6)。

## 从完整有序权到半数既约类

官网拆法 515fb254 的一个前提要求在 $g=\gcd(N,W)$ 的至少半数既约类中，各自取得两端合计真权 $\ge cNg/\varphi(g)^2$。其中 $R_{T,g}(b)$ 按**完整有序**素数对 $u+v=T$ 中的首素 $u\equiv b\pmod g$ 求和，两端取 $T=N,N+W$。[官网冻结命题](https://www.goldbach.tech/?lang=zh&lemma=L-goldbach-cut-cd6eebec79ac9d46657952eb#lemmas)

若 $g\mid T$ 且 $T>2g$，每一个表示的两素数都与 $g$ 互素。否则其中一素数 $u\mid g$ 也整除 $T$ 和素伙伴 $v=T-u$，从而 $T=2u\le2g$。交换 $(u,v)\leftrightarrow(v,u)$ 保持对数权，且 $v\equiv-u\pmod g$，故

$$
 R_{T,g}(b)=R_{T,g}(-b),\qquad
 \sum_{b\in(\mathbb Z/g\mathbb Z)^\times}R_{T,g}(b)=R(T).
$$

令 $S_b=R_{N,g}(b)+R_{N+W,g}(b)$。最大类 $b$ 满足 $S_b\ge(R(N)+R(N+W))/\varphi(g)$，负类 $-b$ 同时达到这个均值。模 $2$ 只有一个单位类。若 $g>2$，则 $b\ne-b$，因为 $2b\equiv0\pmod g$ 与 $(b,g)=1$ 将推出 $g\mid2$。因此对偶平方自由的 $g=2,6,10$，最大类的轨道分别覆盖 $1/1,2/2,2/4$ 个单位类。只要任一端提供 $R(T)\ge\kappa Ng/\varphi(g)$，官网半数类可直接用同一个常数 $c=\kappa$。这个论证也可单独用于一个端点。若只取中央首素区间 $T/4\le u\le T/2$，交换后首素通常落在 $[T/2,3T/4]$，该子表须连同交换的行一起计算，才能沿用同一证明。

### 同一个十二次幂下的所有严格内部步长

取奇素数 $p$、$w=2p$ 和 $N=w^{12}$。对上文 Perelli 的好下标 $w$，下端本身有 $R(N)\gg Nw/\varphi(w)\gg N$。现保持这个 $N$，一次考察每一个合法的偶平方自由 $2\le W<2p$。若 $p\mid W$，偶性将迫使 $2p\mid W$。故这些 $W$ 全有 $g=2$，同一个下端已经同时供应它们的官网半数类。倍增段 $Y\le2p\le2Y$ 中有 $\asymp Y/\log Y$ 个奇素数下标，Perelli 的 $O_A(Y/(\log Y)^A)$ 个整数例外在其中仍占 $o(1)$ 比例（取 $A>1$）。这里没有对步长数目累加例外。

在该星形步长表的最后一项 $W=2p$，有 $g=2p$。好下标在这一项的两端总权已有上文的下界。最大类与负类只保证两个单位类，而当 $p>5$ 时官网需要至少 $(p-1)/2$ 个。此边界的半数类还需要实际的类间分布估计。对 Perelli 的例外下标，两种结论仍分别取决于原端点。

### 距边界固定偏移量的原点对

固定 $d\in\{2,6,10\}$，取偶平方自由 $W$ 和 $N=W^{12}+d$，保留最初选定的步长 $W$。这时 $g=(W,d)\in\{2,6,10\}$。对固定多项式 $w^{12}+d$ 应用同一个 Perelli 定理，得到 $R(N)\gg N\mathfrak S(N)\gg Ng/\varphi(g)$。所以在 $Y\le W\le Y+K$、$Y^{1/3+\varepsilon}\le K\le Y$ 中，除 $O_{A,\varepsilon}(K/(\log Y)^A)$ 个下标外，原点对满足官网半数类前提。三个固定偏移可共用同一份例外上界，常数取有限三个下界之最小者。下端已足够，若需要两个端点分别的总权，可对 $w^{12}+w+d$ 再用一次 Perelli。两端分别的最大类可以不同。

### 有限核验

给定反射等权与总权下界，Lean 引理 `half_unitResidues_of_reflection` 推出模 2、6、10 至少半数既约类过门。实际素数对的反射来自上文交换两个加数的双射。[Lean 有限引理](../GoldbachSubproblems/ReflectedResidueWeights.lean)

在仓库根目录运行 `python3 -B scripts/check_perelli_wheel_classes.py`。程序对实际素数和逐类记录无序素数对及其重数，精确核验相反类的配对多重集完全相同，因而包括原双对数权在内的任意对称行权都相等。另验证有限范围内的严格内部步长、边界公因数及三个固定偏移。有限核验针对反射和整除推论，渐近例外人数使用上引原定理。[有限证书](../scripts/check_perelli_wheel_classes.py)

## 短窗内所有多对数模的中央首素类

D 在 2026 年 11 月 30 日的第 1192 号研究稿中，沿 Perelli 的证明处理了预先指定的偏移与首素类。取 $X=Y^{12}$、$L=\log(2X)$，固定 $D,A,\varepsilon>0$ 与 $0<\eta<1/4$。每个区间 $Y\le w\le Y+K$ 满足 $Y^{1/3+\varepsilon}\le K\le Y$。在看下标 $w$ 之前选定至多 $L^D$ 个非负偶偏移 $c\le X$，可随尺度改变。记 $N=w^{12}+c$、$T\in\{N,N+w\}$，首素区间统一取 $[N/4,N/2]$。令 $C_{a,d}(N,T)$ 为该区间内 $p+r=T$、$p\equiv a\pmod d$ 的有序真素数对的双对数权。

对充分大的 $Y$，每个这样的短窗有一份至多 $O_{D,A,\varepsilon,\eta}(K/L^A)$ 个整数下标的共同例外集。余下每个偶 $w$、每个预选 $c$、两个 $T$、每个 $d\mid T,\ d\le L^D$ 以及每个既约 $a\bmod d$ **同时**满足

$$
 \left|\frac{\varphi(d)C_{a,d}(N,T)}{N\mathfrak S(T)}-\frac14\right|\le\eta .
$$

这是无条件的纸笔推广，精度 $\eta$ 事先固定。Perelli 原定理针对固定多项式的完整表示和，其常数允许依赖多项式。原文较短的 $7/36$ 下标指数用于存在表示的结论，以上带权均方使用 $1/3+\varepsilon$。这里的逐类渐近尚未形式化为 Lean 定理。[Perelli 原文，第 478–485 页](https://content.ems.press/assets/public/full-texts/serials/rmi/12/2/5197/online/10.4171-rmi-205.pdf)

**固定模数的文献先例。** Adele Lopez（2015）定理 3.1、推论 3.2 对固定模数 $m$、指定的两个既约类 $s_1,s_2$ 和固定的 $k$ 次整系数多项式 $F$（首项系数为正）给出了带同余限制的 Goldbach 均方估计。在论文的尺度 $Z$ 上，取 $Z^{1/(3k)+\varepsilon}\le H\le Z^{1/k-\varepsilon}$。对每个固定 $A>0$，区间 $[Z^{1/k},Z^{1/k}+H]$ 中除 $O(H/(\log Z)^A)$ 个下标外，论文定义的受限表示权有误差 $O(Z/(\log Z)^A)$ 的渐近式。对偶数 $m$ 且 $F(n)\equiv s_1+s_2\pmod m$ 的合格下标，推论给出两素数分别落在指定类的表示。Lopez 用此法证明，对每个正整数 $\ell$，有无穷多个虚二次数域的 2-类群型为 $(2,2^\ell)$。本文 D 的估计还要求模数可随尺度增长至 $L^D$，两个端点和全部预选偏移、模数及既约类共用例外集，并按原中央首素区间计权。这些是一致性要求，本文只主张前述纸笔推导，不据此断言文献优先权。[Lopez，定理 3.1、推论 3.2 及定理 3.4](https://arxiv.org/pdf/1302.3453#page=7) · [期刊版本](https://doi.org/10.7169/facm/2015.52.1.3)

**官网逐类门槛。** 对任意合法步长 $W'$，取 $d=\gcd(N,W')$。若 $d\le L^D$，好下端的每个既约首素类单独已有 $(1/4-\eta)C_2Nd/\varphi(d)^2$ 的真权下界，使用了 $\mathfrak S(N)\ge C_2 N/\varphi(N)\ge C_2d/\varphi(d)$。同一下端对所有这类 $W'$ 同时有效。若偶平方自由 $w$ 本身充当步长，$d=(w,c)$，且两个原端点共享 $d$，便可分别对每端的同一批全部既约类使用公式。对 $d=1$ 的总权估计还覆盖好下端的任意合法步长所需的父题总权。在 $c=0,W'=w$ 的原边界，$d=w\asymp X^{1/12}$ 超出此逐类范围。共同例外可包含一个预先点名的下标。[官网逐类量词](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-cd6eebec79ac9d46657952eb)

**主弧的局部系数。** 用 Siegel–Walfisz 定理估计模 $m=\operatorname{lcm}(q,d)$ 的各单位类。第二枚素数的系数为 $\mu(q)/\varphi(q)$，合并分母 $q$ 的全部既约分子后得到

$$
 \frac{\mu(q)}{\varphi(q)\varphi(m)}
 \sum_{\substack{u\bmod m,\ (u,m)=1\\ u\equiv a\ (d)}}c_q(u-T)
 =\frac{\mu(q)^2c_q(T)}{\varphi(d)\varphi(q)^2}.
$$

$\mu$ 为 Möbius 函数，$c_q$ 为 Ramanujan 和。非平方自由 $q$ 的两边为零。平方自由时，若 $p\mid(q,d)$，则 $p\mid T$ 且 $a$ 是单位，所以 $c_p(u-T)=-1$；未限制的单位平均同样为 $-1$。其余 $p\mid q$ 的剩余类均匀。中国剩余定理遂给上式。取 $P=L^B$。对绝对奇异级数的系数乘 $q^{1/\log L}$，其欧拉积仍一致为 $O(\mathfrak S(T))$，于是 $q>P$ 的尾项至多 $O(e^{-B}\mathfrak S(T))$。取足够大的固定 $B$ 即达到所选相对精度。

**余弧移位。** 记 $S_{I,a,d}$ 为带首素类限制的 Mangoldt 和，$S_I$ 为区间 $I$ 上的未限类和，$V$ 为第二列，$e(t)=e^{2\pi i t}$。有限 Fourier 展开给 $S_{I,a,d}(\alpha)=d^{-1}\sum_h e(-ah/d)S_I(\alpha+h/d)$。在 Perelli 式（5）的双积分中，先对外层用 Parseval 与 Cauchy，把费用控在 $O(XL)$ 乘内层积分的上确界。内层用 $2|S_{I,a,d}V|\le|S_{I,a,d}|^2+|V|^2$。J 独立核对了这一步的 Jensen 次序及上面的主弧系数。对内层的 $|S_{I,a,d}|^2$ 取平均后，每项只含一个 $h$，因而可同时平移 $\alpha,\xi$ 各 $h/d$。多项式测试和的自变量 $\alpha-\xi$ 保持原值。两变量原在截点 $P$ 的余弧，平移后仍在较小截点 $P_0=L^{B-D}$ 的余弧，因为逆移有理点的约分母至多 $dP_0\le P$，原文弧半宽为 $P/X$。内层以非负核扩域后可用原文式（5）至（25）的上确界估计。常数偏移 $c$ 对测试和只乘模一相位。

这样每个 $a,d,c$ 的余弧均方对任意固定 $M$ 可控在 $O(KX^2L^{1-M})$，其中 $B$ 依赖 $M,D$。以 $\eta X/\varphi(d)$ 为阈值并取并集，选择 $M>A+5D+4$ 足以容纳全部类、模数和偏移。对移动首素区间用有限个固定比例区间内外夹逼，再逐端删去含高次素数幂的行，总损失至多 $O(\sqrt X L^3)$。因此首素区间无须交换两枚素数；这里每个类的中央下界由原和直接得到。

**复算。** D 的双单位计数核过 7,344 项主系数、42 个欧拉积和 40 个平方自由窗，并在 24 个实际端点核对了 49 个既约类样例。公开脚本另直接从模 $\operatorname{lcm}(q,d)$ 的单位类求和，用精确分数核过 12,240 项主系数。运行 `python3 -B scripts/check_perelli_wheel_classes.py` 可复现后者。[公开复算程序](../scripts/check_perelli_wheel_classes.py)
