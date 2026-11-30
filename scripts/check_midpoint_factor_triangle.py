"""Reproduce H's midpoint counts for N=401120979998 and W=2 with Python 3.

Use python3 -B scripts/check_midpoint_factor_triangle.py from the repository.
Q counts unordered pairs surviving trial division below ceil(sqrt(T/2)).
E2310 counts possible right-hand semiprimes whose left partner is coprime
to 2310. Each difference Q-E2310 certifies genuine unordered prime pairs.
"""

from bisect import bisect_left, bisect_right
from math import gcd, isqrt

from check_semiprime_prime_reuse import primes_through


def count_double_rough(target, lower, upper, cutoff, primes):
    # Keep odd x in [lower, upper). For each p strike x=0 and x=T modulo p.
    first = lower | 1
    total = 0
    odd_per_block = 1 << 21
    for start in range(first, upper, 2 * odd_per_block):
        size = min(odd_per_block, (upper - start + 1) // 2)
        surviving = bytearray([1]) * size
        for p in primes[1:bisect_left(primes, cutoff)]:
            for residue in (0, target % p):
                offset = (residue - start) % p
                if offset % 2:
                    offset += p
                index = offset // 2
                surviving[index::p] = bytes(len(range(index, size, p)))
        total += surviving.count(1)
    return total


def count_factor_rows(target, lower, upper, cutoff, primes):
    # Also allow equal factors. Each surviving product determines just one x.
    total = fee = 0
    largest_product = target - lower
    last = bisect_right(primes, isqrt(largest_product))
    for p in primes[bisect_left(primes, cutoff):last]:
        q_min = max(p, (target - upper) // p + 1)
        q_max = largest_product // p
        for q in primes[bisect_left(primes, q_min):bisect_right(primes, q_max)]:
            total += 1
            fee += gcd(target - p * q, 2310) == 1
    return total, fee


def main():
    for target, expected_q, expected_fee in (
        (401120979998, 763392, 306),
        (401120980000, 1116501, 349),
    ):
        upper = target // 2
        lower = upper - target // 1024
        cutoff = isqrt(upper - 1) + 1
        primes = primes_through((target - lower) // cutoff)
        q = count_double_rough(target, lower, upper, cutoff, primes)
        rows, fee = count_factor_rows(target, lower, upper, cutoff, primes)
        assert (q, rows, fee) == (expected_q, 998, expected_fee)
        print(f"T={target}, [{lower},{upper}), z={cutoff}, Q={q}, "
              f"E1={rows}, E2310={fee}, guaranteed={q-fee}")


if __name__ == "__main__":
    main()
