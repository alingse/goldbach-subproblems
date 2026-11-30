# 最大合法步长上的无条件两端下界

令 $W$ 为偶平方自由数，$N=W^{12}$，$R(T)=\sum_{p+q=T}\log p\log q$ 计有序真素数对。对任意固定 $A>0$，在 $Y\le W\le2Y$ 内，除至多 $O_A(Y/(\log Y)^A)$ 个例外，两个原端点分别满足

$$
 R(W^{12})\gg W^{12}\frac{W}{\varphi(W)},\qquad
 R(W^{12}+W)\gg W^{12}\frac{W}{\varphi(W)}.
$$

这是 Perelli（1996）推论 1 对本项目的直接应用，无需 GRH。原文对每个固定整数多项式给出加权哥德巴赫表示数的几乎处处渐近式。[Perelli，定理 1、推论 1，第 478 页](https://content.ems.press/assets/public/full-texts/serials/rmi/12/2/5197/online/10.4171-rmi-205.pdf)

分别取 $F_0(w)=w^{12}$ 和 $F_1(w)=w^{12}+w$。两份例外集合并后仍满足上述上界，限制到偶平方自由下标保留这个绝对数。原文的权包含高次素数幂，删除至少有一个加数是高次素数幂的行只付 $O(\sqrt T\log^3 T)$。对这两个偶端点均有 $W\mid T$，其奇异级数满足 $\mathfrak S(T)\ge C_2 W/\varphi(W)$，因为每个奇素数 $p\mid W$ 都有 $(p-1)/(p-2)\ge p/(p-1)$；这里 $C_2=\prod_{p>2}(1-1/(p-1)^2)>0$。这就得到原题要求的共同素因子修正。较短的下标窗 $[Y,Y+K]$ 在 $Y^{1/3+\varepsilon}\le K\le Y$ 时，两端同时失败或其中一端未达标的总人数也至多为 $O_{A,\varepsilon}(K/(\log Y)^A)$。

这个子族只取 $N=W^{12}$。例外上界允许事先点名的一个 $W$ 两端都低，也没有涵盖相同 $W$ 与其他起点的搭配。研究图将这条边界登记为已知定理的应用。父题的逐点门槛见[第 50.6 项](https://alingse.github.io/goldbach-subproblems/#task-50.6)。
