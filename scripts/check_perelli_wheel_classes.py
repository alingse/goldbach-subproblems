"""Exact finite checks for the ordered-row reflection and twelfth-power wheels."""

from collections import Counter
from fractions import Fraction
from itertools import product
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


def check_large_wheel_bounds():
    local_cases = tables = examples = 0
    for d in range(1, 31):
        for target in (2 * d, 6 * d, 14 * d):
            for a in range(d):
                if gcd(a, d) != 1:
                    continue
                for prime in (2, 3, 5, 7, 11, 13, 17, 19):
                    exclusions = sum((a + d * t) * (target - a - d * t) % prime == 0
                                     for t in range(prime))
                    predicted = 0 if d % prime == 0 else (1 if target % prime == 0 else 2)
                    assert exclusions == predicted
                    local_cases += 1
    threshold = Fraction(1, 16)
    ceiling = Fraction(3, 4)
    for values in product((0, threshold, Fraction(1, 4), ceiling), repeat=5):
        mean = Fraction(sum(values), len(values))
        if mean < Fraction(3, 16):
            continue
        variance = sum((v - mean) ** 2 for v in values) / len(values)
        passing = Fraction(sum(v >= threshold for v in values), len(values))
        assert passing >= (mean - threshold) / (ceiling - threshold)
        assert 1 - passing <= variance / (variance + (mean - threshold) ** 2)
        if variance <= (mean - threshold) ** 2:
            assert passing >= Fraction(1, 2)
        tables += 1
    for p in range(7, 500, 6):
        if not is_prime(p):
            continue
        cubes = {pow(b, 3, p) for b in range(1, p)}
        assert {(-b) % p for b in cubes} == cubes
        units = [a for a in range(2 * p) if gcd(a, 2 * p) == 1]
        values = [ceiling if a % p in cubes else 0 for a in units]
        mean = Fraction(sum(values), len(values))
        assert mean == Fraction(1, 4)
        assert sum(v >= threshold for v in values) * 3 == len(values)
        assert sum((v - mean) ** 2 for v in values) / len(values) == Fraction(1, 8)
        examples += 1
    print(f"Large wheels: {local_cases:,} local exclusions, {tables} finite variance bounds,"
          f" {examples} cubic-residue tables")


if __name__ == "__main__":
    check_ordered_rows()
    check_wheels()
    check_major_coefficients()
    check_large_wheel_bounds()
