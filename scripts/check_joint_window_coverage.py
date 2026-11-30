"""Reproduce the two original endpoints and the one-percent joint-window test."""

from itertools import product
from math import isqrt

from check_opposite_divisor_witnesses import prime_flags, prime_segment


def axis_tables(start, stop, base_primes, trial_primes):
    """Read pairs of same-residue positions in globally aligned 12-integer cells."""
    first = start - start % 12
    end = stop + (-stop) % 12
    prime = prime_segment(first, end - 1, base_primes)
    rough = prime_segment(first, end - 1, trial_primes)
    occupied = bytearray(len(prime))
    for i in range(0, len(prime), 12):
        for a in range(6):
            occupied[i+a] = occupied[i+a+6] = prime[i+a] or prime[i+a+6]
    cut = slice(start-first, stop-first)
    return prime[cut], rough[cut], occupied[cut]


def covered_starts(rows, width, length):
    """Count starts whose forward window contains a row, clipped to the original band."""
    previous = -1
    total = 0
    for i in rows:
        total += min(width, i-previous)
        previous = i
    # Check by merging the intervals of starting positions in a difference array.
    diff = [0] * (length+1)
    for i in rows:
        diff[max(0, i-width+1)] += 1
        diff[i+1] -= 1
    active = counted = 0
    for change in diff[:-1]:
        active += change
        counted += active > 0
    assert counted == total
    return total


def check_four_rows():
    for entries in product(range(4), repeat=4):
        low = sum(bool(x & 1) for x in entries)
        high = sum(bool(x & 2) for x in entries)
        pairs = entries.count(3)
        false = 4 - pairs
        qualifies = low >= 3 and high >= 2
        certificate = low + high - 4 if qualifies else 0
        assert abs(4 * qualifies - pairs) <= false
        assert pairs - false <= certificate <= pairs


def main():
    check_four_rows()
    n = 6**12 + 122
    start, stop = (n+1023)//1024, (n+799)//800
    length = stop-start
    assert length == 595214
    flags = prime_flags(isqrt(n+6))
    base = [p for p in range(2, len(flags)) if flags[p]]
    # The comparison uses exact powers, and both coordinates exceed every trial prime.
    trial = [p for p in base if p**80 <= (n+6)**19]
    assert 165**80 <= (n+6)**19 < 166**80
    left, left_rough, left_occupied = axis_tables(start, stop, base, trial)
    samples = [
        (n, 3128, 2490, [(373, 523785, 767), (746, 589245, 152), (5968, 595033, 0)]),
        (n+6, 3265, 2495, [(365, 520214, 656), (729, 586249, 35), (5828, 595033, 0)]),
    ]
    print("T H survivors primes false covered guaranteed")
    for t, expected_rows, expected_pairs, windows in samples:
        right, right_rough, right_occupied = axis_tables(t-stop+1, t-start+1, base, trial)
        rows = []
        pairs = 0
        for i in range((1-start) % 6, length, 6):
            j = length-1-i
            genuine = left[i] and right[j]
            keep = left_rough[i] and right_rough[j] and left_occupied[i] and right_occupied[j]
            assert not genuine or keep
            pairs += genuine
            if keep:
                rows.append(i)
        assert (len(rows), pairs) == (expected_rows, expected_pairs)
        false = len(rows)-pairs
        for width, expected_covered, expected_bound in windows:
            covered = covered_starts(rows, width, length)
            bound = max(0, (covered+width-1)//width - false)
            assert (covered, bound) == (expected_covered, expected_bound)
            assert bound <= pairs
            print(t, width, len(rows), pairs, false, covered, bound)


if __name__ == "__main__":
    main()
