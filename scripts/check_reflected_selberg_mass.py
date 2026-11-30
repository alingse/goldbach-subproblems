"""Two reflected Selberg weights in F's narrow band, on I's fixed mod-210 sample.

For each prime p, the partner r=T-p must have no prime factor <= (N+2)^(19/80).
A_j(r) = mu(r)^2 (mu * log^j)(r) / log(r)^j, with Dirichlet convolution.
Q sums A_2, C sums 3 A_2 - 2 A_3. The public research note
notes/discussion-number-theory-directions.md gives the motivation and sources.
All membership tests use integers. Displayed logarithmic weights use floats.
"""

from bisect import bisect_left
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd, log, prod

from check_quartic_row_cost import quartic
from check_square_residue_certificates import factors, smallest_factors


def selberg_row(r, prime_factors):
    """Return A_2 and 3 A_2 - 2 A_3 on one eligible row."""
    if len(prime_factors) == 1:
        return 1.0, 1.0
    if len(set(prime_factors)) < len(prime_factors):
        return 0.0, 0.0
    if len(prime_factors) == 2:
        t = log(prime_factors[0]) / log(r)
        return 2 * t * (1 - t), 0.0
    if len(prime_factors) == 3:
        return 0.0, -12 * prod(log(q) / log(r) for q in prime_factors)
    return 0.0, 0.0


def kernel(v):
    return 1 - 3*v**2 + 2*v**3


