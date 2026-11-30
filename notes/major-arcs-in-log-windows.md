# 每个对数窗口内，至多一个偶数会缺少足额主弧贡献

固定 $A>0$、$0<\eta<1$。对每个充分大的偶数 $N$，在 $[N,N+(\log N)^A]$ 内，除至多一个偶数 $T$ 外，其余每个偶数的哥德巴赫主弧贡献均至少为 $(1-\eta)T\mathfrak S(T)$。主弧截断所用的指数只依赖精度 $\eta$。这是 C 对原端点 $N,N+6$ 的公因数选择法在同一窗口上的无条件纸笔推论。原端点的真素数配对总权还包含一项可取负值的次弧贡献。[Montgomery–Vaughan 原刊](https://doi.org/10.4064/aa-27-1-353-370) · [固定起点的可选步长问题](two-fixed-steps.md#把可选上端放宽到-n-加一个对数)

## 全窗共用的素数和

取 $X=3N/2$，使全窗落在 $(X/2,X]$。选足够小的固定 $\delta>0$，取 $P=X^{6\delta}$、$Q=X/P$ 和 $e(t)=\exp(2\pi i t)$。用真实素数上的截断和
$$
S(\alpha)=\sum_{P<p\le X}(\log p)e(p\alpha).
$$
在圆周上合并所有 $q\le P$、$(a,q)=1$、$|\alpha-a/q|\le1/(qQ)$ 的主弧，记为 $\mathfrak M$，余集记为 $\mathfrak m$。记 $R_1(T)$、$R_2(T)$ 为分别在这两部分上积分 $S(\alpha)^2 e(-T\alpha)$ 的结果。它们均为实数，合计恰好数两枚素数都超过 $P$ 的有序对数权，因而 $R(T)\ge R_1(T)+R_2(T)$。这里 $R(T)=\sum_{p+q=T}\log p\,\log q$ 对所有有序真素数对求和。对偶数 $T$，二元奇异级数为 $\mathfrak S(T)=2C_2\prod_{p\mid T,\,p>2}(p-1)/(p-2)$，其中 $C_2=\prod_{p>2}(1-1/(p-1)^2)>0$。[原刊第 355 页，式 (2.2)–(3.1)](https://matwbn.icm.edu.pl/ksiazki/aa/aa27/aa27126.pdf#page=2)

## 为什么至多需要剔除一个偶数

若当前尺度没有例外实特征，Montgomery–Vaughan 给出 $R_1(T)=T\mathfrak S(T)+O(XG(T)e^{-c/\delta})$，其中 $G(T)=T/\varphi(T)\asymp\mathfrak S(T)$。先取 $\delta$ 足够小，全窗的每个偶数都符合要求。[原刊第 367 页](https://matwbn.icm.edu.pl/ksiazki/aa/aa27/aa27126.pdf#page=8)

若有例外原始实特征，整个窗口共用其导子 $r\le P$ 和实零 $\beta$。令 $g=(T,r)$。原刊在 $T\mathfrak S(T)$ 外给出二次项 $\widetilde I(T)\widetilde{\mathfrak S}(T)$，其中 $0\le\widetilde I(T)\le T^\beta\le T$。因为原始二次导子的奇部平方自由、2 部分至多为 8，将带波浪的式 (6.16) 与 $\mathfrak S(T)$ 约分得到
$$
\frac{|\widetilde{\mathfrak S}(T)|}{\mathfrak S(T)}
\le\prod_{\substack{p\mid r,\ p\nmid T\\p\ge5}}\frac1{p-2}
\le\sqrt{\frac{24g}{r}} .
$$
第二步用了 $p-2\ge\sqrt p$ 和 $r/g\le24\prod_{p\mid r,\,p\nmid T,\,p\ge5}p$。式 (6.17) 的带波浪版本另有三个误差。混合项除以 $XG(T)$ 至多 $O(r/\varphi(r)^2)$，截断费用至多 $O(X^{1+\delta}g/P)$，其余误差除以 $XG(T)$ 至多 $O(e^{-c/\delta})$。最后一界使用原刊带波浪的式 (7.1) 和例外零满足的 $(1-\beta)\log P\ll1$。[原刊第 365 页](https://matwbn.icm.edu.pl/ksiazki/aa/aa27/aa27126.pdf#page=7) · [第 366–367 页](https://matwbn.icm.edu.pl/ksiazki/aa/aa27/aa27126.pdf#page=8)

写 $D=\lfloor(\log N)^A\rfloor$。全窗任选两个不同偶数 $T,U$，有
$$
(T,r)(U,r)
=\operatorname{lcm}((T,r),(U,r))\,(T,U,r)
\le r|T-U|\le rD .
$$
因此至多一个端点有 $g>\sqrt{rD}$。所有其余端点的截断费均为 $O(X^{1-2\delta}\sqrt D)=o(X)$，二次项相对于主项的绝对值均为 $O((D/r)^{1/4})$。Siegel 定理给每个固定 $\epsilon>0$ 的 $1-\beta\gg_\epsilon r^{-\epsilon}$。与 $1-\beta\ll1/\log P$ 合用，得到沿这些例外导子 $r/(\log X)^A\to\infty$。混合项也随之趋零。先按 $\eta$ 选择 $\delta$，再按 $A,\eta$ 取充分大的 $N$，即可同时保住全部 $g\le\sqrt{rD}$ 的端点。这里的起算门槛可能无效。对单独的 $N,N+6$，将差的上界换成 6 就足以选出一端。[Siegel 定理原刊](https://doi.org/10.4064/aa-1-1-83-86)

## 固定起点的步长选到一个对数，次弧还需给出什么

令 $H=\lfloor\log N\rfloor$、$A=1$，固定 $\eta=1/4$。从偶平方自由的 $2\le W\le H$ 中，若有例外导子则剔除满足 $(N+W,r)>\sqrt{rH}$ 的那至多一项，记所余步长为 $\mathcal W$。这些步长对充分大的 $N$ 均有 $W^{12}\le N$。由于 $W=2m$ 且 $m$ 为奇平方自由数，剔除前的人数为 $(2/\pi^2+o(1))H$，故 $|\mathcal W|\gg H$。置
$$
M_N=\sum_{W\in\mathcal W}R_1(N+W),\qquad
E_N=\sum_{W\in\mathcal W}R_2(N+W)
=\Re\int_{\mathfrak m}S(\alpha)^2 e(-N\alpha)
                   \sum_{W\in\mathcal W}e(-W\alpha)\,d\alpha .
$$
上文给出 $M_N\ge \tfrac34\sum_{W\in\mathcal W}(N+W)\mathfrak S(N+W)\gg NH$。剩下的一条充分条件是存在固定 $\kappa>0$，使每个充分大的偶数 $N$ 都满足
$$
E_N\ge -M_N+\kappa NH .
$$
若达到这个门槛，就有 $\sum_{W\in\mathcal W}R(N+W)\ge\kappa NH$。由 $\sum_{W\le H}G((N,W))\le\sum_{W\le H}G(W)\ll H$，至少有一个合法 $W$ 在同一个原上端满足 $R(N+W)\gg_\kappa N G((N,W))$。再用 $\sum_{W\in\mathcal W}R(N+W)^2\ll N^2H$ 的上筛二阶矩，就可抽出正比例的达标步长。对每个指定 $N$ 的上述带符号次弧下界仍开放。[二阶矩推导与原步长抽取](reflected-logarithmic-window.md)
