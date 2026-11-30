"""Separate the two allowed lifts at each end, including their actual shifted signs."""

from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction as F
from math import gcd, prod
from functools import cache

from check_square_residue_certificates import factors as prime_factors, smallest_factors

SCALE = 10**12
TERMS = 13


def twice_atanh_lower(u, v):
    """For 0 <= u/v <= 1/3, the scaled error is below TERMS + 1."""
    numerator, denominator = u, v
    total = 0
    for j in range(TERMS):
        total += 2 * SCALE * numerator // ((2 * j + 1) * denominator)
        numerator *= u * u
        denominator *= v * v
    return total


LOG_TWO_LOWER = twice_atanh_lower(1, 3)


@cache
def log_bounds(n):
    exponent = n.bit_length() - 1
    power = 1 << exponent
    lower = exponent * LOG_TWO_LOWER + twice_atanh_lower(n - power, n + power)
    return lower, lower + (exponent + 1) * (TERMS + 1)


@cache
def trial_factors(n):
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if n > 1:
        factors.append(n)
    return tuple(factors)


def allowed_labels(n, t, other, sieve):
    lo, hi = log_bounds(n)
    assert log_bounds(100)[0]**2 > hi*SCALE
    result = set()
    for p in range(5,100):
        if sieve[p] != p:
            continue
        lower, upper = log_bounds(p)
        assert upper**2 < lo*SCALE or lower**2 > hi*SCALE
        if upper**2 < lo*SCALE and t*other*(other-t)*(2*other-t) % p:
            result.add(p)
    return result


def totient_factor(n):
    return prod(F(p, p-1) for p in set(trial_factors(n)))


def local_lifts():
    comparisons = 0
    for p in (5, 7, 11):
        ring = 9*p**2
        for h in range(3*p):
            n = 2+12*h
            for upper in (0, 1):
                t, delta = n+2*upper, 2-4*upper
                counts = Counter()
                for q in range(ring):
                    if gcd(q*(t-q), 3*p) != 1 or (q+delta) % 9 == 0 or (q+delta) % p**2 == 0:
                        continue
                    counts[q % 9] += 1
                assert set(counts) == ({5, 8} if upper else {1, 4})
                assert len(set(counts.values())) == 1
                comparisons += 1
    return comparisons


def actual_table(n, upper, sieve, primes):
    t, delta = n+2*upper, 2-4*upper
    lifts = (5, 8) if upper else (1, 4)
    labels = allowed_labels(n, t, t+delta, sieve)
    counts, weights, tagged = Counter(), Counter(), Counter()
    lo, hi = (n+3)//4, n//2
    for x in primes[bisect_left(primes, lo):bisect_right(primes, hi)]:
        q = t-x
        if sieve[q] != q:
            continue
        factors = prime_factors(q+delta, sieve)
        if len(set(factors)) != len(factors):
            continue
        residue = q % 9
        assert residue in lifts and factors.count(3) == 1
        sign = (-1)**len(factors)
        key = (residue, sign)
        counts[key] += 1
        weights[key] += log_bounds(x)[0]*log_bounds(q)[0]
        left = labels.intersection(prime_factors(x+delta, sieve))
        right = labels.intersection(factors)
        for p in left:
            for r in right:
                k, a = divmod(x, p*r)
                assert p != r and a % p == -delta % p and a % r == (t+delta) % r
                assert 0 < k < q and pow(k, q, q) == k
                tagged[key] += 1

    independent = Counter()
    for q in primes[bisect_left(primes, t-hi):bisect_right(primes, t-lo)]:
        x = t-q
        if len(trial_factors(x)) != 1:
            continue
        rest = (t+delta)-x
        factors = trial_factors(rest)
        if len(set(factors)) == len(factors):
            independent[(q % 9, (-1)**len(factors))] += 1
    assert independent == counts
    keys = [(a, sign) for a in lifts for sign in (1, -1)]
    return [counts[k] for k in keys], [tagged[k] for k in keys], [weights[k] for k in keys]


def certificates():
    assert F(25, 384) - F(201, 100)*F(101, 100)/32 > F(1, 1000)
    assert F(1, 30) - F(101, 100)**2/32 > F(1, 1000)
    sieve = smallest_factors(2*512**2+4)
    primes = [p for p in range(2, len(sieve)) if sieve[p] == p]
    # The complete telescoping product over integers n >= 1000 is 999/1000.
    c2_hi = prod(1-F(1, (p-1)**2) for p in primes if 2 < p <= 1000)
    lower_twin = c2_hi*F(999, 1000)
    assert lower_twin > F(".65")
    assert lower_twin/8-F(".001") > F(".08")
    assert (F(".08")-F(".002"))/2 == F(".039")
    indices = primes[bisect_left(primes, 128):bisect_left(primes, 512)]
    counts, tags = [0]*8, [0]*8
    passed, by_end, missed = 0, [0, 0], []
    for m in indices:
        n = 2*m*m
        assert n % 12 == 2
        both = True
        for upper in (0, 1):
            t = n+2*upper
            rows, tagged, weights = actual_table(n, upper, sieve, primes)
            threshold = c2_hi*t*totient_factor(t)*SCALE**2/32
            ok = min(weights) > threshold
            by_end[upper] += ok
            both = both and ok
            for j in range(4):
                counts[4*upper+j] += rows[j]
                tags[4*upper+j] += tagged[j]
        passed += both
        if not both:
            missed.append(m)
    print("whole prime index range", len(indices), "four per end", by_end, "all eight", passed)
    print("eight row counts", counts, "ordered labels", tags)
    print("without all eight lower certificates", missed)


if __name__ == "__main__":
    print("equal squarefree local weights at the two lifts", local_lifts())
    certificates()
