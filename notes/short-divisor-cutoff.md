# How short can a divisor sum be and still detect a prime?

Suppose a squarefree integer $m$ has at most $k$ prime factors. A sieve weight may inspect the factors of a divisor $d\mid m$ whenever $d\le m^\theta$, and then add the resulting values over those divisors. How far must this sum extend to distinguish one prime factor from two or more? On the continuous model of factor sizes, the exact cutoff is $1-1/k$. For $k=4$ there is also a sharp answer for the error forced by moving just below the cutoff.

## The model and the threshold

Write $v_i=\log p_i/\log m$ for the exponent of each prime factor. Work on all lists of positive real numbers $v=(v_1,\ldots,v_s)$ with $\sum_i v_i=1$ and $1\le s\le k$. A single symmetric kernel $K$ assigns a real weight to the multiset of selected exponents. It can use their multiplicities and deduce the remaining total $1-\sum_{i\in S}v_i$. Its response is

$$
F_{K,\theta}(v)=\sum_{\substack{S\subseteq\{1,\ldots,s\}\\ \sum_{i\in S}v_i\le\theta}}K((v_i)_{i\in S}).
$$

The empty subset is allowed when its mass fits. Subsets are subsets of labels, so ties in the exponents retain their multiplicities. The same kernel must work on every input.

**Theorem.** Fix an integer $k\ge2$. A kernel with $F_{K,\theta}(v)=\mathbf1_{s=1}$ everywhere exists exactly when $\theta\ge1-1/k$.

**Necessity.** Suppose $\theta<1-1/k$. Choose $k$ positive labelled atoms of total mass 1, all close enough to $1/k$ that each has mass less than $1-\theta$. For every permutation $\sigma$ of the atoms, merge the atoms in each cycle into one block. Evaluate the response on the resulting block masses $v(\sigma)$ and sum with coefficient $\operatorname{sgn}(\sigma)$.

Expand the sum and fix the selected cycles, including their cyclic orders. An admissible selection leaves at least two atoms outside it. Indeed, selecting everything uses mass 1, and omitting a single atom uses more than $\theta$. On the remaining labels, composition with a transposition pairs up the completions with opposite signs. Their selected blocks and kernel values agree. Consequently

$$
\sum_{\sigma\in S_k}\operatorname{sgn}(\sigma)F_{K,\theta}(v(\sigma))=0.
$$

The desired indicator is 1 exactly on the $(k-1)!$ one-cycle permutations, all with sign $(-1)^{k-1}$. Its signed sum is nonzero.

**Sufficiency at the boundary.** Put $\theta_0=1-1/k$ and $K(\varnothing)=1$. Define $K$ by increasing sublist length. For a nonempty selected list $u$ of length $j\le k-1$, put $r=1-\sum u$. Assign weight 0 if $\sum u>\theta_0$ or $r<\max u$. Otherwise form $w=(u,r)$ and let $A$ be the sum of the already defined weights over labelled subsets of $w$ of size less than $j$ and mass at most $\theta_0$. If $r$ has multiplicity $h$ in $w$, set $K(u)=-A/h$. Set every other weight to zero.

For an input of length $2\le s\le k$, a subset of size $s-1$ can contribute only when it omits a largest block. That block has mass at least $1/s\ge1/k$, so every such subset fits. The $h$ ways to omit a largest block give the same selected multiset and cancel the shorter terms exactly. The full set has mass 1 and exceeds $\theta_0$. An input of length one gives only the empty contribution, equal to 1. The same kernel works for any larger cutoff since the construction sets the additional weights to zero.

This construction applies to the normalized logarithms of actual squarefree integers. The impossibility proof quantifies over the whole real simplex. Inferring the same obstruction for a kernel defined only on actual integers requires an additional hypothesis, for example continuity at the finitely many configurations used in the signed test.

## Four factors just below the cutoff

