"""I. Exact triple sums on two square translates and ordered prime-weight certificates."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import isqrt, prod

from check_common_half_shift import primes_through


def divisor_count(n):
    return 2 * sum(n % d == 0 for d in range(1, isqrt(n) + 1)) - (isqrt(n)**2 == n)


def check_triples():
    # Two independent descriptions of the same ordered triples.
    checked = 0
    max_fiber = 0
    for start, width, shifts in [(41, 4, (0, 2)), (97, 12, (0, 2)),
                                  (79, 10, (0, 6)), (101, 8, (0, 2, 6))]:
        offsets = range(width)
        points = [2 * (start + h)**2 + w for h in offsets for w in shifts]
        direct = Counter(a + b + c for a, b, c in product(points, repeat=3))
        moments = Counter((a+b+c, a*a+b*b+c*c) for a, b, c in product(offsets, repeat=3))
        rebuilt = Counter()
        linear_sums = defaultdict(set)
        for (linear, squares), multiplicity in moments.items():
            norm = (3 * squares - linear**2) // 2
            assert 3 * squares - linear**2 == 2 * norm
            assert multiplicity <= (6 * divisor_count(norm) if norm else 1)
            for w1, w2, w3 in product(shifts, repeat=3):
                total = 6 * start**2 + 4 * start * linear + 2 * squares + w1 + w2 + w3
                rebuilt[total] += multiplicity
                linear_sums[total].add(linear)
        assert rebuilt == direct
        span = 3 * (width-1)**2 + 3 * max(shifts) // 2
        assert all(len(values) <= 1 + span // (2 * start) for values in linear_sums.values())
        if span < 2 * start:
            assert max(map(len, linear_sums.values())) == 1
        checked += sum(direct.values())
        max_fiber = max(max_fiber, max(direct.values()))
    print(f"triple sums: {checked:,} ordered triples, largest observed multiplicity {max_fiber}")


def check_subsets():
    start = 53
    width = 4
    points = [2 * (start + h)**2 + w for h in range(width) for w in (0, 2)]
    full = Counter(sum(triple) for triple in product(points, repeat=3))
    cap = max(full.values())
    for mask in range(1 << len(points)):
        subset = [t for k, t in enumerate(points) if mask & (1 << k)]
        fibers = Counter(sum(triple) for triple in product(subset, repeat=3))
        energy = sum(r*r for r in fibers.values())
        assert energy <= cap * len(subset)**3
        double = sum((mask >> (2*h)) & 3 == 3 for h in range(width))
        assert 2 * double <= len(subset)
    print(f"two-layer subsets: {1 << len(points)}, full triple multiplicity {cap}")


def upper_singular_series(target, primes, twin_upper):
    remainder = target
    bound = 2 * twin_upper
    for p in primes:
        if p*p > remainder:
            break
        if remainder % p == 0:
            if p > 2:
                bound *= Fraction(p-1, p-2)
            while remainder % p == 0:
                remainder //= p
    if remainder > 2:
        bound *= Fraction(remainder-1, remainder-2)
    return bound


def check_prime_weights():
    starts = (48, 72, 128, 192, 256, 384)
    indices = [m for m0 in starts for m in range(m0, m0 + isqrt(m0)//2)]
    primes = primes_through(2*max(indices)**2 + 2)
    weights = {p: p.bit_length()-1 for p in primes}
    twin_upper = prod(1 - Fraction(1, (p-1)**2) for p in primes if 2 < p <= 31)
    ratios = []
    for m in indices:
        assert 2**12 <= 2*m*m
        for t in (2*m*m, 2*m*m+2):
            ordered = 0
            for p in primes:
                if p > t//2:
                    break
                partner = t-p
                ordered += (1 if partner == p else 2) * weights[p] * weights.get(partner, 0)
            singular = upper_singular_series(t, primes, twin_upper)
            # log 2 > 2(1/3 + (1/3)^3 / 3) = 56/81.
            ratio = Fraction(56, 81)**2 * ordered / (t * singular)
            assert ratio > Fraction(5, 8)
            ratios.append((ratio, t))
    minimum, target = min(ratios)
    floor = minimum.numerator * 1_000_000 // minimum.denominator
    print(f"ordered prime weights: {len(ratios)} endpoints; minimum certified ratio "
          f"between {floor}/10^6 and {floor+1}/10^6 at T={target}")


def check_joint_factor(terms=1024):
    # (1-z)^(3/4) = 1 - sum a_k z^k. All a_k are positive and sum to one.
    coefficient = Fraction(3, 4)
    moment = Fraction(1)
    unused = Fraction(1)
    upper = Fraction(1)
    for k in range(1, terms+1):
        moment *= Fraction(2*k-1, 2*k)
        upper -= coefficient * moment
        unused -= coefficient
        coefficient *= Fraction(4*k-3, 4*(k+1))
    next_moment = moment * Fraction(2*terms+1, 2*terms+2)
    lower = upper - unused * next_moment
    assert 0 < lower < upper < 1
    # Cube both claimed bounds to keep every comparison rational.
    assert Fraction(457639, 10**6)**3 < lower**4
    assert upper**4 < Fraction(457670, 10**6)**3
    print(f"two-end factor: 457639/10^6 < gamma < 457670/10^6 ({terms} terms)")


if __name__ == "__main__":
    check_triples()
    check_subsets()
    check_prime_weights()
    check_joint_factor()
