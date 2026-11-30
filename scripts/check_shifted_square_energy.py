"""Exact fourth moments for subsets of slightly shifted squares."""

from collections import Counter
from functools import lru_cache
from itertools import product
from math import isqrt


@lru_cache(maxsize=None)
def square_difference_pairs(delta, low, high):
    """Count ordered indices from [low, high] using the factors of |delta|/2."""
    if delta == 0 or delta % 2:
        return 0
    value = abs(delta) // 2
    count = 0
    for gap in range(1, isqrt(value) + 1):
        if value % gap:
            continue
        total = value // gap
        if (total - gap) % 2 == 0:
            smaller = (total - gap) // 2
            larger = (total + gap) // 2
            count += low <= smaller < larger <= high
    return count


def check(indices, shifts, max_shift):
    low, high = indices[0], indices[-1]
    values = [2*m*m + w for m, w in zip(indices, shifts) if w is not None]
    assert all(0 <= w <= max_shift for w in shifts if w is not None)
    assert values == sorted(set(values))
    z = len(values)
    differences = Counter(a - b for a in values for b in values)
    sums = Counter(a + b for a in values for b in values)
    energy = sum(v*v for v in differences.values())
    assert energy == sum(v*v for v in sums.values()) and differences[0] == z
    max_bound = 0
    for diff, count in differences.items():
        if diff <= 0:
            continue
        bound = sum(square_difference_pairs(t, low, high)
                    for t in range(diff-max_shift, diff+max_shift+1))
        assert count <= bound
        max_bound = max(max_bound, bound)
    assert energy <= z*z + max_bound*z*(z-1)
    return energy


if __name__ == "__main__":
    indices = list(range(5, 11))
    configurations = 0
    for shifts in product((None, 0, 2, 4), repeat=len(indices)):
        check(indices, shifts, 4)
        configurations += 1
    print("subset and shift configurations", configurations)

    # A legal family where both nonzero options, 2 and 6, satisfy W^12 <= 2m^2.
    indices = list(range(2**18, 2**18 + 32))
    shifts = [((0, 2, 6)[(m*m + 1) % 3]) for m in indices]
    shifts[0] = 0
    assert set(shifts) == {0, 2, 6}
    assert all(w**12 <= 2*m*m for m, w in zip(indices, shifts))
    print("energy on 32 legal triples of shift options", check(indices, shifts, 6))
