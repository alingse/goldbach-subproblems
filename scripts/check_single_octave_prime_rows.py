"""Exact finite checks for F's single octave of denominators d and 3d.

Run with plain Python 3.9+. At the sample size Q=31 is a demonstration
octave. The asymptotic theorem's prescribed octave would be empty there.
"""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import gcd, isqrt, prod


def factors(n):
    out = []
    p = 2
    while p * p <= n:
        while n % p == 0:
            n //= p
            out.append(p)
        p = 3 if p == 2 else p + 2
    if n > 1:
        out.append(n)
    return out


@lru_cache(None)
def mu(n):
    primes = factors(n)
    return 0 if len(set(primes)) != len(primes) else (-1) ** len(primes)


@lru_cache(None)
def phi(n):
    value = n
    for p in set(factors(n)):
        value -= value // p
    return value


def signed_divisors(primes):
    primes = sorted(set(primes))
    for size in range(len(primes) + 1):
        for subset in combinations(primes, size):
            yield prod(subset), (-1) ** size


@lru_cache(None)
def denominators(Q):
    return tuple(q for d in range(Q + 1, 2 * Q + 1) if d % 3 for q in (d, 3 * d))


def check_orbits(Q):
    centers = {Fraction(a, q) for q in denominators(Q) for a in range(q) if gcd(a, q) == 1}
    starts = {x for x in centers if x.denominator % 3}
    translates = {(x + Fraction(j, 3)) % 1 for x in starts for j in range(3)}
    assert translates == centers and len(centers) == 3 * len(starts)
    return len(starts)


@lru_cache(None)
def normalized_ramanujan(q, residue):
    quotient = q // gcd(q, residue)
    return Fraction(mu(q) * mu(quotient), phi(quotient))


@lru_cache(None)
def coprime_mass(Q, h):
    return sum((Fraction(mu(m) ** 2, phi(m)) for m in range(Q // h + 1, 2 * Q // h + 1)
                if gcd(m, 3 * h) == 1), Fraction(0))


def check_ramanujan(Q, r, divisors):
    direct = sum(normalized_ramanujan(q, r % q) for q in denominators(Q))
    if r % 3 == 0:
        assert direct == 0
    else:
        expanded = sum(sign * Fraction(h, phi(h)) * coprime_mass(Q, h) for h, sign in divisors)
        assert direct == Fraction(3, 2) * expanded


def check_half_sum(r, primes):
    """Use all integer divisors on the left and only the prime shape on the right."""
    half = sum(mu(h) for h in range(1, isqrt(r - 1) + 1) if r % h == 0)
    if len(primes) == 3 and primes[-1] ** 2 < r:
        assert half == -2
        return "balanced triple"
    assert half == int(len(primes) == 1)
    return {1: "prime", 2: "two", 3: "unbalanced triple", 4: "four"}[len(primes)]


def check_prime_rows():
    n, Q = 550004, 31
    x = n + 2
    threshold = x ** 41
    selected = {}
    for t in (n, x):
        other = n + x - t
        kinds = Counter()
        seen = set()
        for p in range((n + 3) // 4, n // 2 + 1):
            if factors(p) != [p]:
                continue
            r = t - p
            primes = factors(r)
            if primes[0] ** 200 <= threshold or len(set(primes)) != len(primes):
                continue
            assert (other - p) % 3 == 0
            assert len(primes) <= 4
            shape = check_half_sum(r, primes)
            if shape not in kinds:
                check_ramanujan(Q, r, list(signed_divisors(primes)))
                check_ramanujan(Q, other - p, [])
            kinds[shape] += 1
            seen.add(p)
        assert len(kinds) == 5
        selected[t] = seen
        print(f"T={t}, full central squarefree table: {len(seen)}, {dict(sorted(kinds.items()))}")
    assert selected[n].isdisjoint(selected[x])


def main():
    test_octaves = (1, 2, 3, 4, 7, 12, 19, 31)
    orbits = sum(check_orbits(Q) for Q in test_octaves)
    identities = half_sums = 0
    for r in range(2, 5001):
        primes = factors(r)
        divisors = list(signed_divisors(primes))
        for Q in test_octaves:
            check_ramanujan(Q, r, divisors)
            identities += 1
        if len(primes) <= 4 and len(primes) == len(set(primes)):
            check_half_sum(r, primes)
            half_sums += 1
    print(f"Verified {orbits} translation orbits, {identities} Ramanujan identities, {half_sums} half-divisor sums.")
    check_prime_rows()


if __name__ == "__main__":
    main()
