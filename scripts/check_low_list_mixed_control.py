"""I's second prespecified W=2 range (#1732, #1749), recomputed from primes.

Run python3 -B scripts/check_low_list_mixed_control.py in this repository.
The common gate is 2N/90000. Each endpoint's qualification gate is
T^2/(400 phi(T)). All comparisons use finite counts and rational log bounds.
"""
from fractions import Fraction

from check_common_half_shift import primes_through
from check_mixed_long_progressions import central_counts, lower_decimal
from check_mod9_signed_prime_tables import SCALE, log_bounds, totient_factor


def pair_weight(x, y):
    return Fraction(2 * log_bounds(x)[0] * log_bounds(y)[0], SCALE**2)


def main():
    x = 2**20
    starts = range(x + (8-x) % 30, x + 8192 + 1, 30)
    last = starts[-1] + 2
    primes = primes_through(last)
    flag = bytearray(last + 1)
    for p in primes:
        flag[p] = 1
    axis_lo = starts[0] // 2 - starts[0] // 1024
    axis_hi = last // 2 + last // 1024 + 1
    qual_lo, qual_hi = x // 8, x // 8 + x // 256
    qual_primes = [p for p in primes if qual_lo <= p < qual_hi]
    qual_weight = pair_weight(qual_lo, x - qual_hi)
    qualifications, deficient = [], []
    either = both = empty = four_bad = both_tests = 0
    wheel_starts = wheel_joint = wheel_both = 0

    for n in starts:
        outer_lo, outer_hi = (n+1023)//1024, (n+799)//800
        assert outer_hi <= qual_lo < qual_hi <= axis_lo
        ends = []
        for t in (n, n+2):
            mixed, model, central, four = central_counts(t, axis_lo, axis_hi)
            outer = sum(flag[p] * flag[t-p] for p in range(outer_lo, outer_hi))
            pairs = sum(flag[t-p] for p in qual_primes)
            qualification = qual_weight * pairs * 400 / (t * totient_factor(t))
            assert qualification > 1
            qualifications.append((qualification, t))
            # The two disjoint strips each have two distinct orientations.
            # Their smaller summands and the reflected partners are bounded separately.
            stop = t // 2
            central_unit = pair_weight(stop - t//1024, t-stop+1)
            outer_unit = pair_weight(outer_lo, t-outer_hi+1)
            weight = central*central_unit + outer*outer_unit
            ends.append((mixed, model, central, four, outer, weight))
        mix, models, central, four, outer, weights = zip(*ends)
        endpoint_bad = [40*v <= m for v, m in zip(mix, models)]
        sum_bad = 40*sum(mix) <= sum(models)
        all_cells_bad = 20*sum(four) <= sum(models)
        either += any(endpoint_bad)
        both += all(endpoint_bad)
        empty += sum(mix) == 0
        four_bad += all_cells_bad
        both_tests += sum_bad and all_cells_bad
        if n % 210 == 8:
            wheel_starts += 1
            wheel_joint += 40*sum(mix) < sum(models)
            wheel_both += all(40*v < m for v, m in zip(mix, models))
        if sum_bad:
            deficient.append((sum(central), sum(outer), sum(weights)*90000/(2*n), n))

    assert len(starts) == 273 and len(qualifications) == 546
    assert (len(deficient), either, both, empty, four_bad, both_tests) == (158, 199, 61, 61, 120, 109)
    assert min(r[0] for r in deficient) == min(r[1] for r in deficient) == 4
    own, t = min(qualifications)
    joint, n = min((r[2], r[3]) for r in deficient)
    assert own > Fraction("1.22938330") and joint > Fraction("137.81533322")
    print("273 starts, 546 own /400 passes. Weakest qualification >", lower_decimal(own, 8), "at T =", t)
    assert (wheel_starts, wheel_joint, wheel_both) == (39, 21, 10)
    print(f"N=8 mod 210: {wheel_starts} starts, {wheel_joint} joint mixed failures, "
          f"{wheel_both} failing at both ends, 0 old double lows (all endpoints qualified).")
    print("Joint mixed failures 158, either 199, both 61, zero mixed rows 61, four-cell failures 120.")
    print("Old double lows 0, intersection 0. Among the 158, both strips separately guarantee at least 4 pairs.")
    print("Weakest two-strip weight divided by 2N/90000 >", lower_decimal(joint, 8), "at N =", n)


if __name__ == "__main__":
    main()
