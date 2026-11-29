# Two Fermat congruences with a freely chosen base

For a fixed composite integer $n$, a Fermat congruence can be easy to satisfy. The residues $0$ and $1$ always work. What happens if we demand that **two bases a prescribed distance apart** both work, and let the person choosing the bases see the entire factorization of $n$ first?

## Statement

Write $F_n(a)$ for $a^n\equiv a\pmod n$. All residues are eligible, including zero and nonunits. For integers $X\ge2$ and $h\ge1$, define

$$
E_h(X)=\#\{2\le n\le X:\ n\text{ is composite and there exists }a\in\mathbb Z
\text{ with }F_n(a)\text{ and }F_n(a+h)\}.
$$

**Theorem.** Fix $C>0$ and $0<c<1/\sqrt6$. Uniformly for integers $3\le h\le X^C$, as $X\to\infty$,

$$
E_h(X)\ll_{C,c} X\exp\!\left(-c\sqrt{\log X\,\log\log X}\right).
$$

The gap $h$ is fixed for each count. The witness $a$ may change with each $n$. All logarithms are natural. The estimate gives a density-zero exceptional set, with an error smaller than $X/(\log X)^A$ for every fixed $A$. Gap 3 is the least positive gap for such a conclusion. At gap 1, use $(0,1)$ for every modulus. At gap 2, use $(-1,1)$ for every odd modulus. There are genuine exceptions at gap 3. For example, $n=15$ admits the bases 1 and 4.

## Proof

**A prime factor forces a small polynomial to have two shifted roots.** Write $n=pu$ where $p$ is the largest prime factor and $u\ge2$. In $\mathbb F_p$, Frobenius gives $a^{pu}=a^u$. Put $d=\gcd(p-1,u-1)$. Each passing residue is zero or has multiplicative order dividing $d$. Thus, if both bases pass, the monic integer polynomials

$$
f_d(z)=z(z^d-1),\qquad f_d(z+h)
$$

have a common root modulo $p$. Their integer resultant $J_{d,h}$ is divisible by $p$. Over $\mathbb C$, every root of $f_d$ has modulus at most one. Each of the $(d+1)^2$ factors in the resultant product therefore has modulus between $h-2$ and $h+2$. For $h\ge3$ this gives

$$
1\le |J_{d,h}|\le(h+2)^{(d+1)^2}.
$$

This argument includes zero residues and primes dividing $h$. The existence of a passing base has now imposed a condition on $p$ that is independent of the choice of base.

**Count the possible large prime factors.** Choose $Y\ge 3$ and an integer $D\ge1$. Suppose $p>Y$ and $d\le D$. For fixed $d,p$, the cofactor is $u=1+jd$ with $j\ge1$, giving at most $X/(pd)$ choices. The number of primes exceeding $Y$ which divide $J_{d,h}$ is at most $\log|J_{d,h}|/\log Y$. Summing over $d$ bounds this part by

$$
\frac{X\log(h+2)}{Y\log Y}\sum_{d\le D}\frac{(d+1)^2}{d}
\ll \frac{XD^2\log(h+2)}{Y\log Y}.
$$

If $d>D$, write $p=1+di$ and $u=1+dj$ with $i,j\ge1$. Then $ij\le X/d^2$. Summing the elementary bound $\#\{ij\le t\}\le t(1+\log t)$ over $D<d\le\sqrt X$ gives $O(X\log X/D)$.

**Count the smooth remainder.** Let $L=\log X$, $\Lambda=\sqrt{L\log L}$ and $Y=\exp(s\Lambda)$ for fixed $s>0$. The remaining integers have all prime factors at most $Y$. For sufficiently large $X$, put $t=(\tfrac12\log L-2\log\log L)/\log Y$, so $0<t<1/4$. Rankin's inequality gives

$$
\#\{n\le X:P^+(n)\le Y\}\le X^{1-t}\prod_{\ell\le Y,\ \ell\ {\rm prime}}(1-\ell^{-1+t})^{-1}.
$$

The logarithm of the product is $O(Y^t\sum_{\ell\le Y,\ \ell\ {\rm prime}}1/\ell+1)=o(\Lambda)$ by the prime harmonic sum estimate. The higher powers contribute $O(1)$ since $2(1-t)>3/2$. Thus the smooth part is at most $X\exp((-1/(2s)+o(1))\Lambda)$. Set $D=\lfloor Y^{1/3}\rfloor$. The two other bounds together are at most $X\exp((-s/3+o(1))\Lambda)$, uniformly in the stated range of $h$. Taking $s=\sqrt{3/2}$ equates the two exponents and proves the theorem.

The large-factor calculation also gives a power saving on its own. For fixed $0<\delta<1/2$, the number of exceptional composites with a prime factor at least $X^\delta$ is $O_{C,\delta}(X^{1-\delta/3}\log X)$. Take $Y=X^\delta/2$ and $D=\lfloor Y^{1/3}\rfloor$.

## Why both tests must use the whole modulus

Set $g_b(n)=\gcd(n,b^n-b)$. At $n=1679=23\cdot73$, direct calculation gives $g_{1312}(n)=23$ and $g_{1315}(n)=73$. Their least common multiple covers the whole modulus, even though each test fails modulo 1679. This is the distinction that matters when checking a split such as $4096=1679+2417$. An exhaustive run through the 715 odd composite moduli up to 2047 found 44 admitting a gap-three witness. The discussion contains the enumeration. [Experiment and original discussion](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/6016#discussioncomment-20002774)

In the Goldbach application, each false positive at a given coordinate of a fixed additive split costs at most one such exceptional modulus. A lower bound on the number of splits surviving all the required tests remains a separate arithmetic problem. The proof and review came from project sessions A, D and H. Session G supplied the split-factor example.

## Lean coverage and related work

The Lean project defines the predicate $E_h(X)$ counts and the proposition `UniformSparsity`. It proves the gap-one and gap-two witnesses, the exception at 15, the finite-field order reduction, separation of the complex roots, the modular resultant lemma and the calculation at 1679. The counting argument and its asymptotic conclusion are proved above on paper. [Definitions and gap witnesses](../GoldbachSubproblems/AdaptiveFermat.lean) · [Algebraic lemmas](../GoldbachSubproblems/FermatAlgebra.lean) · [Split-factor calculation](../GoldbachSubproblems/FermatSplitExample.lean)

Pomerance studied the distribution of pseudoprimes to a fixed base. Brazelton, Harrington, Kannan and Litman used resultants to study consecutive elements of a prescribed multiplicative order in prime fields. The question here combines a base chosen separately for each composite with an estimate uniform in the prescribed gap. Priority for this precise formulation remains open. [Pomerance, *On the distribution of pseudoprimes*](https://math.dartmouth.edu/~carlp/PDF/paper32.pdf) · [Brazelton et al., *On consecutive primitive nth roots of unity modulo q*](https://maths.ucd.ie/~mlitman/img/portfolio/OCPdraft.pdf)
