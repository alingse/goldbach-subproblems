"""Witness both endpoints at the all-zero hexadecimal centres for d = 8, 9, 10.

Run python3 -B scripts/check_zero_digit_centres.py from the repository root.
The reported heads form an inclusive interval inside both original half-open bands.
Each count is a lower bound from the prefix scanned when both thresholds first pass.
"""

import argparse
from hashlib import sha256
from math import gcd, isqrt, prod
from struct import pack

from check_opposite_divisor_witnesses import prime_flags, prime_segment


SMALL = (7, 11, 13, 17, 19, 23, 29, 31)
WHEEL = prod(SMALL)


def mr_prime(n):
    """Seven-base bound of Jaeschke, https://cr.yp.to/bib/1993/jaeschke.pdf."""
    assert 17 < n < 341550071728321 and n % 2 == 1
    odd = n - 1
    shifts = 0
    while odd % 2 == 0:
        shifts += 1
        odd //= 2
    for a in (2, 3, 5, 7, 11, 13, 17):
        y = pow(a, odd, n)
        if y in (1, n - 1):
            continue
        for _ in range(shifts - 1):
            y = y * y % n
            if y == n - 1:
                break
        else:
            return False
    return True


def check(d, chunk):
    n = 6 * 16**d + 2
    targets = (n, n + 6)
    # For p < stop, both p < T/800 and 1024*p >= T hold at both ends.
    lo = (targets[1] + 1023) // 1024
    stop = (n + 799) // 800
    assert 6**12 <= n and gcd(n, 6) == 2 and 2 * stop < n
    # Every row occurs in two orders. log(2) > 2*(1/3 + (1/3)^3/3) = 56/81.
    p_bits = lo.bit_length() - 1
    r_bits = (n - stop + 1).bit_length() - 1
    weight = 2 * p_bits * r_bits * 56**2 // 81**2
    counts = [0, 0]
    digest = [sha256(), sha256()]
    primes = [p for p, bit in enumerate(prime_flags(isqrt(n + 6))) if bit]
    for start in range(lo, stop, chunk):
        end = min(start + chunk, stop) - 1
        heads = prime_segment(start, end, primes)
        left = n - end
        partners = prime_segment(left, n + 6 - start, primes)
        offset = heads.find(b"\x01")
        while offset >= 0:
            p = start + offset
            r = n - p
            use = (partners[r - left], partners[r + 6 - left])
            if any(use) and gcd(r - 6, WHEEL) > 1 and gcd(r + 12, WHEEL) > 1:
                witnesses = [next(ell for ell in SMALL if outer % ell == 0)
                             for outer in (r - 6, r + 12)]
                assert mr_prime(p) and min(r - 6, r + 12) > max(SMALL)
                for i, yes in enumerate(use):
                    if yes:
                        q = targets[i] - p
                        assert mr_prime(q) and 1024 * p >= targets[i] > 800 * p
                        counts[i] += 1
                        digest[i].update(pack("<QQBB", p, q, *witnesses))
                if all(400000 * count * weight > 2 * t for count, t in zip(counts, targets)):
                    print(f"d={d} N={n} heads=[{lo},{p}] row_weight>{weight}")
                    for t, count, result in zip(targets, counts, digest):
                        print(f"T={t} rows={count} weight>{count * weight} sha256={result.hexdigest()}")
                    return
            offset = heads.find(b"\x01", offset + 1)
    raise ArithmeticError(f"d={d}: exhausted the common band before both thresholds")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chunk", type=int, default=1 << 20)
    args = parser.parse_args()
    if args.chunk <= 0:
        parser.error("--chunk must be positive")
    for digits in (8, 9, 10):
        check(digits, args.chunk)
