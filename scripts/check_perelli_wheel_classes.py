"""Exact finite checks for the ordered-row reflection and twelfth-power wheels."""

from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, lcm

from check_common_half_shift import mobius, ramanujan


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def is_squarefree(n):
    return all(n % (d * d) for d in range(2, isqrt(n) + 1))


def check_ordered_rows(limit=600):
    primes = {n for n in range(2, limit + 1) if is_prime(n)}
    cases = rows = 0
    for g in (2, 6, 10, 14, 30):
        units = [b for b in range(g) if gcd(b, g) == 1]
        for t in range(3 * g, limit + 1, g):
            by_first_class = {b: Counter() for b in units}
            for u in primes:
                v = t - u
                if v in primes:
                    assert gcd(u, g) == gcd(v, g) == 1
                    by_first_class[u % g][tuple(sorted((u, v)))] += 1
                    rows += 1
            for b in units:
                assert by_first_class[b] == by_first_class[(-b) % g]
            if g in (2, 6, 10):
                assert all(2 * len({b, (-b) % g}) >= len(units) for b in units)
            cases += 1
    # In the central first-summand interval at T=30, (11,19) occurs but
    # the reverse row is outside the interval. The exact full-table proof needs both.
    assert {p for p in primes if 30 <= 4 * p <= 60 and 30 - p in primes} == {11, 13}
    print(f"Ordered-row reflection: {cases} cases, {rows:,} actual ordered prime pairs")


def check_wheels(limit=500):
    wheels = [w for w in range(2, limit + 1, 2) if is_squarefree(w)]
    interior = boundary = shifted = 0
    for p in range(3, limit // 2 + 1, 2):
        if not is_prime(p):
            continue
        n = (2 * p) ** 12
        for w in wheels:
            if w ** 12 < n:
                assert gcd(n, w) == 2
                interior += 1
            if w ** 12 == n:
                assert w == 2 * p == gcd(n, w)
                boundary += 1
    for w in wheels:
        for d in (2, 6, 10):
            n = w ** 12 + d
            assert gcd(n, w) == gcd(w, d) in (2, 6, 10)
            assert gcd(n + w, w) == gcd(n, w)
            shifted += 1
    print(f"Legal pairs: {interior:,} strict interior, {boundary} boundary, {shifted} fixed offsets")


def check_major_coefficients():
    checks = 0
    for d in range(1, 19):
        classes = [a for a in range(d) if gcd(a, d) == 1]
        for q in range(1, 31):
            period = lcm(q, d)
            units = [u for u in range(period) if gcd(u, period) == 1]
            phi_q = sum(gcd(r, q) == 1 for r in range(q))
            for target in (d, 2 * d, 3 * d, 5 * d):
                predicted = Fraction(mobius(q) ** 2 * ramanujan(q, target),
                                     len(classes) * phi_q ** 2)
                for a in classes:
                    restricted_sum = sum(ramanujan(q, u - target)
                                         for u in units if u % d == a)
                    observed = Fraction(mobius(q) * restricted_sum, len(units) * phi_q)
                    assert observed == predicted, (d, q, target, a, observed, predicted)
                    checks += 1
    print(f"Major-arc residue coefficients: {checks:,} exact rational identities")


if __name__ == "__main__":
    check_ordered_rows()
    check_wheels()
    check_major_coefficients()
