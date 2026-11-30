"""I. Exact torus, finite Fourier and true-prime checks for two square translates."""

import argparse
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, prod
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from check_common_half_shift import primes_through
from check_square_progression_mean import mobius_table, upper_singular_series


def torus_distance(value):
    return min(value % 1, -value % 1)


def check_shifted_grid():
    checked = 0
    for p in range(3, 13):
        for d in (2, 5, 6, 14):
            for i in range(41):
                alpha = Fraction(i, 41)
                c = next(c for c in range(1, p+1) if torus_distance(c*d*alpha) <= Fraction(1, p))
                for k in range(d):
                    for sign in (-1, 0, 1):
                        beta = (alpha + Fraction(k, d) + Fraction(sign, d*p*p)) % 1
                        assert torus_distance(d*(beta-alpha)) <= Fraction(1, p*p)
                        assert torus_distance(d*c*beta) <= Fraction(2, p)
                        checked += 1
    print(f"displaced grid inclusions: {checked:,}")


def check_fourier_variance(q, cutoff, targets, shift):
    # Every sum over a complete Galois orbit is an integer Ramanujan sum.
    mu = mobius_table(q)
    divisors = [d for d in range(1, q+1) if q % d == 0]
    def ramanujan(d, h):
        return sum(b*mu[d//b] for b in divisors if d % b == 0 and h % b == 0)
    mask = [k for k in range(q) if q//gcd(q, k) > cutoff]
    kernel = [sum(ramanujan(d, h) for d in divisors if d > cutoff) for h in range(q)]
    trace = [ramanujan(q, h) for h in range(q)]
    primes = primes_through(q + 3)
    pairs = Counter()
    for p in primes:
        for r in primes:
            pairs[(p+r) % q] += (p.bit_length()-1)*(r.bit_length()-1)
    def filtered(t):
        return sum(v*kernel[(h-t) % q] for h, v in pairs.items())
    endpoints = (0, shift) if shift else (0,)
    direct = sum(sum(filtered(t+w) for w in endpoints)**2 for t in targets)
    expanded_trace = 0
    for k in mask:
        for l in mask:
            product_coeffs = [0] * q
            for h, u in pairs.items():
                for h2, v in pairs.items():
                    product_coeffs[(k*h-l*h2) % q] += u*v
            for t in targets:
                for w in endpoints:
                    for v in endpoints:
                        index = (k-l)*t + k*w-l*v
                        expanded_trace += sum(weight*trace[(r-index) % q]
                                              for r, weight in enumerate(product_coeffs))
    assert expanded_trace == trace[0] * direct
    return len(mask)**2 * len(targets) * len(endpoints)**2


def count_with_bitmap(binary, power, targets):
    result = subprocess.run([str(binary), str(power), *map(str, targets)],
                            capture_output=True, text=True, check=True)
    rows = [tuple(map(int, line.split())) for line in result.stdout.splitlines()]
    assert [t for t, _ in rows] == list(targets)
    return dict(rows)


def check_large_pairs():
    source = Path(__file__).resolve().with_name("count_central_prime_pairs.cpp")
    with TemporaryDirectory() as directory:
        binary = Path(directory) / "count-central-pairs"
        subprocess.run(["c++", "-O3", "-std=c++20", "-Wall", "-Wextra", str(source),
                        "-o", str(binary)], check=True)
        small = [*range(4, 604, 2), 4094, 4096, 4098, 8190]
        primes = set(primes_through(max(small)))
        for power in (1, 3, 6, 8):
            counts = count_with_bitmap(binary, power, small)
            for t in small:
                lo = max(3, 2**power)
                assert counts[t] == sum(t-p in primes for p in primes if lo <= p <= t-lo)
        print(f"bitmap vs ordinary prime enumeration: {4*len(small):,} counts")

        w = 6
        targets = sorted({n + 12*j*j + v for n in (w**12, w**12+2)
                          for j in range(9) for v in (0, w)})
        power = 27
        counts = count_with_bitmap(binary, power, targets)
        small_primes = primes_through(isqrt(max(targets))+1)
        twin_upper = prod(1-Fraction(1, (p-1)**2) for p in small_primes if 2 < p <= 31)
        ratios = []
        for t in targets:
            upper = upper_singular_series(t, small_primes, twin_upper)
            ratio = counts[t] * Fraction(56*power, 81)**2 / (t*upper)
            assert ratio > Fraction(5, 8), (t, ratio)
            ratios.append((ratio, t))
        ratio, t = min(ratios)
        floor = ratio.numerator*10**6 // ratio.denominator
        print(f"W=6: {len(targets)//2} original pairs; minimum certified ratio "
              f"in [{floor},{floor+1}]/10^6 at T={t}, {counts[t]:,} ordered central pairs")
        for t in (w**12, w**12+w, w**12+2, w**12+2+w):
            print(f"anchor T={t}, ordered pairs with p,r >= 2^{power}: {counts[t]}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--large", action="store_true", help="also count true pairs at W^12 for W=6")
    args = parser.parse_args()
    check_shifted_grid()
    checks = sum(check_fourier_variance(q, 4, [214+12*j*j for j in range(7)], w)
                 for q in (12, 15, 20, 24, 30) for w in (0, 2, 6))
    print(f"two-frequency identity: {checks:,} term/endpoint choices, verified by exact traces")
    if args.large:
        check_large_pairs()
