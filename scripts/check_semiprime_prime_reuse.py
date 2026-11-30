"""Check H's semiprime coordinates, their translations, and the local sieve roots.

Run with Python 3.8+ from any directory. All factor and threshold tests are
integer tests. Counts of hits are unordered pairs, with a diagonal counted once.
"""

from functools import lru_cache
from math import gcd, isqrt, prod


TEST_SHIFTS = (-12, -6, -2, 0, 2, 6, 12)
SIEVE_PRIMES = (5, 7, 11, 13, 17, 19, 23, 29, 31)


def primes_through(limit):
    sieve = bytearray([1]) * (limit + 1)
    sieve[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes((limit - p*p)//p + 1)
    return [p for p in range(2, limit + 1) if sieve[p]]


def local_checks(t, target, h, atoms):
    delta = target - t
    roots = (0, t, t+h, h-delta)
    determinant = t * (t+h) * (h-delta) * h * (target-h) * target
    count = 0
    for ell in SIEVE_PRIMES:
        if gcd(ell, determinant) != 1:
            continue
        for a in atoms[:3]:
            if a % ell == 0:
                continue
            observed = {v for v in range(ell) if
                        prod((v, t-a*v, t+h-a*v, a*v+delta-h)) % ell == 0}
            predicted = {x * pow(a, -1, ell) % ell for x in roots}
            assert observed == predicted and len(predicted) == 4
            count += 1
    return count


def check(n, step, expected_rows, width=None):
    assert n % 2 == step % 2 == 0 and 2 <= step and step**12 <= n
    assert all(step % (p*p) for p in primes_through(isqrt(step)))
    s = n + step
    left = (n + 3)//4
    right = n//2 if width is None else min(n//2, left + width - 1)
    cap = s + max(TEST_SHIFTS)
    trial = primes_through(isqrt(cap))
    small_primes = set(primes_through(cap)) if s < 10**6 else None

    @lru_cache(maxsize=None)
    def prime(v):
        if v < 2:
            return False
        assert v <= cap
        if small_primes is not None:
            return v in small_primes
        for ell in trial:
            if ell*ell > v:
                break
            if v % ell == 0:
                return False
        return True

    allowed = tuple(h for h in TEST_SHIFTS if abs(h)**12 <= n)
    coordinates, rows = set(), []
    root_tests = root_tests_in_range = 0
    lower_pairs = 0
    for t, other in ((n, s), (s, n)):
        atoms = [a for a in trial if a*a <= t-left and a**200 >= t**41]
        from_p, from_product = {}, {}
        for p in range(left, right+1):
            if not prime(p):
                continue
            if t == n and 2*p < n and prime(n-p):
                lower_pairs += 1
            y = t - p
            for a in atoms:
                if a*a >= y:
                    break
                if y % a == 0 and prime(y//a):
                    from_p[p] = (a, y//a)
                    break
        for a in atoms:
            for b in range(max(a+1, (t-right+a-1)//a), (t-left)//a+1):
                p = t - a*b
                if prime(b) and prime(p):
                    assert p not in from_product
                    from_product[p] = (a, b)
        assert from_p == from_product
        coordinates.update(from_p)
        coordinates.update(v for factors in from_p.values() for v in factors)
        cross = sum(prime(other-p) for p in from_p)
        if step == 2 and n % 6 == 2:
            assert cross == 0
        rows.append((len(from_p), cross))
        for h in TEST_SHIFTS:
            for target in (n, s):
                count = local_checks(t, target, h, atoms)
                root_tests += count
                if h in allowed:
                    root_tests_in_range += count
    assert rows == expected_rows

    print(f"N={n}, W={step}, I=[{left},{right}], rows/cross={rows}")
    for shifts in ((0,), allowed, TEST_SHIFTS):
        vertices = {v+h for v in coordinates for h in shifts if prime(v+h)}
        counts = []
        for t in (n, s):
            hits = {tuple(sorted((q, t-q))) for q in vertices if prime(t-q)}
            if small_primes is not None:
                direct = {(q, t-q) for q in small_primes if 2*q <= t and prime(t-q)
                          and (q in vertices or t-q in vertices)}
                assert direct == hits
            counts.append(len(hits))
        print(f"  h={shifts}, unordered hits at N and N+W={counts}")
    print(f"  local four-root tests: in range={root_tests_in_range}, all seven shifts={root_tests}")
    if width is None:
        # Each unordered central pair counted here has two different orders.
        # log(left) > 8 log(3) > 8, by log(3) = 2 atanh(1/2) > 1.
        phi = n
        remaining = n
        for p in trial:
            if remaining % p:
                continue
            phi -= phi//p
            while remaining % p == 0:
                remaining //= p
        if remaining > 1:
            phi -= phi//remaining
        assert left > 3**8 and 2 * 64 * 400 * lower_pairs * phi > n*n
        print(f"  lower endpoint above NG(N)/400, central witnesses={lower_pairs}")


if __name__ == "__main__":
    check(300000, 2, [(2165, 230), (804, 231)])
    check(300002, 2, [(804, 0), (806, 0)])
    check(6**12+2, 6, [(34, 4), (29, 6)], width=8000)