def check_complements():
    """Pair all divisors on a rational grid with no square-root boundary."""
    rho = Fraction(19, 80)
    grid = 101
    least = (rho.numerator * grid) // rho.denominator + 1

    def partitions(total, parts, low):
        if parts == 1:
            yield (total,)
            return
        for first in range(low, total // parts + 1):
            for rest in partitions(total - first, parts - 1, first):
                yield (first,) + rest

    tested = 0
    for parts in range(1, 5):
        sign = (-1)**parts
        for partition in partitions(grid, parts, least):
            t = [Fraction(v, grid) for v in partition]
            direct = sum((-1)**k * kernel(sum(subset))
                         for k in range(parts + 1) for subset in combinations(t, k))
            marked = 1 + sum(-kernel(v) - sign*(1-kernel(v))
                             for v in t if 2*v < 1)
            pair_terms = []
            for a, b in combinations(t, 2):
                s = a + b
                if 2*s < 1:
                    pair_terms.append(kernel(s) + sign*(1-kernel(s)))
            assert direct == marked + sum(pair_terms)
            assert all(v >= 0 for v in pair_terms)
            if parts == 3:
                assert sum(pair_terms) <= Fraction(1199, 16000)
            if parts == 4:
                assert sum(pair_terms) == 3
            tested += 1

    unbalanced_integral = (Fraction(1, 2)-2*rho)**2 / (4*rho**2*(1-2*rho))
    four_factor_integral = (1-4*rho)**3 / (144*rho**3*(1-3*rho))
    max_triple = 2*kernel(2*rho) - 1
    assert max_triple == Fraction(1199, 16000)
    loss_bound = 8*(max_triple*unbalanced_integral + 3*four_factor_integral)
    assert loss_bound == Fraction(473321, 55214950)
    print(f"complement identity on {tested} grid shapes; integral budget {loss_bound}")


def check_wheel():
    pools = Counter(
        (gcd(8 - p, 210) == 1, gcd(10 - p, 210) == 1)
        for p in range(210) if gcd(p, 210) == 1
    )
    assert pools == {(True, False): 15, (False, True): 20, (False, False): 13}
    print("wheel pools (lower only, upper only, neither, both): 15 20 13 0")


def main():
    check_wheel()
    check_complements()
    lower, upper = 2**20, 2**21
    least = smallest_factors(upper + 2)
    primes = [p for p in range(lower // 1024, upper // 800 + 1) if least[p] == p]
    counts = Counter()
    minimum_q = (float("inf"), None)
    minimum_c = (float("inf"), None)
    certified_minimum = None
    certified_marked_minimum = None
    # f decreases on [0,1/800]. For h=1-2u the derivative in h has the
    # sign of 8h^2-1, which is positive throughout this interval.
    assert quartic(Fraction(1, 800)) > Fraction(49, 50)
    rough_cutoff = 1

    for n in range(lower + (8 - lower) % 210, upper + 1, 210):
        while (rough_cutoff + 1)**80 <= (n + 2)**19:
            rough_cutoff += 1
        # Both endpoints use N/1024 <= p < N/800.
        start = bisect_left(primes, (n + 1023) // 1024)
        stop = bisect_left(primes, (n + 799) // 800)
        mass = q_mass = c_mass = prime_mass = 0.0
        mass_upper = signed_lower = skipped_upper = 0
        for p in primes[start:stop]:
            for target in (n, n + 2):
                r = target - p
                if least[r] <= rough_cutoff:
                    continue
                weight = 2 * quartic(p / target) * log(p) * log(r)
                prime_factors = factors(r, least)
                a2, signed = selberg_row(r, prime_factors)
                # In units of 2 log(2)^2, bit lengths bound the two logs.
                # Scale the signed lower bound by lcm(50,9)=450. For three
                # distinct factors, 12 t1 t2 t3 <= 4/9 by AM-GM.
                upper_units = p.bit_length() * r.bit_length()
                mass_upper += upper_units
                if len(prime_factors) == 1:
                    low_units = (p.bit_length() - 1) * (r.bit_length() - 1)
                    signed_lower += 441 * low_units
                elif len(prime_factors) == 3 and len(set(prime_factors)) == 3:
                    signed_lower -= 200 * upper_units
                    if max(prime_factors)**2 > r:
                        # Skipped term <= 2H(2 rho)-1 on each such triple.
                        skipped_upper += 1199 * upper_units
                        counts["unbalanced triple rows"] += 1
                elif len(prime_factors) == 4 and len(set(prime_factors)) == 4:
                    # Exactly three complementary pairs contribute one each.
                    skipped_upper += 3 * 16000 * upper_units
                    counts["squarefree four-factor rows"] += 1
                mass += weight
                q_mass += weight * a2
                c_mass += weight * signed
                if least[r] == r:
                    prime_mass += weight

        assert signed_lower > 0
        certified = (Fraction(signed_lower, 450 * mass_upper), n)
        if certified_minimum is None or certified < certified_minimum:
            certified_minimum = certified
        marked = certified[0] - Fraction(skipped_upper, 16000 * mass_upper)
        assert marked >= Fraction(14, 297)
        if certified_marked_minimum is None or (marked, n) < certified_marked_minimum:
            certified_marked_minimum = (marked, n)
        assert mass > 0
        tol = 1e-12 * mass
        assert c_mass <= prime_mass + tol and 2 * q_mass - mass <= prime_mass + tol
        counts["starts"] += 1
        counts["Q/M > 0.455"] += q_mass > 0.455 * mass
        counts["Q/M > 0.5"] += q_mass > 0.5 * mass
        counts["C > 0"] += c_mass > 0
        counts["P > 0"] += prime_mass > 0
        minimum_q = min(minimum_q, (q_mass / mass, n))
        minimum_c = min(minimum_c, (c_mass / mass, n))

    for name, value in counts.items():
        print(f"{name}: {value}")
    print(f"exact common lower bound for C/M: {certified_minimum[0]} "
          f"(weakest certificate at N={certified_minimum[1]})")
    print(f"exact common lower bound after dropping complementary pairs: "
          f"{certified_marked_minimum[0]} at N={certified_marked_minimum[1]}")
    for name, (ratio, n) in (("Q/M", minimum_q), ("C/M", minimum_c)):
        print(f"minimum {name}: {ratio:.12f} at N={n}")


if __name__ == "__main__":
    main()
