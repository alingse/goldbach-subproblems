"""I. Arithmetic checks for a complete progression of square indices."""

from fractions import Fraction
from math import gcd, lcm, prod

from check_common_half_shift import primes_through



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


def certified_prime_ratio(target, primes, weights, twin_upper):
    ordered = 0
    for p in primes:
        if p > target//2:
            break
        partner = target-p
        ordered += (1 if partner == p else 2) * weights[p] * weights.get(partner, 0)
    singular = upper_singular_series(target, primes, twin_upper)
    # log 2 > 2(1/3 + (1/3)^3 / 3) = 56/81.
    return Fraction(56, 81)**2 * ordered / (target * singular)


def mobius_table(limit):
    mu = [1] * (limit+1)
    for p in primes_through(limit):
        for n in range(p, limit+1, p):
            mu[n] *= -1
        for n in range(p*p, limit+1, p*p):
            mu[n] = 0
    return mu


def check_rational_grids():
    limit = 150
    mu = mobius_table(limit)
    phi = [sum(gcd(a, n) == 1 for a in range(n)) for n in range(limit+1)]
    checked = 0
    for d in range(1, limit+1):
        divisors = [s for s in range(1, d+1) if d % s == 0]
        square_mass = Fraction(0)
        for k in range(d):
            v = d // gcd(k, d)
            ramanujan = sum(s * mu[d//s] for s in divisors if k % s == 0)
            assert ramanujan * phi[v] == mu[v] * phi[d]
            if v > 9:
                square_mass += Fraction(ramanujan, phi[d])**2
            checked += 1
        assert square_mass == sum(Fraction(mu[v]**2, phi[v]) for v in divisors if v > 9)
    print(f"Ramanujan grid coefficients and squared tails: {checked:,} frequencies")


def check_weyl_spacing():
    checked = 0
    for b in range(2, 35):
        for a in range(1, b):
            if gcd(a, b) > 1:
                continue
            for side in (-1, 0, 1):
                numerator = a*b + side
                for h in range(1, b//2+1):
                    residue = (h * numerator) % (b*b)
                    assert 2 * min(residue, b*b-residue) >= b
                    checked += 1
    print(f"Weyl spacing at the center and two error bounds: {checked:,} differences")


def check_local_roots():
    checked = 0
    for p in primes_through(29)[1:]:
        for d in range(1, 14):
            for a in range(d):
                for v in (0, 2, 6, 10):
                    roots = sum((2*(a+d*j)**2+v) % p == 0 for j in range(p))
                    if d % p == 0:
                        assert roots == (p if (2*a*a+v) % p == 0 else 0)
                    else:
                        assert roots <= 2
                    checked += 1
    print(f"forced and varying odd-prime roots: {checked:,} cases")


def check_weighted_windows():
    # Discrete partial summation, including windows meeting either support edge.
    checked = 0
    limit = 90
    primes = set(primes_through(limit))
    weight = [max(0, 15-abs(40-k)) for k in range(limit+1)]
    for d in (1, 4, 7, 15):
        units = [a for a in range(d) if gcd(a, d) == 1]
        for a in units:
            row = [len(units)*int(n in primes and n % d == a)-1 for n in range(limit+1)]
            for u in range(0, 60, 2):
                for h in (1, 3, 9, 15, 24):
                    direct = sum(weight[n]*row[n] for n in range(u+1, u+h+1))
                    partial = correction = 0
                    for n in range(u+1, u+h):
                        partial += row[n]
                        correction += (weight[n+1]-weight[n]) * partial
                    partial += row[u+h]
                    assert direct == weight[u+h]*partial - correction
                    checked += 1
    print(f"weighted sliding windows (including both support edges): {checked:,}")


def check_actual_progressions():
    classes = [(64, 3, 1), (90, 12, 6), (169, 13, 0), (169, 26, 13),
               (361, 19, 0), (400, 60, 0), (625, 25, 7)]
    points = [(m, 2*m*m+v) for m0, d, a in classes
              for m in range(m0, 2*m0) if m % d == a for v in (0, 2)]
    primes = primes_through(max(t for _, t in points))
    weights = {p: p.bit_length()-1 for p in primes}
    twin_upper = prod(1 - Fraction(1, (p-1)**2) for p in primes if 2 < p <= 31)
    ratios = [(certified_prime_ratio(t, primes, weights, twin_upper), t) for _, t in points]
    ratio, t = min(ratios)
    assert ratio > Fraction(5, 8)
    lower = ratio.numerator * 1_000_000 // ratio.denominator
    print(f"prime-weight certificates: {len(points)} class/endpoint entries in {len(classes)} "
          f"classes; minimum in [{lower}, {lower+1}]/10^6 at T={t}")


def check_anchored_pairs():
    checked = 0
    for w in (2, 6, 10, 14, 30, 210):
        for offset in (0, 2, 10, 54):
            n0 = 2*w**12 + offset
            step = lcm(12, w)
            for sign in (-1, 1):
                for j in range(1, 17):
                    n = n0 + sign*step*j*j
                    assert n % 12 == n0 % 12 and gcd(n, w) == gcd(n0, w)
                    assert w**12 <= n
                    checked += 1
    targets = [(n0 + sign*12*j*j, n0 + sign*12*j*j + 2)
               for n0 in (6158, 9722, 65546) for sign in (-1, 1) for j in range(1, 9)]
    primes = primes_through(max(t for _, t in targets))
    weights = {p: p.bit_length()-1 for p in primes}
    twin_upper = prod(1 - Fraction(1, (p-1)**2) for p in primes if 2 < p <= 31)
    for lower, upper in targets:
        assert 2**12 <= lower and lower % 12 == 2
        assert all(certified_prime_ratio(t, primes, weights, twin_upper) > Fraction(5, 8)
                   for t in (lower, upper))
    print(f"anchored offsets: {checked} wheel/legality checks; {len(targets)} real gap-two pairs")


if __name__ == "__main__":
    check_rational_grids()
    check_weyl_spacing()
    check_local_roots()
    check_weighted_windows()
    check_actual_progressions()
    check_anchored_pairs()
