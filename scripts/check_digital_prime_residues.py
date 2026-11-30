"""C’s rational-arc coefficients and finite moment checks for digit windows."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb, gcd, lcm
from check_fixed_gcd_step_layers import mobius, ramanujan


@cache
def units(modulus):
    return tuple(r for r in range(modulus) if gcd(r, modulus) == 1)


def coefficient_checks():
    checks = shifts = 0
    for m in (1, 5, 7, 35):
        for q in range(1, 29):
            period = lcm(m, q)
            for a in units(q):
                for t in range(m):
                    q2 = (Q(a, q)+Q(t, m)).denominator
                    assert q2 <= m*q and q <= m*q2
                    shifts += 1
            h, b = gcd(q, m), q//gcd(q, m)
            # Sum the numerator characters first using c_q, then enumerate both units.
            sums = [sum(ramanujan(q, (x+y) % q) for y in units(q)) for x in range(q)]
            for target in range(m):
                actual = [0]*m
                for x in units(period):
                    actual[x % m] += sums[(x-target) % q]
                for r in range(m):
                    expected = Q(0)
                    if mobius(q) and gcd(r, m) == 1:
                        expected = (Q(mobius(h)*ramanujan(h, target-r), len(units(m))*len(units(h)))
                                    * Q(mobius(b)**2*ramanujan(b, target), len(units(b))**2))
                    assert Q(actual[r], len(units(period))*len(units(q))) == expected
                    checks += 1
    print("rational coefficient cases", checks, "rational shifts", shifts)


@cache
def residues(s):
    values = [sum(comb(2*s, j) for j in range(2*s+1) if (j-s) % 16 == r)
              for r in range(16)]
    assert values[0] == max(values)
    return Q(values[0], 4**s)


def moment_checks():
    digits, j, span = 4, 2, 110
    centres = [sum(bit * 16**i for i, bit in enumerate(bits))
               for bits in product((0, 1), repeat=digits)]
    # Select offsets after the centre is known. The first rule creates coincidences.
    strategies = (lambda v: 102 - 6*(v % 256), lambda v: 2*((v*v+13*v+7) % 56))
    for strategy in strategies:
        points = Counter()
        for v in centres:
            offset = strategy(v)
            assert 0 <= offset <= span and offset % 2 == 0
            points[6*v+offset] += 1
        power = Counter({0: 1})
        for s in range(1, 6):
            new = Counter()
            for x, a in power.items():
                for y, b in points.items():
                    new[x+y] += a*b
            power = new
            moment = sum(a*a for a in power.values())
            upper = (4*s+1) * len(centres)**(2*s) * residues(s)**(digits-j)
            assert moment <= upper
    assert residues(128) < Q(65, 1024)
    assert 26 * Q(314, 100)**2 > 256
    print("offset moments", 10, "spectral gap and order-128 exact checks passed")


def single_class_gate():
    modulus = 35
    class_counts = [
        sum(gcd(r * (target - r), modulus) == 1 for r in range(modulus))
        for target in range(modulus)
    ]
    assert min(class_counts) == 15 and max(class_counts) == 24
    single_order_weight = Q(4, 100_000)
    singular_lower = Q(1, 2)
    pair_weight = 2 * 2 * single_order_weight * singular_lower / max(class_counts)
    assert pair_weight == Q(1, 300_000) > Q(1, 400_000)
    print("modulus 35 compatible classes", sorted(set(class_counts)), "two-endpoint lower coefficient", pair_weight)


if __name__ == "__main__":
    coefficient_checks()
    moment_checks()
    single_class_gate()
