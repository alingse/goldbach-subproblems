"""Test even squarefree steps up to log N on the prescribed original strips.

By default, also check the previously specified first residue-2 mod-30
origin above 14^12. All acceptance decisions use enclosing rational log
weights. No computed Goldbach table or out-of-repository data is needed.
"""

from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, prod

from check_mod9_signed_prime_tables import SCALE, log_bounds, trial_factors
from check_opposite_divisor_witnesses import prime_flags
from check_two_step_strip_choices import STRIPS, strip


def menu(n):
    floor_lo, floor_hi = (bound // SCALE for bound in log_bounds(n))
    assert floor_lo == floor_hi
    return [w for w in range(2, floor_lo+1, 2)
            if all(w % (p * p) for p in range(2, isqrt(w)+1))]


def odd_segment(left, right, primes):
    """One byte per odd integer on the closed interval with odd endpoints."""
    size = (right-left)//2 + 1
    flags = bytearray([1]) * size
    for p in primes:
        if p == 2:
            continue
        if p*p > right:
            break
        start = max(p*p, left + (-left % p))
        if start % 2 == 0:
            start += p
        i = (start-left)//2
        if i < size:
            flags[i::p] = bytes((size-1-i)//p+1)
    return flags


def local_factor(n, w):
    return prod(Fraction(p, p-1) for p in set(trial_factors(gcd(n, w))))


def scan_origin(n, steps, primes):
    limits = {name: strip(n, name) for name in STRIPS}
    split = sorted({a for ab in limits.values() for a in ab})
    masses = {name: Counter() for name in STRIPS}
    ends = [0, *steps]
    high_shift = max(steps)
    for a, b in zip(split, split[1:]):
        names = [name for name, (lo, hi) in limits.items() if lo <= a < hi]
        for block in range(a, b, 4_000_000):
            left = block | 1
            right = min(b, block+4_000_000) - 1
            if right % 2 == 0:
                right -= 1
            if left > right:
                continue
            low = int.from_bytes(odd_segment(left, right, primes), "little")
            high_rows = odd_segment(n-right, n+high_shift-left, primes)
            high = int.from_bytes(high_rows[::-1], "little")
            for h in ends:
                # The i-th low position faces high position i+(high_shift-h)/2.
                matched = low & (high >> (4*(high_shift-h)))
                count = matched.to_bytes((matched.bit_length()+7)//8, "little").count(1)
                for label in names:
                    masses[label][h] += count
    passed = {}
    for name, counts in masses.items():
        lo, stop = limits[name]
        yes = []
        for w in steps:
            # Every individual ordered pair is charged both ways. The lower
            # and upper log factors apply to every smaller addend in this band.
            lower = 0
            upper = 0
            for h in (0, w):
                lower += 2*counts[h]*log_bounds(lo)[0]*log_bounds(n+h-stop+1)[0]
                upper += 2*counts[h]*log_bounds(stop-1)[1]*log_bounds(n+h-lo)[1]
            gate = Fraction(n*SCALE**2, 400000) * local_factor(n, w)
            assert lower > gate or upper < gate, (n, name, w, counts, gate)
            if lower > gate:
                yes.append(w)
        passed[name] = yes
    return passed


def base_primes(n):
    return [p for p, valid in enumerate(prime_flags(isqrt(n+100))) if valid]


def main():
    origins = [6**12+26+30*j for j in range(256)]
    small_primes = base_primes(origins[-1])
    steps = menu(origins[0])
    totals = {name: Counter() for name in STRIPS}
    histogram = {name: Counter() for name in STRIPS}
    for n in origins:
        assert menu(n) == steps
        allowed = [w for w in steps if w**12 <= n]
        assert allowed == [2, 6]
        passed = scan_origin(n, steps, small_primes)
        for name, yes in passed.items():
            totals[name]["legal"] += any(w in allowed for w in yes)
            totals[name]["without twelfth-power cutoff"] += bool(yes)
            histogram[name][len(yes)] += 1
    assert [totals[name]["legal"] for name in STRIPS] == [0, 46, 164]
    print("256 small origins, log menu", steps, "legal menu", allowed)
    for name in STRIPS:
        print(name, dict(totals[name]), "success-count distribution", dict(sorted(histogram[name].items())))
    # Same residue and anchor convention as the previously fixed large point.
    n = 30*((14**12 + 29)//30) + 2
    steps = menu(n)
    allowed = [w for w in steps if w**12 <= n]
    print("large origin", n, "log menu", steps, "legal menu", allowed, flush=True)
    for name, yes in scan_origin(n, steps, base_primes(n)).items():
        print(name, "successful legal", sorted(set(allowed) & set(yes)), "successful relaxed", yes)


if __name__ == "__main__":
    main()
