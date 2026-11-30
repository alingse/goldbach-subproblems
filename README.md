# Goldbach subproblems

Two research notes grew out of a question about Goldbach representations at a prescribed pair of even integers. Can two freely chosen Fermat tests screen out almost all composites? How much of a squarefree integer's factorization must a divisor sum see to recognize a prime? Each note states its own mathematical problem, gives a proof, and identifies the parts checked by Lean.

| Research note | What it establishes | Lean sources | Discussion |
|---|---|---|---|
| [Two Fermat congruences with a freely chosen base](notes/adaptive-fermat-gaps.md) | A uniform exceptional-set bound for gaps of at least 3, even when the base depends on the composite. | [Statement and gap witnesses](GoldbachSubproblems/AdaptiveFermat.lean) · [Finite-field and resultant lemmas](GoldbachSubproblems/FermatAlgebra.lean) · [A split-factor example](GoldbachSubproblems/FermatSplitExample.lean) | [#6016](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/6016#discussioncomment-20002774) |
| [How short can a divisor sum be and still detect a prime?](notes/short-divisor-cutoff.md) | The exact cutoff $1-1/k$ on the exponent simplex, and sharp one-sided errors for four factors just below the cutoff. | [Model and half-length obstruction](GoldbachSubproblems/ShortDivisors.lean) · [Four-atom certificate](GoldbachSubproblems/FourAtomCutoff.lean) | [#5206](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/5206#discussioncomment-20002809) |

## Research Map

[引理价值与下游用途表](notes/lemma-inventory.md) · [Mermaid 总览与四张分支图](notes/proof-tree-mermaid.md) · [完整图源](docs/proof-tree.mmd)

The [two-endpoint results and their uses (中文)](notes/two-endpoint-lemmas.md) trace the proof dependencies from positive-density coverage to the remaining pointwise estimates. The [reflected Vaughan weight](notes/reflected-vaughan-weight.md) has a separate derivation and exact checks.

Open the [interactive proof tree](https://alingse.github.io/goldbach-subproblems/#proof-tree) to select a proposition, follow its dependencies, or filter for unfinished work.

The original interactive map follows the proposed routes to the two-endpoint Goldbach bound. Select a node to inspect its mathematical role, or open the team view to explore the project discussions. This Chinese-language map is the first published version, archived on 29 November 2026. [Open the Research Map](https://alingse.github.io/goldbach-subproblems/) · [Standalone HTML](docs/index.html) · [Original publication](https://github.com/alingse/alingse.github.io/blob/bdb94c30f1c088cab00aad247408a75c347c8ee3/goldbach/research-map.html)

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
