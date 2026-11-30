"""Compare direct factorization with least-witness congruence classes."""

from collections import Counter
from math import fsum, gcd, isqrt, log


def prime_flags(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = b"\0\0"
    for d in range(2, isqrt(limit) + 1):
        if flags[d]:
            flags[d*d::d] = bytes((limit-d*d)//d + 1)
    return flags


def distinct_factors(n):
    result = []
    d = 2
    while d*d <= n:
        if n % d == 0:
            result.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        result.append(n)
    return result


def prime_segment(left, right, base):
    flags = bytearray([1]) * (right-left+1)
    for p in base:
        start = max(p*p, ((left+p-1)//p)*p)
        if start <= right:
            flags[start-left::p] = bytes((right-start)//p+1)
    return flags


def check(n, w, lower, upper, width=None):
    x = n+w
    flags = prime_flags(max(upper, isqrt(x)))
    base = [p for p in range(2, isqrt(x)+1) if flags[p]]
    # Integer endpoints keep the finite tests independent of logarithm rounding.
    eligible = [ell for ell in range(lower+1, upper+1)
                if flags[ell] and gcd(ell, 2*n*x*w) == 1]
    left, right = (n+3)//4, n//2
    if width is not None:
        right = min(right, left+width-1)
    source = prime_segment(left, right, base)
    for target, other in ((n, x), (x, n)):
        partner = prime_segment(target-right, target-left, base)
        rows = {p for p in range(left, right+1) if source[p-left] and partner[right-p]}
        hits = Counter()
        first = {}
        for ell in eligible:
            start = left + (other-left) % ell
            for p in range(start, right+1, ell):
                if p in rows:
                    hits[p] += 1
                    first.setdefault(p, ell)
        for p in rows:
            factors = [d for d in distinct_factors(other-p)
                       if lower < d <= upper and gcd(d, 2*n*x*w) == 1]
            assert hits[p] == len(factors)
            assert first.get(p) == min(factors, default=None)
        missed = rows - first.keys()
        overlap = sum(count > 1 for count in hits.values())
        assert sum(Counter(first.values()).values()) + len(missed) == len(rows)
        missed_weight = fsum(log(p)*log(target-p) for p in missed)
        print(f"N={n} W={w} T={target} band=({lower},{upper}] total={len(rows)} "
              f"witnessed={len(first)} missed={len(missed)} multiple={overlap} "
              f"missed_log_weight≈{missed_weight:.2f}")


if __name__ == "__main__":
    check(300002, 2, 11, 97)
    check(1048574, 2, 191, 4093)
    check(6**12, 6, 191, 4093, width=20000)
