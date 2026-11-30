"""Certify the finite two-step comparison on the 256 prescribed even origins.

A pair is keyed by its sum and its smaller prime. Distinct target sums have
disjoint rows even when the smaller primes coincide. The sieve ranges include
all 600 possible units of extension on each side of J. All physical strips
use the original N as scale even for the upper sum.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from math import isqrt, prod

from check_mod9_signed_prime_tables import SCALE, log_bounds, trial_factors
from check_opposite_divisor_witnesses import prime_flags, prime_segment


STRIPS = {
    "J0": (8643, 8645),
    "central 3/4": (8641, 8647),
    "J": (8640, 8648),
}
DENOMINATOR = 8_000_000
STEPS = (2, 6)
EXTENSION = 600


def strip(n, name):
    a, b = STRIPS[name]
    return ((a * n + DENOMINATOR - 1) // DENOMINATOR,
            (b * n + DENOMINATOR - 1) // DENOMINATOR)


def choose_from_factors(n):
    # The shared lower endpoint drops out of the comparison of local factors.
    # Both upper ends have the same factor at 2. Choose W=2 on an exact tie.
    def factor(h):
        return prod(Fraction(p - 1, p - 2)
                    for p in set(trial_factors(n + h)) if p > 2)
    return max(STEPS, key=factor)


def distance(x, low, stop):
    return max(0, low - x, x - stop + 1)


def main():
    origins = [6**12 + 26 + 30*j for j in range(256)]
    left = strip(origins[0], "J")[0] - EXTENSION
    right = strip(origins[-1], "J")[1] - 1 + EXTENSION
    high_left = origins[0] - right
    high_right = origins[-1] + 6 - left
    small = prime_flags(isqrt(high_right))
    base = [p for p, flag in enumerate(small) if flag]
    low_flags = prime_segment(left, right, base)
    low_primes = [left+i for i, flag in enumerate(low_flags) if flag]
    high_flags = prime_segment(high_left, high_right, base)

    # Every unordered row earns twice its product of logs. The same rational
    # bounds work for all sums and all expanded strips in this experiment.
    row_lower = 2 * log_bounds(left)[0] * log_bounds(high_left)[0]
    row_upper = 2 * log_bounds(right)[1] * log_bounds(high_right)[1]
    assert 17 * row_upper * 200000 < origins[0] * SCALE**2
    assert 18 * row_lower * 200000 > origins[-1] * SCALE**2

    crosses = {name: Counter() for name in STRIPS}
    choices = {name: Counter() for name in STRIPS}
    radii = defaultdict(list)
    for j, n in enumerate(origins):
        j_low, j_stop = strip(n, "J")
        rows = {h: [x for x in low_primes if j_low-EXTENSION <= x < j_stop+EXTENSION
                    and high_flags[n+h-x-high_left]]
                for h in (0, *STEPS)}
        selected = choose_from_factors(n)
        for name in STRIPS:
            lo, stop = strip(n, name)
            counts = {h: sum(lo <= x < stop for x in xs) for h, xs in rows.items()}
            passed = {w: counts[0] + counts[w] >= 18 for w in STEPS}
            crosses[name][passed[2], passed[6]] += 1
            choices[name][selected, passed[selected]] += 1

        at_step = {}
        for w in STEPS:
            distances = sorted(distance(x, j_low, j_stop) for h in (0, w) for x in rows[h])
            assert len(distances) >= 18
            at_step[w] = distances[17]
            radii[w].append((at_step[w], j))
        radii["either"].append((min(at_step.values()), j))
        radii["factor choice"].append((at_step[selected], j))

    print("strip   both  only W2  only W6  neither  chosen W2 (pass/total)  chosen W6 (pass/total)")
    for name in STRIPS:
        outcomes = crosses[name]
        values = [outcomes[key] for key in ((True, True), (True, False),
                                             (False, True), (False, False))]
        rule = choices[name]
        results = [f"{rule[w, True]}/{rule[w, True] + rule[w, False]}" for w in STEPS]
        print(name, *values, *results)
        assert sum(values) == len(origins)
    assert crosses["J"] == {(True, True): 68, (True, False): 61,
                            (False, True): 35, (False, False): 92}

    for rule, records in radii.items():
        maximum = max(r for r, j in records)
        last = [j for r, j in records if r == maximum]
        print("max symmetric expansion for", rule, "=", maximum, "last j =", last)
    assert max(radii[2])[0] == 555 and max(radii[6])[0] == 549
    assert max(radii["either"]) == (485, 32)


if __name__ == "__main__":
    main()
