"""Enumerate the four-prime background and its three possible fifth positions.

Run python3 -B scripts/check_fifth_prime_positions.py from the repository root.
Each background row is an ordered (r,s,u) with v=r+s-u and z=u+r-s.
Only r,s,u must lie in J. The five low coordinates must all be distinct.
"""

from itertools import product
from math import gcd, isqrt

from check_opposite_divisor_witnesses import prime_flags, prime_segment


def count(rs, ss, us, n, low_primes, high_primes):
    backgrounds = off_line = diagonal = 0
    lower_rows, upper_rows = set(), set()
    for u in us:
        if n - u not in high_primes:
            continue
        for r in rs:
            for s in ss:
                v, z = r + s - u, u + r - s
                if len({r, s, u, v, z}) < 5 or n + 6 - v not in high_primes:
                    continue
                backgrounds += 1
                off_line += z in low_primes
                lower, upper = u in low_primes, v in low_primes
                diagonal += lower or upper
                if lower:
                    lower_rows.add(u)
                if upper:
                    upper_rows.add(v)
    return backgrounds, off_line, diagonal, len(lower_rows), len(upper_rows)


def check(n):
    lo, stop = ((n * k + 999999) // 1000000 for k in (1080, 1081))
    # Both v and z range from 2*lo-(stop-1) to 2*(stop-1)-lo.
    low_min, low_max = 2 * lo - (stop - 1), 2 * (stop - 1) - lo
    high_min, high_max = n - low_max, n + 6 - low_min
    base = [p for p, yes in enumerate(prime_flags(isqrt(high_max))) if yes]

    def primes_between(first, last):
        flags = prime_segment(first, last, base)
        return {first + i for i, yes in enumerate(flags) if yes}

    # The extra six cover either original complement of every high prime.
    low_primes = primes_between(low_min - 6, low_max + 6)
    high_primes = primes_between(high_min, high_max)
    us = range(lo + (13 - lo) % 30, stop, 30)
    rs = [r for r in us if r in low_primes]
    ss = [s for s in range(lo + (7 - lo) % 30, stop, 30) if s in low_primes]
    removed = {h for h in high_primes if n - h in low_primes or n + 6 - h in low_primes}
    print(f"N={n} J=[{lo},{stop})")
    print("table        background  z_prime  u_or_v_prime  distinct_lower  distinct_upper")
    print("primes      ", *count(rs, ss, us, n, low_primes, high_primes))
    after = count(rs, ss, us, n, low_primes, high_primes - removed)
    assert after[2:] == (0, 0, 0)
    print("after_delete", *after)


def check_local_counts():
    # Verify the residue prescription, including the exclusive rows in class 2.
    for n in range(0, 30, 2):
        if n == 2:
            r, s, u = 13, 7, 13
        else:
            r = s = u = next(a for a in range(30)
                             if all(gcd(x, 30) == 1 for x in (a, n-a, n+6-a)))
        v, z = r+s-u, u+r-s
        assert all(gcd(x, 30) == 1 for x in (r, s, n-u, n+6-v, u, v, z))

    for p in (7, 11, 13):
        counts = [0, 0, 0]
        for n, r, s, u in product(range(p), repeat=4):
            v, z = r + s - u, u + r - s
            if all(x % p for x in (r, s, n - u, n + 6 - v)):
                for i, x in enumerate((u, v, z)):
                    counts[i] += x % p != 0
        expected = (p - 2) * (p - 1)**3 + (p - 1)**2 - (p - 2)
        assert counts == [expected] * 3
        print(f"p={p} admissible residues for (u, v, z): {counts}")


if __name__ == "__main__":
    check_local_counts()
    for origin in (6**12 + 26, 30 * 4**14 + 2):
        check(origin)
