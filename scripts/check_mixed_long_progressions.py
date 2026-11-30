"""H's finite check (#1726), with J's independent factor-table verification.

Run python3 -B scripts/check_mixed_long_progressions.py in this repository.
Each label is generated from integers in the preassigned intervals.
"""
from bisect import bisect_left
from fractions import Fraction
from functools import cache
from math import isqrt, prod

from check_common_half_shift import prime_interval, primes_through
from check_mod9_signed_prime_tables import SCALE, log_bounds, totient_factor, trial_factors
from check_upper_gate_union import ceil_root


BASE = 2**24 + (8 - 2**24) % 30
STARTS = range(BASE, BASE + 30*1024, 30)
OUTER_LO, OUTER_HI = 2**22, 2**22 + 2**17
CENTRAL_LO = BASE // 2 - BASE // 1024
LAST = STARTS[-1] + 2
CENTRAL_HI = LAST // 2 + LAST // 1024 + 1


def least_factors(lo, hi):
    least = list(range(lo, hi))
    for p in reversed(primes_through(isqrt(hi - 1))):
        start = max(p*p, lo + (-lo) % p)
        least[start-lo::p] = [p] * len(range(start, hi, p))
    return least


@cache
def central_tables(first, stop, shallow, low, middle, high):
    least = least_factors(first, stop)
    prime = bytes(p == x for x, p in enumerate(least, first))
    rough = bytes(p >= shallow for p in least)
    bands = []
    primes = primes_through((stop - 1) // low)
    for a, b in ((low, middle), (middle, high)):
        # Enumerate semiprimes independently and compare every row to trial division.
        assert (b - 1)**2 < first and a**3 > stop
        products = bytearray(len(least))
        for p in primes[bisect_left(primes, a):bisect_left(primes, b)]:
            i = bisect_left(primes, (first + p - 1) // p)
            j = bisect_left(primes, (stop + p - 1) // p)
            for q in primes[i:j]:
                products[p*q - first] = 1
        assert products == bytes(a <= p < b for p in least)
        bands.append(products)
    return prime, rough, *bands


@cache
def local_density(cutoff, divisors):
    return prod(Fraction(p - 1 - (p not in divisors), p) for p in primes_through(cutoff - 1))


def hits(left, right):
    overlap = left & right
    return overlap.to_bytes((overlap.bit_length() + 7) // 8, "little").count(1)


def central_counts(t, axis_lo, axis_hi):
    stop = t // 2
    start = stop - t // 1024
    cutoffs = [ceil_root(t**p, q) for p, q in ((13, 40), (7, 20), (2, 5), (9, 20))]
    left, right = [], []
    for flags in central_tables(axis_lo, axis_hi, *cutoffs):
        left.append(int.from_bytes(flags[start-axis_lo:stop-axis_lo], "little"))
        right.append(int.from_bytes(flags[t-stop+1-axis_lo:t-start+1-axis_lo], "big"))
    p, q, low, high = left
    pp, qq, lower, higher = right
    mixed = hits(low, higher) + hits(high, lower)
    rows = max(0, hits(p, qq) + hits(q, pp) - hits(q, qq) + mixed)
    assert rows <= hits(p, pp)
    divisors = tuple(p for p in trial_factors(t) if p < cutoffs[0])
    model = (stop - start) * local_density(cutoffs[0], divisors)
    four = mixed + hits(low, lower) + hits(high, higher)
    return mixed, model, rows, four


def central_certificate(t):
    return central_counts(t, CENTRAL_LO, CENTRAL_HI)[:3]


def two_order_weight(x, y):
    return 2 * log_bounds(x)[0] * log_bounds(y)[0] // SCALE**2


def prime_flags(lo, hi):
    flags = bytearray(hi - lo)
    for p in prime_interval(lo, hi, primes_through(isqrt(hi - 1))):
        flags[p - lo] = 1
    return flags


def lower_decimal(value, places=7):
    whole, fractional = divmod(int(value * 10**places), 10**places)
    return f"{whole}.{fractional:0{places}d}"


def main():
    first_y = BASE - OUTER_HI + 1
    assert OUTER_HI <= first_y and OUTER_HI <= CENTRAL_LO
    axis = int.from_bytes(prime_flags(OUTER_LO, OUTER_HI), "little")
    partners = prime_flags(first_y, LAST - OUTER_LO + 1)
    exterior_weight = two_order_weight(OUTER_LO, first_y)
    central_weight = two_order_weight(CENTRAL_LO, BASE // 2)
    assert exterior_weight == 498
    groups = {g: [] for g in ("lower", "upper", "either", "both", "sum")}
    wheel_starts = wheel_joint = wheel_both = 0
    for n in STARTS:
        ends = [central_certificate(t) for t in (n, n + 2)]
        bad = [40 * mixed < model for mixed, model, _ in ends]
        sum_bad = sum(40*mixed - model for mixed, model, _ in ends) < 0
        ratio = []
        for t in (n, n + 2):
            offset = t - OUTER_HI + 1 - first_y
            reflected = int.from_bytes(partners[offset:offset+OUTER_HI-OUTER_LO], "big")
            pairs = hits(axis, reflected)
            ratio.append(Fraction(400 * exterior_weight * pairs, t) / totient_factor(t))
        assert min(ratio) > 1
        if n % 210 == 8:
            wheel_starts += 1
            wheel_joint += sum_bad
            wheel_both += all(bad)
        rows = sum(row for _, _, row in ends)
        kappa = rows / sum(model for _, model, _ in ends)
        if any(bad):
            assert rows * central_weight * 90000 > 2 * n
        weakest = min(zip(ratio, (n, n + 2)))
        for g, qualifies in zip(groups, (bad[0], bad[1], any(bad), all(bad), sum_bad)):
            if qualifies:
                groups[g].append((weakest, (kappa, n)))
        if all(bad) and len(groups["both"]) == 1:
            assert n == 16777568
            assert [(mixed, rows) for mixed, _, rows in ends] == [(6, 58), (5, 74)]
    assert [len(records) for records in groups.values()] == [221, 173, 353, 41, 114]
    for g, records in groups.items():
        (ratio, t) = min(record[0] for record in records)
        print(f"{g:5} {len(records):3} starts, weakest own /400 > {lower_decimal(ratio)} at T={t}")
    kappa, n = min(record[1] for record in groups["either"])
    ratio, t = min(record[0] for record in groups["either"])
    assert n == 16805198 and kappa > Fraction(".1774608")
    assert t == 16779128 and ratio > Fraction("3.8511056")
    print("Smallest kappa among 353 starts >", lower_decimal(kappa), "at N =", n)
    print("1024 starts, 2048 own /400 passes, 353 central passes among either-side failures, 0 old double lows.")
    assert (wheel_starts, wheel_joint, wheel_both) == (146, 11, 3)
    print(f"N=8 mod 210: {wheel_starts} starts, {wheel_joint} joint mixed failures, "
          f"{wheel_both} failing at both ends, 0 old double lows (all endpoints qualified).")


if __name__ == "__main__":
    main()