Take $\theta=3/4-\varepsilon$ with $0<\varepsilon<1/100$ and normalize the response on a prime to 1. Choose four nearly equal atoms as in the necessity proof. Let $F_{31},F_{22},F_{211},F_{1111}$ denote the average responses over permutations with the indicated cycle lengths. For instance, $211$ merges one pair and leaves two singletons. Counting permutations by cycle type gives

$$
8F_{31}+3F_{22}+F_{1111}-6F_{211}=6.
$$

For a pointwise lower bound on the indicator, the first three averages are nonpositive. Thus some three-factor input incurs an underestimate of at least **1**. For a pointwise upper bound, $F_{211}\ge0$ and the twelve positive terms must together reach at least 6. Some composite input incurs an overestimate of at least **1/2**.

Both bounds are attainable. Put $\tau=1/4+\varepsilon$. Give a partition of the factor labels into $j$ blocks weight $(-1)^{j-1}(j-1)!$. The sum over all partitions is $\mathbf1_{s=1}$, as follows by taking coefficients in $\log(1+(e^x-1))=x$. Keep only partitions whose largest block has mass at least $\tau$ and call their sum $V$. To read a retained partition with a short divisor, omit one largest block. Partition the selected factors, reconstruct the omitted block's mass from their sum, and divide by the number of tied largest blocks. This counts each retained partition once. The only partition that can be lost consists of four singleton blocks all below $\tau$, with weight $-6$.

Mark a factor pair $(a,b)$ when $a,b<\tau$ and $a+b>1-2\tau$, and let $P$ be the number of marks. Each mark is visible because $2\tau<\theta$. For a four-factor input with largest factor at least $\tau$, its mark count can also be reconstructed by selecting three factors and omitting a largest one, with the same tie convention. Denote this correction by $J$ and give it value zero otherwise. This correction is available to a short-divisor sum because a selected triple with positive remaining mass certifies that there is exactly one further factor.

The lower weight $L=V-P+J$ has the following values.

| Input | Value of $L$ |
|---|---:|
| One factor | 1 |
| Three factors containing a marked pair | −1 |
| Every other input with at most four factors | 0 |

Indeed, for a four-factor input with every factor below $\tau$, all six pairs are marked and cancel the extra 6 in $V$. In the other four-factor case, $J$ restores $P$. A two-factor input has no mark, and a three-factor input has at most one because $3\tau<1$. This proves optimality of the lower error 1. The weight $(1+L)/2$ attains the upper error $1/2$.

## Lean coverage and relevance to Goldbach

The Lean source defines the exact real-simplex model, including its label multiplicities and the quantifier over a common kernel. The model also gives a machine-checked obstruction below one half for every $k\ge2$. Whenever the cutoff is strictly below one half, a unit mass and two half-masses expose the same selected sublists. The Lean certificate for four atoms verifies the signed identity for the expanded kernel coefficients and the two resulting error lower bounds. The general threshold, the cycle argument and the construction attaining the minimax bounds are proved on paper above. In the accompanying exact enumeration for $k=7$, 16,455 rational simplex vectors passed the reconstruction test and all 1,842 visible coefficients in the signed obstruction cancelled. The original discussion includes the code and the tested domains. [Model and threshold statement](../GoldbachSubproblems/ShortDivisors.lean) · [Four-atom Lean certificate](../GoldbachSubproblems/FourAtomCutoff.lean) · [Original discussion and enumeration](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/5206#discussioncomment-20002809)

Project session F developed the threshold and the minimax construction from session B's short-divisor approach to a Goldbach complement. Applying the result at an actual even endpoint still requires an arithmetic estimate for the number of representations in the affected factor ranges. Ford and Maynard also organize factor exponents by sums of parts of a partition, in their study of prime-producing sieves with Type I and Type II data. Establishing the precise relationship to that literature is a question for further review. [Ford and Maynard, *On the theory of prime-producing sieves*](https://arxiv.org/abs/2407.14368)
