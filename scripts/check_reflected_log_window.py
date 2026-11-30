"""Integrate the reflected prime windows at two fixed starts.

On each open unit cell in t, the prime indicators are constant. The unfiltered
moments use floating logarithms. The mod-36 identities below are exact for
integer weights round(1000 log p), including the boundary of the t interval.
"""

from collections import Counter
from math import gcd, log, sqrt

from check_opposite_divisor_witnesses import prime_flags


MODULUS = 36
SCALE = 1000


def retained(a, b, n):
    shift = a + b - n
    return shift % 4 == 2 and shift % 9 != 0


def pair_integral(n, h, lo, hi, weights):
    """Integrate by prime pair, including only cells m in [lo, hi)."""
    by_shift = Counter()
    for p in range(lo + 1, hi + h):
        if p not in weights:
            continue
        for shift in range(1, 2*h):
            q = n + shift - p
            if q not in weights or not retained(p, q, n):
                continue
            first = max(lo, p-h, n-q)
            last = min(hi-1, p-1, n+h-1-q)
            multiplicity = max(0, last-first+1)
            by_shift[shift] += multiplicity * weights[p] * weights[q]
    return sum(by_shift.values())


def check(n):
    h = int(log(n)) // 2
    lo, hi = 36*n//100, 38*n//100
    samples = hi-lo
    primes = prime_flags(n)
    zones = (range(lo+1, hi+h), range(n-hi+1, n-lo+h))
    weights = {p: round(SCALE*log(p)) for zone in zones for p in zone if primes[p]}
    units = [a for a in range(MODULUS) if gcd(a, MODULUS) == 1]
    allowed = [(a, b) for a in units for b in units if retained(a, b, n)]
    count_a, count_b, products = Counter(), Counter(), Counter()
    total_a = total_b = square_a = square_b = product = 0.0
    diagonal_a = diagonal_b = 0.0
    for m in range(lo, hi):
        # t in (m,m+1), hence floor(N-t) = N-m-1.
        left = [p for p in range(m+1, m+h+1) if primes[p]]
        right = [q for q in range(n-m, n-m+h) if primes[q]]
        logs_a = [log(p) for p in left]
        logs_b = [log(q) for q in right]
        a, b = sum(logs_a), sum(logs_b)
        total_a += a
        total_b += b
        square_a += a*a
        square_b += b*b
        product += a*b
        diagonal_a += sum(w*w for w in logs_a)
        diagonal_b += sum(w*w for w in logs_b)
        for p in left:
            count_a[p % MODULUS] += weights[p]
            for q in right:
                products[p % MODULUS, q % MODULUS] += weights[p]*weights[q]
        for q in right:
            count_b[q % MODULUS] += weights[q]

    ea, eb = total_a/samples, total_b/samples
    va, vb = square_a/samples - ea**2, square_b/samples - eb**2
    da, db = diagonal_a/samples - ea**2, diagonal_b/samples - eb**2
    assert va + 1e-10 >= da > 0 and vb + 1e-10 >= db > 0
    covariance = product/samples - ea*eb
    print(f"N={n} h={h} means={ea:.6f},{eb:.6f} variances={va:.6f},{vb:.6f}"
          f" diagonal lower bounds={da:.6f},{db:.6f}")
    print(f"  relative diagonal={sqrt(da*db)/(ea*eb):.6f}"
          f" Cauchy={sqrt(va*vb)/(ea*eb):.6f} covariance={covariance/(ea*eb):+.6f}")

    # Exact decomposition around mu = SCALE*h/phi(36), multiplied by phi(36)^2.
    phi = len(units)
    mean_numerator = SCALE*h
    main = samples * len(allowed) * mean_numerator**2
    linear = centered = observed = 0
    for a, b in allowed:
        axes = phi*(count_a[a]+count_b[b])
        linear += mean_numerator*(axes - 2*samples*mean_numerator)
        centered += phi**2*products[a, b] - mean_numerator*axes + samples*mean_numerator**2
        observed += products[a, b]
    assert main + linear + centered == phi**2*observed
    assert observed == pair_integral(n, h, lo, hi, weights)
    print(f"  mod 36: {len(allowed)} classes, integer-weight pair integral={observed}"
          f" centered/main={centered/main:+.6f}")


if __name__ == "__main__":
    for origin in (1_000_000, 2_000_000):
        check(origin)
