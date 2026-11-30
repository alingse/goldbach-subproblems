"""C #1812 and J's two-margin test on H's 146 original starts, W=2.

Run python3 -B scripts/check_mixed_cofactor_margins.py in this repository.
Select the 11 joint failures using H's exact mixed counts and integer-length
model. Compare trial cutoffs there, then reuse 97 on the other 135 starts.
"""
from collections import Counter, defaultdict
from math import gcd, prod

from check_common_half_shift import primes_through
from check_mixed_long_progressions import CENTRAL_HI, CENTRAL_LO, STARTS, central_counts
from check_upper_gate_union import ceil_root


EXPECTED = {23: (393, 82, 217), 47: (271, 118, 181), 71: (192, 131, 150),
            83: (163, 135, 138), 97: (154, 135, 135)}


def incidence(t):
    """Count candidate factor labels r,s with p*r+q*s=t, p low and q high."""
    mid = t // 2
    first = mid - t // 1024
    stop = t - first + 1
    low, split, high = [ceil_root(t**a, b) for a, b in ((7,20), (2,5), (9,20))]
    labels = [p for p in primes_through(high-1) if p >= low and t % p]
    low_partners = defaultdict(list)
    for p in (p for p in labels if p < split):
        for x in range(first + (-first) % p, stop, p):
            low_partners[x].append(x//p)
    cells = Counter()
    for q in (q for q in labels if q >= split):
        for y in range(first + (-first) % q, stop, q):
            if y != mid:
                for r in low_partners.get(t-y, ()):
                    cells[r, y//q] += 1
    return cells


def saved_interval(cells, wheel, primes):
    """Use only one prime indicator per margin, preserving physical multiplicities."""
    total = left = right = 0
    for (r, s), mult in cells.items():
        if gcd(r*s, wheel) == 1:
            total += mult
            left += mult * (r in primes)
            right += mult * (s in primes)
    return total, max(0, left + right - total), min(left, right)


def main():
    smallest_label = ceil_root(STARTS[0]**7, 20)
    largest_label = ceil_root((STARTS[-1]+2)**9, 20)
    assert CENTRAL_LO // largest_label > max(EXPECTED)
    primes = set(primes_through(CENTRAL_HI // smallest_label))
    wheels = {trial: prod(primes_through(trial)) for trial in EXPECTED}
    samples = {trial: [] for trial in wheels}
    other = []
    selected_starts = []
    for n in STARTS:
        if n % 210 != 8:
            continue
        ends = [central_counts(t, CENTRAL_LO, CENTRAL_HI) for t in (n,n+2)]
        actual = sum(row[0] for row in ends)
        deficient = 40*actual < sum(row[1] for row in ends)
        cells = incidence(n) + incidence(n+2)
        assert actual == sum(w for (r,s), w in cells.items() if r in primes and s in primes)
        if deficient:
            selected_starts.append(n)
        for trial in (wheels if deficient else (97,)):
            total, lower, upper = saved_interval(cells, wheels[trial], primes)
            assert lower <= actual <= upper
            records = samples[trial] if deficient else other
            records.append((total, lower, upper, actual))
    assert len(selected_starts) == 11 and len(other) == 135
    print("11 mixed failures. Per trial limit: 22 single-axis totals (2 per start).")
    print("trial  retained  lower  upper  actual")
    for trial, records in samples.items():
        sums = tuple(map(sum, zip(*records)))
        assert sums == (*EXPECTED[trial], 135)
        print(trial, *sums)
    _, lower, upper, actual = map(sum, zip(*other))
    exact = sum(lo == hi for _,lo,hi,_ in other)
    assert (lower, upper, actual, exact) == (2720, 2725, 2720, 130)
    print("Other 135 starts at 97:", lower, "to", upper, "actual", actual,
          "exact at", exact, "starts")


if __name__ == "__main__":
    main()
