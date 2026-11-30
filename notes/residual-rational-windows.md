# 第 50.7 项 · 每个指定端点可移去哪些有理窗口

F 和 A 分别在光滑权和父题实际使用的尖截权上，估算了一批此前留在余弧中的窗口。A 的归约保留原端点与相位，因此对单个指定的合法点对也有效。题设允许 Dirichlet GRH。以下是两份纸笔推导的接口。[第 50.7 项](https://alingse.github.io/goldbach-subproblems/#task-50.7)

| 使用的权 | 移去的窗口 | 支付的误差 |
|---|---|---|
| F，光滑素数和 | $P<q\le\sqrt X/(\log X)^5$，每个既约中心取半宽 $(\log X)^4/X$。$P=X^\kappa$ 是文献主弧截点。 | 各窗扣均值后的残余平方总积分为 $O(X/(\log X)^4)$，交叉项连同模型按原端点计为 $O(X/(\log X)^{3/2}+X^{1+\epsilon}/P)$。 |
| A，原积分的尖截 von Mangoldt 和 | 令 $X=N+W$、$L=\log(2X)$、$Z=\lfloor\sqrt X/L^3\rfloor$。对 $q\le Z$ 的每个既约中心取半宽 $Z/(qX)$，其并集记为 $\mathcal M(Z)$。 | $\mathcal M(Z)$ 包含原主弧 $A_0$，新收进的区域 $\mathcal M(Z)\setminus A_0$ 的原双端有符号积分为 $O(X/L)$。 |

F 先按模数上的特征正交分解。GRH 下的显式公式与 Plancherel 估计给出非主特征在每个窗口中所需的均方控制，再将分母求和。模型平方的带符号项按每个原目标使用 Ramanujan 和的尾估计。[原光滑和及其均方估计背景](https://arxiv.org/html/2610.26756v1)

A 令 $h_q=Z/(qX)$，用等差数列素数的短区间方差和 Gallagher 的局部均方不等式，把每个分母的平方替换误差控制在 $O(qXh_q L^4)=O(ZL^4)$。模型的平方质量至多 $(X+1)\mu(q)^2/\varphi(q)$。逐分母用柯西不等式，再用 $\sum_{q\le Z}\varphi(q)^{-1/2}\ll\sqrt Z$，总替换费用为 $O(Z^2L^4+Z\sqrt X L^2)=O(X/L)$。原主弧边缘和模型的 Ramanujan 尾在同一预算内。此处所估的是新移走部分的带符号积分。[Prachar 方差估计及其范围，见 Goldston–Yıldırım 式 (1.1)–(1.4)](https://doi.org/10.4153/CJM-1998-031-9)

**交给 F 的剩余量。** 在 $\mathcal M(Z)$ 外，Dirichlet 逼近给每个频率一个既约 $a/q$，其中 $Z<q\le\lceil X/Z\rceil$。原证明只须在这个补集控制两端有符号净额。若直接估绝对四阶矩，未移走的较大分母仍能产生强峰。要接到 50.6，须在指定端点的真实相位下把互相抵消的项一起求和，或给出该点的独立真素数下界。[50.6 的逐点门槛](https://alingse.github.io/goldbach-subproblems/#task-50.6) · [51.5 的孤点障碍](https://alingse.github.io/goldbach-subproblems/#task-51.5)

J 进一步将剩余积分域扩到完整的高分母 Farey 单元。两种域只在较小分母窗口的边缘相差，沿用 A 的局部均方输入，真实尖截素数幂权在这些边缘的平方积分为 $O(X/L^2)$，两个原目标各自都可以支付。固定分母和偏移后，分子的模逆元只须在一个循环区间取值。203 组参数的 87,782 个端点和中点已用有理数复核。下一步检验保留实际逆元顺序后，单元之间是否能产生与指定目标相关的带符号节省。[整格归约与有理复算](farey-residual-cells.md)
