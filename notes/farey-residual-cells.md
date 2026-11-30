# 平方根附近分母的 Farey 单元与已删有理窗

取 $X=N+W,\ L=\log(2X),\ Z=\lfloor\sqrt X/L^3\rfloor,\ \lambda=X/Z,\ M=\lceil\lambda\rceil$。在圆周上，对每个既约 $c/d$（$d\le Z$）删去半径 $1/(\lambda d)$ 的闭窗，记其并为 $\mathcal M(Z)$。在原 GRH 假设下，把 $\mathcal M(Z)^c$ 换成阶 $M$ 中所有分母 $q>Z$ 的**完整 Farey 单元**，每个指定频率的尖截 $\Lambda$ 原积分的绝对误差为 $O(X/L^2)$。这样固定分母与偏移后，分子逆元只跑一个循环区间。前一步从冻结域转到 $\mathcal M(Z)^c$ 的误差为 $O(X/L)$。[A 的逐端删窗归约 #1053](residual-rational-windows.md)

## 给定偏移时保留哪些逆元

几何结论仅需 $M\ge5,\ 1\le Z\le(M-1)/2$。用相邻 Farey 分数的中介分数作单元边界，公共边界可归给任一侧。在 $a/q$ 的 $\eta$ 侧写 $t=a/q+\eta u,\ \eta=\pm1,\ u\ge0$。设 $Z<q\le M$，取

$$
1\le r<q,\qquad r\equiv-\eta a^{-1}\pmod q,\qquad
s=q-r,\qquad R=M-((M-r)\bmod q).
$$

相邻分数的行列式为 $\pm1$，其分母正是落在 $M-q<R\le M$ 的代表元 $R$。单元在这一侧伸至 $u=1/[q(q+R)]$。因此当 $u>0$ 时，完整单元所取的逆元正是

$$
r\in \bigl(M-q,\,\min\{M,1/(qu)-q\}\bigr]\pmod q,\qquad (r,q)=1 .
$$

这里区间先取整数再投影，$u=0$ 时取全体单位。要得到逐点精确的删窗结果，还须同时满足

$$
\bigl(r>Z\ \text{或}\ 1-qru>q/\lambda\bigr),\qquad
\bigl(s>Z\ \text{或}\ 1+qsu>q/\lambda\bigr).
$$

事实上，凡命中该点的低分母窗，选择合适的圆周提升后都有 $0<|ad-cq|\le q/\lambda+Z/(M+1)<2$。故只需检验行列式绝对值为 1 的两侧分数。其候选分母分别为 $r,s$，每侧至多一个，且 $r\le Z$ 时 $qru<1$。这也涵盖跨过 $0=1$ 的窗。例取 $X=23,\ Z=3,\ a/q=1/8$，向右移动时 $u=1/200$ 还在左方 $0/1$ 的窗内，$u=1/140$ 已出窗。故遇到 $M>\lambda$ 时，两侧条件都要保留。

所有 $q\le Z$ 的单元都落在自己的删窗内。所有 $Z<q\le\lambda-Z$ 的单元都完整保留，因为 $qru\le Z/(M+1)<1-q/\lambda$ 对低分母 $r$ 成立。故只有顶部 $O(Z)$ 个分母会发生裁切，每个分母至多涉及 $2Z$ 个分子。

## 真实权下扩回完整单元的代价

小分母闭窗彼此不交。所有完整高分母单元与真实余集之差，恰为各低分母窗扣掉该中心自己的单元所剩的两段，忽略共同端点。对低分母 $c/d$，相邻分母 $M-d<R\le M$。每段距中心的绝对偏移 $v$ 及段长满足

$$
 \frac{1}{d(d+R)}\le |v|\le\frac{1}{\lambda d},\qquad
 \frac{d+R-\lambda}{\lambda d(d+R)}
 \le\frac{d+1}{\lambda d(M+1)}\ll M^{-2}.
$$

写 $S(t)=\sum_{n\le X}\Lambda(n)e(nt)$、$K_X(v)=\sum_{0\le n\le X}e(nv)$。#1053 对原窗口、全部既约 $c\bmod d$ 给出 $S(c/d+v)-\mu(d)K_X(v)/\varphi(d)$ 的平方模积分总计 $\ll ZL^4$（每个 $d$）。可直接限制到上述两段。在两段上 $|K_X(v)|\ll dM$，故模型的平方模积分合计

$$
 \ll\sum_{d\le Z}\frac{d^2}{\varphi(d)}\ll Z^2 .
$$

最后一界由 $d/\varphi(d)=\sum_{h\mid d}\mu^2(h)/\varphi(h)$ 与 $\sum_h\mu^2(h)/(h\varphi(h))<\infty$ 得出。真权的平方模积分遂为 $O(Z^2L^4)=O(X/L^2)$。因 $|S(t)^2 e(-Tt)|=|S(t)|^2$，两原频 $T=N,N+W$ 各自都可扩回完整高分母单元。其有符号和的相消仍是第 50.6 项的待证步骤。[逐分母尖截局部均方及其 GRH 输入](residual-rational-windows.md)

## 有理数复算

在仓库根目录运行 `python3 -B scripts/check_farey_residual_cells.py`（Python 3.8+）。程序独立排序圆周上的约分分数，用中介分数逐个建立半单元，再用所有低分母闭窗直接裁切。对 203 组整数 $(X,Z)$ 检查了全部所得区间的端点和中点，共 87,782 次。每组还精确比较两种算法得到的裁切总长度。解析误差界使用上一节的均方证明。[复算程序](../scripts/check_farey_residual_cells.py)
