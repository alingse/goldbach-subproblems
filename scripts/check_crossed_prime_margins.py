"""Forced intersections given two different partitions, using Python's standard library."""

from collections import Counter, deque
from fractions import Fraction
from itertools import product
from math import gcd, isqrt


def source_flow(capacities, left, right_room):
    """Maximum left selections placeable in the available right-hand spaces."""
    source, sink = ("source",), ("sink",)
    residual = {source: {}, sink: {}}

    def edge(u, v, cap):
        residual.setdefault(u, {})[v] = cap
        residual.setdefault(v, {})[u] = 0

    for i, count in left.items():
        edge(source, ("row", i), count)
    for (i, j), cap in capacities.items():
        edge(("row", i), ("col", j), cap)
    for j, room in right_room.items():
        edge(("col", j), sink, room)

    total = 0
    while True:
        parent = {source: None}
        queue = deque([source])
        while queue and sink not in parent:
            u = queue.popleft()
            for v, room in residual[u].items():
                if room and v not in parent:
                    parent[v] = u
                    queue.append(v)
        if sink not in parent:
            rows = {i for i in left if ("row", i) in parent}
            cols = {j for j in right_room if ("col", j) in parent}
            return total, rows, cols
        path = []
        v = sink
        while v != source:
            u = parent[v]
            path.append((u, v))
            v = u
        amount = min(residual[u][v] for u, v in path)
        for u, v in path:
            residual[u][v] -= amount
            residual[v][u] += amount
        total += amount


def overlap_bounds(capacities, left, right):
    row_size, col_size = Counter(), Counter()
    for (i, j), m in capacities.items():
        if not isinstance(m, int) or m < 0:
            raise ValueError("invalid cell capacity")
        row_size[i] += m
        col_size[j] += m
    for counts, sizes in ((left, row_size), (right, col_size)):
        if any(not isinstance(n, int) or not 0 <= n <= sizes[key] for key, n in counts.items()):
            raise ValueError("infeasible marginal count")
    a = {i: left.get(i, 0) for i in row_size}
    b = {j: right.get(j, 0) for j in col_size}
    non_right = {j: m - b[j] for j, m in col_size.items()}
    separated, row_cut, col_cut = source_flow(capacities, a, non_right)
    lower = sum(a.values()) - separated
    cut_value = (sum(a[i] for i in row_cut) + sum(b[j] for j in col_cut)
                 - sum(m for (i, j), m in capacities.items() if i in row_cut or j in col_cut))
    assert cut_value == lower
    upper, _, _ = source_flow(capacities, a, b)
    return lower, upper


def brute_force_example():
    capacities = {(0, 0): 3, (0, 1): 1, (1, 0): 1, (1, 1): 3}
    slots = [cell for cell, n in capacities.items() for _ in range(n)]
    row_masks = [sum(1 << n for n, (i, _) in enumerate(slots) if i == k) for k in (0, 1)]
    col_masks = [sum(1 << n for n, (_, j) in enumerate(slots) if j == k) for k in (0, 1)]
    counts = {}
    for mask in range(1 << len(slots)):
        counts[mask] = ([bin(mask & r).count("1") for r in row_masks],
                        [bin(mask & c).count("1") for c in col_masks])
    extrema = {}
    for first, second in product(counts, repeat=2):
        a = tuple(counts[first][0])
        b = tuple(counts[second][1])
        value = bin(first & second).count("1")
        lo, hi = extrema.get((a, b), (len(slots), 0))
        extrema[a, b] = min(value, lo), max(value, hi)
    for (a, b), limits in extrema.items():
        assert overlap_bounds(capacities, dict(enumerate(a)), dict(enumerate(b))) == limits
        # Enumerate every pair (I,J) of cuts independently of either flow.
        cut = max(sum(a[i] for i in range(2) if I >> i & 1)
                  + sum(b[j] for j in range(2) if J >> j & 1)
                  - sum(m for (i, j), m in capacities.items() if I >> i & 1 or J >> j & 1)
                  for I, J in product(range(4), repeat=2))
        assert cut == limits[0]
    assert extrema[((3, 1), (3, 1))] == (1, 4)
    print(f"Exhaustive table: {len(counts) ** 2} assignments, {len(extrema)} pairs of marginals; toy bounds [1, 4].")


def prime_table(limit):
    primes = bytearray([1]) * (limit + 1)
    primes[:2] = b"\0\0"
    for p in range(2, isqrt(limit) + 1):
        if primes[p]:
            primes[p*p::p] = bytes((limit - p*p) // p + 1)
    return primes


def endpoint(t, primes):
    # These groups are fixed before reading either set of prime labels.
    small = [p for p in range(2, isqrt(t) + 1) if primes[p] and p ** 200 <= t ** 41]
    wheel = 1
    for p in small:
        wheel *= p
    rows = [x for x in range((t + 3) // 4, t // 2 + 1)
            if gcd(x, wheel) == 1 and gcd(t - x, wheel) == 1]
    cells = Counter((x // 48, (t - x + 24) // 48) for x in rows)
    a = Counter(x // 48 for x in rows if primes[x])
    b = Counter((t - x + 24) // 48 for x in rows if primes[t - x])
    lower, upper = overlap_bounds(cells, a, b)
    one_cell = max(0, sum(a.values()) + sum(b.values()) - len(rows))
    # Reveal paired labels only after both bounds have been computed.
    actual = [x for x in rows if primes[x] and primes[t - x]]
    direct = [x for x in range((t + 3) // 4, t // 2 + 1) if primes[x] and primes[t-x]]
    assert actual == direct and one_cell <= lower <= len(actual) <= upper
    phi = sum(gcd(i, t) == 1 for i in range(t))
    # log(z) >= floor(log_2 z) * 2/3 since log(2)>2/3.
    certified_weight = sum(Fraction((2 - (2*x == t)) * 4 * (x.bit_length()-1)
                                    * ((t-x).bit_length()-1), 9) for x in actual)
    gate = Fraction(t*t, 400*phi)
    print(f"T={t}: candidates={len(rows)}, left={sum(a.values())}, right={sum(b.values())}, "
          f"whole-table={one_cell}, crossed=[{lower}, {upper}], actual={len(actual)}, "
          f"central ordered weight > {int(certified_weight/gate)} times T G(T)/400.")


if __name__ == "__main__":
    brute_force_example()
    flags = prime_table(120076)
    for target in (120074, 120076):
        endpoint(target, flags)
