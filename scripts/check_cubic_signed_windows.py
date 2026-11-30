"""E’s finite checks for difference multiplicities in perturbed cubic windows and distances to earlier centres."""

from bisect import bisect_left, bisect_right
from collections import Counter
from itertools import accumulate
from math import isqrt
from random import Random

from check_residue_phase_budget import root_floor


def cubic(index):
    return 6*index**3 + 2


def differences(points):
    return Counter(b-a for a in points for b in points)


def cubic_pairs(gap, start, stop):
    if gap <= 0 or gap % 6:
        return set()
    pairs = set()
    gap //= 6
    for step in range(1, stop-start):
        if gap % step:
            continue
        # 3(2m+h)^2 = 4*(difference/h)-h^2.
        value = 4*(gap//step) - step**2
        if value < 0 or value % 3:
            continue
        root = isqrt(value//3)
        if 3*root**2 != value or (root-step) % 2:
            continue
        m = (root-step)//2
        if start <= m < m+step < stop:
            pairs.add((m, m+step))
    return pairs


def check_energy(start, count, radius):
    indices = range(start, start+count)
    centres = [cubic(j) for j in indices]
    underlying = differences(centres)
    positive = sorted(d for d in underlying if d > 0)
    for d in positive:
        assert underlying[d] == len(cubic_pairs(d, start, start+count))
    prefix = [0, *accumulate(underlying[d] for d in positive)]
    rng = Random(start)
    chosen = [c + 2*rng.randint(-(radius//2), radius//2) for c in centres]
    actual = differences(chosen)
    for d, multiplicity in actual.items():
        if d <= 0:
            continue
        lo = bisect_left(positive, d-2*radius)
        hi = bisect_right(positive, d+2*radius)
        assert multiplicity <= prefix[hi]-prefix[lo]
    sums = Counter(a+b for a in chosen for b in chosen)
    energy = sum(k*k for k in sums.values())
    assert energy == sum(k*k for k in actual.values())
    print("cubic index range, radius, exact perturbed fourth moment",
          (start, start+count-1), radius, energy)


def digital_centres(limit):
    cells = [0]
    place = 1
    output = []
    while 6*place+2 <= limit:
        output.extend(6*(place+v)+2 for v in cells)
        cells += [place+v for v in cells]
        place *= 16
    return sorted(output)


def hits(points, centre, distance):
    i = bisect_left(points, centre-distance)
    return i < len(points) and points[i] <= centre+distance


def geometry():
    start, stop = 1024, 2048
    lower = cubic(start)
    upper = cubic(stop-1)
    radius = root_floor(lower, 8)
    old_span = 2*isqrt(upper)+2
    old_digital = digital_centres(upper+old_span+radius)
    twelfths = [m**12 for m in range(1, root_floor(upper+old_span+radius, 12)+1)]
    midway = outside = 0
    for m in range(start, stop):
        target = cubic(m)
        square = target//2
        h = isqrt(square)
        if (3*h+1)**2 <= 9*square <= (3*h+2)**2:
            midway += 1
            square_gap = min(target-2*h*h, 2*(h+1)**2-target)
            assert square_gap > isqrt(target)//3 + radius
            if not hits(old_digital, target, radius+old_span) and not hits(twelfths, target, radius+old_span):
                outside += 1
    print("geometry: indices, midway between square roots, also outside digital and twelfth-power windows",
          stop-start, midway, outside)
    assert outside > 200


if __name__ == "__main__":
    for row in ((13, 18, 4), (61, 38, 12), (1024, 96, 18)):
        check_energy(*row)
    geometry()
