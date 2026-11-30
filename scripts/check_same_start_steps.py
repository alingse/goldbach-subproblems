"""Count unordered prime pairs on one prescribed subinterval of C's z=11, i=0 start."""

from math import gcd, isqrt, prod

from check_common_half_shift import primes_through
from check_opposite_divisor_witnesses import prime_segment


def prime_by_miller_rabin(n):
    """Deterministic below 2^64 with the first twelve prime bases."""
    assert 2 <= n < 2**64
    bases = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    if any(n % p == 0 for p in bases):
        return n in bases
    odd = n - 1
    shifts = 0
    while odd % 2 == 0:
        odd //= 2
        shifts += 1
    for base in bases:
        value = pow(base, odd, n)
        if value in (1, n - 1):
            continue
        for _ in range(shifts - 1):
            value = value * value % n
            if value == n - 1:
                break
        else:
            return False
    return True


def main():
    primorial = prod(primes_through(11))
    p = primorial
    while not prime_by_miller_rabin(p):
        p += 1
    n = primorial * (3 * p)**3 + 8
    steps = (2, 6, 10, 14)
    lo = (n + 1023) // 1024
    stop = lo + 100_000
    assert 800 * (stop - 1) < n and 2 * stop < n
    base = primes_through(isqrt(n + max(steps)))
    low = prime_segment(lo, stop - 1, base)
    high_lo = n - (stop - 1)
    high = prime_segment(high_lo, n + max(steps) - lo, base)
    sieve_heads = [lo + i for i, flag in enumerate(low) if flag]
    check_heads = [x for x in range(lo, stop) if prime_by_miller_rabin(x)]
    assert sieve_heads == check_heads
    print(f'P={primorial} p={p} N={n} interval=[{lo},{stop}) prime_heads={len(sieve_heads)}')
    counts = {}
    for step in (0, *steps):
        target = n + step
        sieve_rows = [x for x in sieve_heads if high[target - x - high_lo]]
        check_rows = [x for x in check_heads if prime_by_miller_rabin(target - x)]
        assert sieve_rows == check_rows
        counts[step] = len(sieve_rows)
    print('W W^12 gcd(N,W) lower_pairs upper_pairs two_end_sum')
    for step in steps:
        assert step % 2 == 0 and step**12 <= n
        assert all(step % (d*d) for d in range(2, isqrt(step) + 1))
        print(step, step**12, gcd(n, step), counts[0], counts[step], counts[0] + counts[step])


if __name__ == '__main__':
    main()
