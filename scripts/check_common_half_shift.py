"""I. Exact finite checks for the common classes of two exterior Goldbach targets."""

from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, isqrt


def primes_through(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for prime in range(2, isqrt(limit) + 1):
        if sieve[prime]:
            start = prime * prime
            sieve[start::prime] = bytes((limit - start) // prime + 1)
    return [n for n in range(2, limit + 1) if sieve[n]]


def prime_interval(lo, hi, primes):
    bits = bytearray(b"\x01")*(hi-lo)
    for p in primes:
        first = max(p*p, ((lo+p-1)//p)*p)
        if first < hi:
            bits[first-lo::p] = bytes(1+(hi-1-first)//p)
    return [lo+i for i, value in enumerate(bits) if value and lo+i > 1]


@cache
def mobius(n):
    if n == 1:
        return 1
    for p in range(2, n+1):
        if n % p == 0:
            return 0 if (n//p) % p == 0 else -mobius(n//p)


@cache
def ramanujan(q, n):
    common = gcd(q, n)
    return sum(r*mobius(q//r) for r in range(1, common+1) if common % r == 0)


def check_model():
    numerators = prefixes = 0
    for g in range(2, 43, 2):
        if mobius(g) == 0:
            continue
        units = [b for b in range(1, g) if gcd(b, g) == 1]
        center = 5009
        for q in range(1, 17):
            roots = [ramanujan(q, j) for j in range(q)]
            fibers = {b: [j for j in range(q) if gcd(g*j + b, q) == 1] for b in units}
            for b in units:
                partner = g - b
                carry, residue = divmod(b + partner, g)
                assert (carry, residue) == (1, 0)
                for m in range(1, q + 1):
                    for index in (center - m, center + m):
                        actual = sum(roots[(j + k + carry - index) % q]
                                     for j in fibers[b] for k in fibers[partner])
                        expected = mobius(q)**2 * roots[g*index % q] if gcd(q, g) == 1 else 0
                        assert actual == expected, (g, q, b, index)
                        numerators += 1
        for m in range(1, 18):
            for target in (g*(center - m), g*(center + m)):
                series = Fraction(0)
                for q in range(1, 49):
                    if gcd(g, q) == 1 and mobius(q):
                        phi_q = sum(gcd(a, q) == 1 for a in range(q))
                        series += Fraction(ramanujan(q, target % q), phi_q**2)
                    assert series > Fraction(1, 3), (g, target, q, series)
                    prefixes += 1
    print("per-class Farey numerators", numerators, "positive series prefixes", prefixes)


def check_signs_and_intersections():
    vectors = masks = 0
    for size in range(1, 9):
        # A complex error is a pair of integers. No floating point enters the sum.
        for row in range(1, 10):
            errors = [((row + 3*i) % 11 - 5, (row*i + 1) % 7 - 3) for i in range(size)]
            total = 0
            for signs in product((-1, 1), repeat=size):
                real = sum(s*a for s, (a, _) in zip(signs, errors))
                imag = sum(s*b for s, (_, b) in zip(signs, errors))
                total += real**2 + imag**2
                vectors += 1
            assert total == (1 << size) * sum(a*a + b*b for a, b in errors)

        counts = [bin(mask).count("1") for mask in range(1 << size)]
        for left_bad in range(1 << size):
            for right_bad in range(1 << size):
                bad = counts[left_bad | right_bad]
                good = size - bad
                if good < (size + 1) // 2:
                    assert 2*bad >= size
                    assert 2*(counts[left_bad] + counts[right_bad]) >= size
                masks += 1
    print("signed vectors", vectors, "paired failure masks", masks)


def check_prime_example():
    g = 6
    shift = 6
    center = shift**12 + shift
    units = (1, 5)
    targets = (center - shift, center + shift)
    assert mobius(shift) and all(gcd(n, shift) == g for n in (targets[0], center))
    assert shift**12 <= targets[0] and (shift + 1)**12 + shift + 1 > center
    first_j = (center + 3*g - 1) // (3*g)
    stop_j = first_j + 1_000_000
    assert 12*g*(stop_j - 1) <= 5*center
    first, stop = g*first_j, g*stop_j
    assert all(n <= 4*first and 2*(stop - 1) <= n for n in targets)
    primes = primes_through(isqrt(max(targets)))
    counts = {n: dict.fromkeys(units, 0) for n in targets}
    for lo in range(first, stop, 300_000):
        hi = min(lo + 300_000, stop)
        partners = set(prime_interval(min(targets) - (hi - 1), max(targets) - lo + 1, primes))
        for p in prime_interval(lo, hi, primes):
            for n in targets:
                if n - p in partners:
                    counts[n][p % g] += 1

    threshold = Fraction(center*g, 1000*len(units)**2)
    for n in targets:
        # log(2) > 2/3, and every logarithm here has a certified power-of-two lower bound.
        p_exponent = first.bit_length() - 1
        partner_exponent = (n - (stop - 1)).bit_length() - 1
        pair_weight = Fraction(4*p_exponent*partner_exponent, 9)
        for b in units:
            count = counts[n][b]
            lower = count * pair_weight
            assert lower > threshold, (n, b, lower, threshold)
            print("target", n, "class", b, "pairs", count, "weight >", lower)
    print("T", center, "W", shift, "common classes", units, "threshold", threshold)


if __name__ == "__main__":
    check_model()
    check_signs_and_intersections()
    check_prime_example()
