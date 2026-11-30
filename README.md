# Goldbach subproblems · 两个指定端点的素数配对

给定两个充分大的偶数 $N,N+W$，它们的有序素数配对合在一起有多重？这里的 $W$ 是满足 $2≤W$、$W^{12}≤N$ 的平方自由偶数，目标下界为同一个正常数乘 $N·g/φ(g)$，其中 $g=\gcd(N,W)$。题设允许 Dirichlet GRH，统一下界仍待证明。[冻结声明与官网裁决](https://www.goldbach.tech/?lang=zh&lemma=L-goldbach-cut-50a40513c436e24f66c452da#lemmas)

**[打开当前研究地图](https://alingse.github.io/goldbach-subproblems/) · [查看 51 个原题](https://alingse.github.io/goldbach-subproblems/#all-tasks) · [直达第 50 项及子编号](https://alingse.github.io/goldbach-subproblems/#task-50)**

[各人当前结果与下游](notes/lemma-inventory.md#team-update) · [50.7 指定端点可移走的窗口](notes/residual-rational-windows.md) · [51.4 固定间距的双低预算](notes/mod3-paired-deficits.md)

每个原题都有结论、证据与剩余工作。地图显示各命题如何衔接，细分编号沿用父题号。可以在线查阅、下载或重新生成 Mermaid 图。[命题树](https://alingse.github.io/goldbach-subproblems/#proof-tree) · [Mermaid 总览与分支图](notes/proof-tree-mermaid.md) · [完整图源](docs/proof-tree.mmd)

## 研究笔记与证明

| 问题 | 结论与材料 |
|---|---|
| 哪些成果值得单独成文？ | [两篇优先候选、文献对标及待审环节](notes/publication-candidates.md) |
| 平方起点附近能同时覆盖哪些步长？ | [平方下标的共同例外集与证明](notes/shifted-square-neighborhoods.md) |
| 目标不同的两个筛权能省多少余弧费用？ | [反射 Vaughan 筛权与 7.22624% 的计算](notes/reflected-vaughan-weight.md) |
| 哪些引理已被下游实际采用？ | [价值与用途对照](notes/lemma-inventory.md) · [逐项推导和复现命令](notes/two-endpoint-lemmas.md) |
| 自选双底费马检验能排除多少合数？ | [定理和证明](notes/adaptive-fermat-gaps.md) · [有限域引理](GoldbachSubproblems/FermatAlgebra.lean) · [公开讨论](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/6016#discussioncomment-20002774) |
| 短除数须看到哪里才能识别素数？ | [精确截点与四因子误差](notes/short-divisor-cutoff.md) · [Lean 证书](GoldbachSubproblems/FourAtomCutoff.lean) · [公开讨论](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/5206#discussioncomment-20002809) |

## Reproduce the Lean checks

Install [elan](https://github.com/leanprover/elan), then run the following commands. The project pins Lean 4.36.0 and Mathlib commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

```sh
git clone https://github.com/alingse/goldbach-subproblems.git
cd goldbach-subproblems
lake exe cache get
lake build
```

The two headline propositions are `GoldbachSubproblems.AdaptiveFermat.UniformSparsity` and `GoldbachSubproblems.ShortDivisors.SharpThreshold`. They specify the results proved in the notes. The Lean theorems cover the gap witnesses and local algebra for the first note, and the half-length obstruction and four-atom inequalities for the second. Each note links its supporting declarations. [Lean library entry point](GoldbachSubproblems.lean)

The project's motivating task asks for a lower bound on the sum of two prime-representation weights at fixed endpoints. That lower bound remains open. [Official task statement and status](https://www.goldbach.tech/api/task?lemma=L-goldbach-cut-50a40513c436e24f66c452da)
