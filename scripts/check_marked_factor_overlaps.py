"""Check the marked-row inequality, its rational cost, and actual prime rows."""

import argparse
from bisect import bisect_left, bisect_right
from fractions import Fraction as F
from math import comb, factorial, isqrt, prod


def moments(hist):
    return [sum(n * comb(j, k) for j, n in enumerate(hist)) for k in range(5)]


def check_counts(hist):
    m = moments(hist)
    assert hist[0] == m[0] - m[1] + m[2] - m[3] + m[4]
    lower = m[0] - m[1] + F(2, 3) * m[2] - hist[4]
    assert hist[0] == lower + F(hist[2], 3)
    return m


def check_budget():
    for j in range(5):
        check_counts([int(i == j) for i in range(5)])
    top = F(41, 200)
    deficit = 5 * top - 1
    products = []
    for k in range(1, 6):
        axes = [top - deficit / k] * k + [top] * (5 - k)
        assert sum(axes) == 1
        products.append(prod(axes) * axes[-1])
    assert min(products) == F(1, 5) ** 6
    volume = deficit**4 / (factorial(4) * factorial(5))
    cost = 4 * volume / min(products)
    assert cost == F(5, 589824)
    assert F(".004309") - cost > F(".00430")
    print(f"Ordered simplex cost <= {cost}")


def primes_up_to(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = bytes(2)
    for n in range(2, isqrt(limit) + 1):
        if flags[n]:
            flags[n*n::n] = bytes((limit - n*n) // n + 1)
    return [p for p in range(2, limit + 1) if flags[p]]


def first_at_least_power(n, power):
    """Smallest integer k with k >= n**power, including equality."""
    a, b = power.numerator, power.denominator
    value = n**a
    lo, hi = 0, 1 << ((value.bit_length() + b - 1) // b)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid**b < value:
            lo = mid
        else:
            hi = mid
    return hi


def check_four_factor_witness():
    x_primes = [23, 29, 31, 37, 41]
    y_primes = [307, 359, 439]
    assert set(x_primes + y_primes) <= set(primes_up_to(439))
    x, y = prod(x_primes), prod(y_primes)
    s = x + y
    assert s == 79750516 and s % 12 == 4 and s - 2 <= 4*x <= 2*(s - 2)
    assert x_primes[0] >= first_at_least_power(s, F(".17"))
    assert first_at_least_power(s, F(".198")) <= 41 < first_at_least_power(s, F(".205"))
    assert y_primes[0] >= first_at_least_power(s, F(".205"))
    print(f"j=4 witness: {s} = {x} + {y}, marked prime 41")


def check_endpoint(s, mark_limit):
    """Enumerate increasing prime triples and cross-check the selected least factor."""
    assert s % 12 == 4
    n = s - 2
    y_lo = s - n // 2
    y_hi = s - (n + 3) // 4
    y_min_prime = first_at_least_power(s, F(".205"))
    primes = primes_up_to(y_hi // y_min_prime**2)
    z = first_at_least_power(s, F(".17"))
    mark_lo = first_at_least_power(s, F(".198"))
    mark_hi = first_at_least_power(s, mark_limit)
    small = primes[:bisect_left(primes, z)]
    below_marks = primes[:bisect_left(primes, mark_hi)]
    marks = below_marks[bisect_left(below_marks, mark_lo):]
    assert marks
    bad = {r: [p for p in below_marks if z <= p < r] for r in marks}
    band_lo = first_at_least_power(s, F(".39625"))
    band_hi = first_at_least_power(s, F(".406"))
    # The excluded band is closed at the right, including an exact integer endpoint.
    if band_hi**500 > s**203:
        band_hi -= 1
    hists = [[0] * 5 for _ in range(2)]
    direct = [0, 0]
    for i in range(bisect_left(primes, y_min_prime), len(primes)):
        a = primes[i]
        if a**3 > y_hi:
            break
        for j in range(i + 1, len(primes)):
            b = primes[j]
            if a*b*b > y_hi:
                break
            ab = a*b
            lo = max(j + 1, bisect_left(primes, (y_lo + ab - 1) // ab))
            hi = bisect_right(primes, y_hi // ab)
            for v in primes[lo:hi]:
                x = s - ab*v
                divisors = [r for r in marks if x % r == 0]
                if not divisors:
                    continue
                off_band = all(not band_lo <= p <= band_hi for p in (a, b, v))
                least = next(p for p in below_marks if x % p == 0)
                if least >= mark_lo:
                    direct[0] += 1
                    direct[1] += off_band
                for r in divisors:
                    m = x // r
                    if any(m % p == 0 for p in small):
                        continue
                    count = sum(m % p == 0 for p in bad[r])
                    hists[0][count] += 1
                    if off_band:
                        hists[1][count] += 1
    for name, hist, total in zip(("full", "off band"), hists, direct):
        assert hist[0] == total
        print(f"S={s} r<S^({mark_limit}) {name}: j={hist}, M={check_counts(hist)}")
    return hists


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--large", action="store_true", help="include two 80-million-endpoint counts")
    args = parser.parse_args()
    check_budget()
    check_four_factor_witness()
    small = check_endpoint(393_220, F(".205"))
    assert small == [[52, 6, 0, 0, 0], [49, 6, 0, 0, 0]]
    if args.large:
        full = check_endpoint(80_000_008, F(".205"))
        assert full == [[3816, 503, 22, 1, 1], [3511, 465, 20, 1, 1]]
        narrow = check_endpoint(80_000_008, F(".1999"))
        assert narrow == [[1975, 257, 5, 1, 0], [1817, 241, 5, 1, 0]]
