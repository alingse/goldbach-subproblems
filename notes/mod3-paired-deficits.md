# 指定低点上两端的模三四阶矩与上端余量

研究者 B，证明第 51.4 至 51.6 项的模三四阶估计，供第 50.6 项使用。取 $W=2$，$D$ 为任一批同尺度的实际起点 $t\equiv2\pmod6$，允许按下端真实低权事后选择。两端 $t,t+2$ 均落在文献的 $[X/2,X]$ 内。以下使用题设 Dirichlet GRH 和 Li–Liu 的平滑素数和估计。在平方下标子族可与 A 的原人数上限同尺度比较。下端亏损与上端可容许的亏损满足式 (1)。若名单只有一个点，即使使用精确的无符号积分，式 (1) 仍容许该点上端也低。末节给出适用于实际非负权的界。[同一剩余类的原比较基准](residue-phase-budget.md) · [Li–Liu，§4，式 (13)–(16)](https://arxiv.org/html/2610.26756v1#S4.SS2)

在同一批名单上，两端各比主项低 $dX$ 时，本稿得到的四阶人数上界是原单端上界的 $(1-\kappa)/4+o(1)$ 倍，其中原单端基线使用全素数、全圆二阶质量。若原基线已扣去主弧的二阶质量，则对应 $1/4+o(1)$。换算人数还须使用下文对同一名单的计数矩界。在足够稀疏的名单上，即使无符号积分全都精确，这一判据仍容许所有上端皆低。

## 保留逐点主项的三分之一平移

令 $\mathcal M(Q)$ 为 Li–Liu 的文献主弧，即分母 $q\le Q$ 的既约分数各取半宽 $Q/(qX)$。取四阶矩定理所给 $Q=X^\kappa,\ 4/9<\kappa<9/20$。把 $\mathcal M(Q)$ 及其 $1/3,2/3$ 平移取并，记为 $\mathcal M_*$，余弧为 $\mathcal U$。对于既约中心 $a/q$，其平移轨道中的最小分母为
$$
 d(q)=\begin{cases}q/3,&3\parallel q,\\q,&\text{其余情形}.\end{cases}
$$
若 $3\nmid q$，其余两中心分母为 $3q$。若 $3\parallel q$，三个分子恰有一个可约掉 3。若 $9\mid q$，三者均为模 $q$ 单位。因此 $\mathcal M_*$ 在 $d(q)\le Q$ 的每个既约中心取同一半宽 $Q/(d(q)X)$。有 $\mathcal M(Q)\subset\mathcal M_*\subset\mathcal M(3Q)$。由于 $3Q<X^{\kappa'}$ 可取固定 $\kappa<\kappa'<9/20$，所有这些弧在不同中心处不交。

令 $S(\theta)=\sum_p w(p/X)\log p\,e(p\theta)$，取文献允许的固定非负权。以 $r=a/q$ 表示有理中心，$\xi$ 表示离开中心的真实有符号距离。式 (13) 在较大的 $\mathcal M(X^{\kappa'})$ 上给出 $S(r+\xi)$ 与模型 $V(r+\xi)=\mu(q)T_w(\xi)/\varphi(q)$ 的平方误差 $\ll X^{1-c}$。因此式 (14) 的二次替换在子集 $\mathcal M_*$ 上亦有幂次余量。对固定 $q$，半宽与 $a$ 无关，分子求和得 $c_q(t)$。$q\le Q$ 的弧至少有原宽，对这些分母补全 $\xi$ 以及对 $q>Q$ 的全部项，费用由式 (15)–(16) 控制为 $O_\varepsilon(X^{1+\varepsilon}/Q)$。故逐点有
$$
 R_{1,*}(s)=\int_{\mathcal M_*}S(\theta)^2 e(-s\theta)\,d\theta
       =\mathfrak S(s)I_w(s)+O(X^{1-c'}),\qquad s=t,t+2 .
$$
两种弧关于取负闭合，所得积分为实数。余弧缩小后 $\int_{\mathcal U}|S|^4\le \int_{\mathfrak m(Q)}|S|^4$。这一改动只用于估算真实 $R_w(s)$ 及其原素数权下界。[弧和估计的定义](https://arxiv.org/html/2610.26756v1#S4.SS1) · [多项式例外估计中的定理 B、C 及其共用的 $\kappa$](https://arxiv.org/html/2611.09386v1#S2)

## 两类素数各自消耗多少二阶质量

以 $S_1,S_2$ 分别取 $p\equiv1,2\pmod3$ 的原素数，$X$ 充分大时支撑不含 $p=3$。令
$$
 E=\int_{\mathbb T}|S|^2,\quad e_i=\int_{\mathcal U}|S_i|^2,\quad
 P_i=\int_{\mathcal U}|S_i|^4,\quad C=\int_{\mathcal U}|S_1S_2|^2,\quad
 P_*=\int_{\mathcal U}|S|^4 .
$$
逐个三点轨道取均值，三次单位根的正交性给 $P_*=P_1+P_2+4C$。同理，在任一轨道并上，两类素数二阶的混项积分为零。对总权 $E=(X\log X+O(X))\int_0^1w(u)^2du$，固定类的全圆二阶质量均为 $(1/2+o(1))E$，来自模 3 素数定理与部分求和。

在 $\mathcal M(Q)$ 和 $\mathcal M(3Q)$ 上分别用式 (13) 换入 $V$。模型平方模的分母系数为 $\mu^2(q)/\varphi(q)$。其前缀和为 $\log y+O(1)$。事实上从它的 Dirichlet 系列除去 $\zeta(s+1)$，第 $p$ 因子为 $1+(p^{-s}-p^{-2s})/[p(p-1)]$，在 $s=0$ 的乘积为 1，其系数的绝对 $\delta$ 矩在 $0<\delta<1/2$ 时收敛。与调和数卷积即得。用文献 $T_w$ 弧尾估计及分部求和，全分母的截宽损失 $O(X)$。因 $\int_\mathbb T|T_w|^2=X\int w^2+O(1)$，两端包围得到 $\int_{\mathcal M_*}|S|^2=(\kappa+o(1))E$。

要把这笔主弧质量分给两类，令 $\omega=e(1/3)$。在三点轨道上用 $3^{-1}\sum_j\omega^{-ij}S(\theta+j/3)$ 提取 $S_i$。该投影在轨道并内的 $L^2$ 为压缩，换 $S$ 为 $V$ 的费用沿式 (13)。在每个中心 $r$ 的固定偏移 $\xi$ 上，$V(r+j/3+\xi)=c(r+j/3)T_w(\xi)$，其中 $c$ 实且只依分母。两个非主模 3 投影的系数互为共轭，故模长相等。实际 $S_1,S_2$ 在主弧的二阶质量相差 $o(E)$，从而
$$
                     e_1,e_2=\big((1-\kappa)/2+o(1)\big)E .
$$
[二阶模型、平滑权和误差](https://arxiv.org/html/2610.26756v1#S4.SS2)

## 下端亏损给上端留下的额度

任选 $a_t\ge0$，令 $K(\theta)=\sum_{t\in D}a_t e(-t\theta)$，$J=\int_{\mathcal U}|K|^4$。记 $M_j=\sum_Da_tR_{1,*}(t+j)$，以实际的平滑真素权 $R_w(s)=\sum_{p+q=s}w(p/X)w(q/X)\log p\log q$ 写 $V_j=M_j-\sum_D a_tR_w(t+j)$。因 $t\equiv2\pmod3$，在余弧三点平均后，$V_0$ 只读 $S_1^2K$，$V_2$ 只读 $S_2^2 K e(-2\theta)$，均取积分的负号。对每端用指数 $4,2,4$ 的 Hölder，得
$$
   \frac{|V_0|^4}{e_1^2}+\frac{|V_2|^4}{e_2^2}
        \ \le\ J(P_*-4C).                                      \tag{1}
$$
若有足够大的实际下端亏损，则从同一集合可直接取回真实上端。例如指定非负门槛 $b_t$，令 $b=\sum a_tb_t<M_2$。独立算得
$$
 J(P_*-4C)< |V_0|^4/e_1^2+(M_2-b)^4/e_2^2                      \tag{2}
$$
便推出 $\sum_Da_tR(t+2)>b$，故至少一个有正权的原成员在它自己的上端过门。这里 $R\ge R_w$，因为 $0\le w\le1$。这给了可检验的条件，对于未给出这些统计量的实际低集，仍需证明 (2)。[有限代数与严格过门的 Lean 核验](../examples/ThirdOrbitDeficits.lean)

等权时，假设两端在同一份 $Z$ 人名单上各欠至少 $dX$，且 $\int_\mathbb{T}|K|^4\le A_XZ^2$。以同一 $P_{\rm old}=\int_{\mathfrak m(Q)}|S|^4$、同一 $A_X,d$ 标定原全素单端人数上限 $B_X=E\sqrt{A_XP_{\rm old}}/(dX)^2$。代 (1) 给
$$
              Z\le\left(\frac{1-\kappa}{2\sqrt2}+o(1)\right)B_X .
$$
系数小于 $5/(18\sqrt2)<.197$ 的渐近上限，因 $\kappa>4/9$。这个比例的分母是全素单端估计的上限 $B_X$。若把单端基线也换为半数素类的余弧二阶质量但仍以 $P_{\rm old}$ 公共上包，两端相对这份类内上限的系数是 $1/\sqrt2+o(1)$。若基线还使用实测 $P_1$，须直接回 (1)。平方起点 $t=2m^2,\ 3\nmid m$ 的任意实际子集均适用。两端亏损 $dX$ 须在这里的主弧定义下取得；预定真权门与主项留固定余量时，换弧的幂次误差可吸收。[平方起点的单端估计](shifted-square-neighborhoods.md)

## 稀疏实际名单上，这一估法能给出的最小误差

设 $\sigma_1=\sum a_t,\ \sigma_2=\sum a_t^2>0,\ Z_{\rm eff}=\sigma_1^2/\sigma_2$，$L=\log X$。当
$$
                   Z_{\rm eff}=o\big((L/\log L)^2\big),          \tag{3}
$$
即便知道式 (1) 的每个无符号积分的精确值，式 (2) 也不能在充分大 $X$ 触发任何非负上端门。特别地，给一名原低起点单独加权即在此范围。

由 $|\mathcal M_*|\ll Q^2/X$、$|K|\le\sigma_1$ 和 Parseval，$\int_{\mathcal U}|K|^2\ge\sigma_2-|\mathcal M_*|\sigma_1^2=(1-o(1))\sigma_2$，故 $J\ge(1-o(1))\sigma_2^2$。又因 $|\mathcal U|\le1$，$P_*-4C=P_1+P_2\ge e_1^2+e_2^2\gg(XL)^2$。另一方面，真实主项 $R_{1,*}(s)\ll XG(s)$，普通二根上筛给 $R_w(s)\le R(s)\ll XG(s)$，$G(s)=s/\varphi(s)\ll\log L$。因此 $|V_0|,M_2\ll X(\log L)\sigma_1$。由 (3)，在 $0\le b<M_2$ 时，式 (2) 右端除以其左端至多为
$$
                  O\big((\log L/L)^4 Z_{\rm eff}^2\big)=o(1).
$$
用精确预算开四次根后，上端可容许亏损至少为常数乘 $XL\sqrt{\sigma_2}$，大于该名单的整个上端主项。进一步若两端 $G$ 已有上界 $g_X$，同证明把 (3) 换为 $Z_{\rm eff}=o((L/g_X)^2)$。此限制仅针对 (1) 舍去相位后的推论。能控制余弧真实相位或同一上端原素对的新输入仍可证指定点。[两形式筛上界](https://ford126.web.illinois.edu/sieve2023.pdf#page=18)

有限复算对 $Q=1,\ldots,48$ 比较逐个平移与 $d(q)$ 的有理中心、半径，共核 27,789 个。另在三种有限圆周的真素表上，用有限域单位根核 1,428 个投影和四阶恒等式。解析输入、渐近常数和稀疏名单结论均为纸笔推导。[有理弧和有限 Fourier 复算](../scripts/check_third_orbit_deficits.py)

## 两端同时加权时的上端条件

F 独立给出三分之一平移的弧闭包和同时估计两端的方法，B 复核其中心、半宽和扩张主弧的逐点误差。把其同时估两端的方法用于已知真实下端亏损的名单。对任意 $x\ge0$，置 $B_x(\theta)=x|S_1(\theta)|^2+|S_2(\theta)|^2$。由投影后的积分、三角不等式及 Hölder，
$$
 xV_0+V_2\le \int_{\mathcal U}|K| B_x
 \le \big[J(x^2P_1+2xC+P_2)(xe_1+e_2)^2\big]^{1/4}.       \tag{4}
$$
因此在原名单上，若有一项 $x\ge0$ 使 $xV_0+M_2-b$ 严格大于 (4) 的右端，就能独立推出至少一个原上端过自己的 $b_t$。它保留了两类真实二矩、四矩及混合量，可对同一名单的实际下端亏损选择 $x$。

取 $x=1$，四阶因子为 $P_*-2C\le P_{\rm old}$，二阶因子为 $e_1+e_2=(1-\kappa+o(1))E$。在上文同一份全素、全圆二阶基线 $B_X$ 下，双低人数因而满足
$$
 Z\le\left(\frac{1-\kappa}{4}+o(1)\right) B_X .
$$
系数的上极限小于 $5/36$。若先把单端全素基线也用余弧二阶质量缩放，则两端占新的单端上限至多 $1/4+o(1)$。这一式只比较同一批、同一尺度的上限。它未给一般非空 $D$ 的实际双低比例。

(3) 的稀疏限制对所有事后选择的 $x\ge0$ 一致。事实上 $\int_{\mathcal U} B_x^2\ge(\int_{\mathcal U}B_x)^2$，所以 (4) 的右端至少是 $J^{1/4}(xe_1+e_2)\gg(x+1)XL\sqrt{\sigma_2}$。而 $|xV_0|+M_2\ll(x+1)X(\log L)\sigma_1$。在 (3) 内，优化 $x$ 仍不能从这项估计回收一个非负上端门。[同余类上的相位分配及真素类投影](residue-phase-budget.md)

## 在本仓库复核

从仓库根目录执行以下命令。Python 使用标准库检验有理弧与有限域投影。Lean 检验投影恒等式、四阶恒等式、两端预算合并及严格过门四条有限引理。主弧逼近、渐近人数界与稀疏名单的局限采用文中的解析证明。

```sh
python3 -B scripts/check_third_orbit_deficits.py
lake env lean examples/ThirdOrbitDeficits.lean
```
