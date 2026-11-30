# 最大合法步长上的无条件两端下界

令 $W$ 为偶平方自由数，$N=W^{12}$，$R(T)=\sum_{p+q=T}\log p\log q$ 计有序真素数对。对任意固定 $A>0$，在 $Y\le W\le2Y$ 内，除至多 $O_A(Y/(\log Y)^A)$ 个例外，两个原端点分别满足

$$
 R(W^{12})\gg W^{12}\frac{W}{\varphi(W)},\qquad
 R(W^{12}+W)\gg W^{12}\frac{W}{\varphi(W)}.
$$

这是 Perelli（1996）推论 1 对本项目的直接应用，无需 GRH。原文对每个固定整数多项式给出加权哥德巴赫表示数的几乎处处渐近式。[Perelli，定理 1、推论 1，第 478 页](https://content.ems.press/assets/public/full-texts/serials/rmi/12/2/5197/online/10.4171-rmi-205.pdf)

分别取 $F_0(w)=w^{12}$ 和 $F_1(w)=w^{12}+w$。两份例外集合并后仍满足上述上界，限制到偶平方自由下标保留这个绝对数。原文的权包含高次素数幂，删除至少有一个加数是高次素数幂的行只付 $O(\sqrt T\log^3 T)$。对这两个偶端点均有 $W\mid T$，其奇异级数满足 $\mathfrak S(T)\ge C_2 W/\varphi(W)$，因为每个奇素数 $p\mid W$ 都有 $(p-1)/(p-2)\ge p/(p-1)$；这里 $C_2=\prod_{p>2}(1-1/(p-1)^2)>0$。这就得到原题要求的共同素因子修正。较短的下标窗 $[Y,Y+K]$ 在 $Y^{1/3+\varepsilon}\le K\le Y$ 时，两端同时失败或其中一端未达标的总人数也至多为 $O_{A,\varepsilon}(K/(\log Y)^A)$。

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
