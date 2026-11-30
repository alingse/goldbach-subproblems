"""Compare both original endpoints at 32 consecutive indices of each fixed wheel."""

from argparse import ArgumentParser
from bisect import bisect_left, bisect_right
from fractions import Fraction
from math import isqrt, prod

from check_mod9_signed_prime_tables import SCALE, log_bounds
from check_opposite_divisor_witnesses import prime_flags
from check_rough_selected_starts import band


def endpoint_weights(target, common_band, primes, flags):
    left, stop = common_band
    low_full = high_full = low_strip = high_strip = 0
    count_full = count_strip = 0
    for index in range(bisect_right(primes, target // 2)):
        p = primes[index]
        r = target - p
        if not flags[r]:
            continue
        orders = 1 if p == r else 2
        p_low, p_high = log_bounds(p)
        r_low, r_high = log_bounds(r)
        lower = orders * p_low * r_low
        upper = orders * p_high * r_high
        low_full += lower
        high_full += upper
        count_full += orders
        if left <= p < stop:
            low_strip += lower
            high_strip += upper
            count_strip += orders

    # Count in the other direction on the full interval, and by low index on the strip.
    ordered_count = sum(flags[target - p] for p in primes[:bisect_left(primes, target)])
    strip_count = sum(flags[target - p] for p in primes[bisect_left(primes, left):bisect_left(primes, stop)])
    assert ordered_count == count_full and 2 * strip_count == count_strip
    return ((low_full, high_full), (low_strip, high_strip))


def strip_weights(target, heads, flags, residue=None):
    lower = upper = 0
    for p in heads:
        if flags[target - p] and (residue is None or p % 30 == residue):
            p_lo, p_hi = log_bounds(p)
            r_lo, r_hi = log_bounds(target - p)
            lower += 2 * p_lo * r_lo
            upper += 2 * p_hi * r_hi
    return lower, upper


def ratio_text(lower, upper):
    unit = 10**8
    return f"[{(unit * lower).__floor__()}/{unit}, {(unit * upper).__ceil__()}/{unit}]"


def below_four_thirds(weight, endpoint):
    threshold = 4 * endpoint * SCALE**2
    assert 3 * weight[1] < threshold or 3 * weight[0] > threshold
    return 3 * weight[1] < threshold


def check(z, power, show_rows):
    wheel = prod(p for p in range(8, z + 1) if all(p % d for d in range(2, p)))
    a = 10 * pow(wheel, -1, 210) % 210
    modulus = 210 * wheel
    origin = 210 * wheel**power + a * wheel - 2
    targets = [origin + j * modulus for j in range(32)]
    flags = prime_flags(targets[-1] + 2)
    primes = [n for n, prime in enumerate(flags) if prime]
    print(f"z={z} d={wheel} power={power} M={origin} q={modulus} j=0..31")
    # Use the same fixed integer band for all indices and for both endpoints.
    # A rational upper bound for log(z) rounds the strip width downward.
    length = isqrt((7 * origin)**2 * SCALE // (25600**2 * log_bounds(z)[1]))
    start = band(origin + 32 * modulus + 2)[0]
    # The quadratic finite example can reach the right edge before the requested width.
    end = min(start + length, band(origin)[1])
    assert end > start
    heads = primes[bisect_left(primes, start):bisect_left(primes, end)]
    print("fixed contracted strip", start, end, "requested length", length, "actual", end - start)
    ratios = [[], []]
    upper_residue_pass = lower_full_strip_pass = upper_wins = 0
    rescued = []
    full_lower_under = []
    full_upper_over = []
    for j, n in enumerate(targets):
        assert n % 210 == 8 and (n + 2) % wheel == 0 and 2**12 <= n
        low = endpoint_weights(n, band(n), primes, flags)
        high = endpoint_weights(n + 2, band(n), primes, flags)
        if below_four_thirds(low[0], n):
            full_lower_under.append(j)
        if not below_four_thirds(high[0], n + 2):
            full_upper_over.append(j)
        contracted_low = strip_weights(n, heads, flags)
        contracted_high = strip_weights(n + 2, heads, flags)
        upper_class = strip_weights(n + 2, heads, flags, 23)
        assert (contracted_high[0] > contracted_low[1]
                or contracted_low[0] > contracted_high[1]
                or contracted_high == contracted_low == (0, 0))
        upper_wins += contracted_high[0] > contracted_low[1]
        gate = Fraction(n * SCALE**2, 200000)
        assert not contracted_low[0] < gate <= contracted_low[1]
        assert not upper_class[0] < gate <= upper_class[1]
        lower_full_strip_pass += contracted_low[0] >= gate
        upper_residue_pass += upper_class[0] >= gate
        if contracted_low[1] < gate <= upper_class[0]:
            rescued.append((j, n))
            upper_heads = [p for p in heads if p % 30 == 23 and flags[n + 2 - p]]
            assert contracted_low == (0, 0) and low[0][0] >= gate
            print("strip recovery", j, n, "upper prime pairs",
                  [(p, n + 2 - p) for p in upper_heads],
                  "certified gate multiples (upper strip, full lower)",
                  upper_class[0] // gate, low[0][0] // gate)
        for k, ((low_min, low_max), (high_min, high_max)) in enumerate(zip(low, high)):
            assert low_min > 0
            bounds = Fraction(high_min, low_max), Fraction(high_max, low_min)
            assert bounds[0] > 1 or bounds[1] < 1
            ratios[k].append(bounds)
        if show_rows:
            print(j, n, *(ratio_text(*rows[j]) for rows in ratios))
    print("contracted strip: lower all classes, upper class 23 at parent gate",
          lower_full_strip_pass, upper_residue_pass, "of 32")
    print("contracted: upper wins", upper_wins, "upper alone while lower below", rescued)
    joint = sorted(set(full_lower_under).intersection(full_upper_over))
    print("full four-thirds test: lower below, upper above, both on same j",
          len(full_lower_under), len(full_upper_over), len(joint), joint)
    for label, rows in zip(("full", "common strip"), ratios):
        weakest = min(range(len(rows)), key=lambda j: rows[j][0])
        assert all(j == weakest or rows[weakest][1] < rows[j][0] for j in range(len(rows)))
        print(label, "upper wins", sum(lo > 1 for lo, _ in rows), "of 32",
              "weakest j", weakest, "N", targets[weakest], "ratio", ratio_text(*rows[weakest]))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="also print all 64 certified ratios on each range")
    args = parser.parse_args()
    check(11, 4, args.all)
    check(13, 2, args.all)
