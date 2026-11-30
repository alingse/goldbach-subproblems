"""Verify H's disjoint prime pairs and matching upper bounds on eight fixed menus."""

import csv
from collections import defaultdict, deque
from math import isqrt
from pathlib import Path

from check_mod9_signed_prime_tables import SCALE, log_bounds


CERTIFICATE = Path(__file__).resolve().parents[1] / "examples/disjoint-log-step-pairs.tsv"
BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
# First composite passing all twelve bases, Sorenson–Webster, Theorem 1.1.
# https://doi.org/10.1090/mcom/3134
FIRST_PSEUDOPRIME = 318_665_857_834_031_151_167_461


def is_prime(n):
    if not 2 <= n < FIRST_PSEUDOPRIME:
        raise ValueError(f"outside the certified primality range: {n}")
    for base in BASES:
        if n % base == 0:
            return n == base
    odd_part = n - 1
    while odd_part % 2 == 0:
        odd_part //= 2
    twos = ((n - 1) // odd_part).bit_length() - 1
    for base in BASES:
        residue = pow(base, odd_part, n)
        if residue in (1, n - 1):
            continue
        for _ in range(twos - 1):
            residue = residue * residue % n
            if residue == n - 1:
                break
        else:
            return False
    return True


def legal_steps(origin):
    lower, upper = log_bounds(origin)
    assert lower // SCALE == upper // SCALE
    return tuple(w for w in range(2, lower // SCALE + 1, 2)
                 if w**12 <= origin and all(w % (p*p) for p in range(2, isqrt(w) + 1)))


def vertex_cover(edges):
    """Use alternating paths from all free left vertices, then test the cover."""
    adjacent = defaultdict(list)
    for x, y in edges:
        adjacent[x].append(y)
    mate = {}
    while True:
        free = set(adjacent).difference(mate)
        seen_left = set(free)
        prior = {}
        pending = deque(sorted(free))
        endpoint = None
        while pending and endpoint is None:
            x = pending.popleft()
            for y in adjacent[x]:
                if mate.get(x) == y or y in prior:
                    continue
                prior[y] = x
                if y not in mate:
                    endpoint = y
                    break
                if mate[y] not in seen_left:
                    pending.append(mate[y])
                    seen_left.add(mate[y])
        if endpoint is None:
            cover = set(adjacent).difference(seen_left).union(prior)
            assert all(x in cover or y in cover for x, y in edges)
            return cover
        while endpoint is not None:
            x = prior[endpoint]
            old = mate.get(x)
            mate[x] = endpoint
            mate[endpoint] = x
            endpoint = old


def run():
    with CERTIFICATE.open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source, delimiter="\t"))
    records = {(int(row["N"]), int(row["W"])): row for row in rows}
    assert len(rows) == len(records) == 80

    first_origin = 30 * ((42**12 + 29) // 30) + 2
    origins = [first_origin + 30*j for j in range(8)]
    first_x = (37*first_origin + 99) // 100
    end_x = first_x + 65_536
    low_primes = [x for x in range(first_x, end_x) if is_prime(x)]
    max_step = max(legal_steps(origins[-1]))
    high_primes = {y for y in range(origins[0] + 2 - (end_x - 1),
                                    origins[-1] + max_step - first_x + 1) if is_prime(y)}
    assert end_x <= min(high_primes)
    cover_steps = {2: (6, 30), 4: (6, 30, 42), 5: (14, 26)}
    quotas = []
    for index, origin in enumerate(origins):
        steps = legal_steps(origin)
        assert steps == (2, 6, 10, 14, 22, 26, 30, 34, 38, 42)
        available = {}
        used = set()
        counts = set()
        for w in steps:
            edges = {(x, origin + w - x) for x in low_primes if origin + w - x in high_primes}
            available[w] = edges
            row = records[origin, w]
            assert len(edges) == int(row["raw_PP"])
            offsets = [int(k) for k in row["x_minus_first_inclusive"].split(",")]
            assert len(offsets) == int(row["quota"])
            counts.add(len(offsets))
            for offset in offsets:
                x = first_x + offset
                y = origin + w - x
                assert (x, y) in edges and x not in used and y not in used
                used.update((x, y))
        assert len(counts) == 1
        quota, = counts
        if index in cover_steps:
            labels = cover_steps[index]
            cover = vertex_cover(set().union(*(available[w] for w in labels)))
            bound = len(cover) // len(labels)
            witness = f"{len(cover)} vertices cover shifts {labels}"
        elif index == 3:
            forced = available[26]
            occupied = {a for edge in forced for a in edge}
            compatible = sum(x not in occupied and y not in occupied for x, y in available[2])
            assert len(forced) == quota + 1 and compatible < quota + 1
            bound = len(forced) - 1
            witness = f"all {len(forced)} shift-26 pairs leave {compatible} at shift 2"
        else:
            w = min(steps, key=lambda h: len(available[h]))
            bound = len(available[w])
            witness = f"shift {w} has {bound} pairs"
        assert quota == bound
        quotas.append(quota)
        print(f"N={origin}  optimum={quota}  {witness}")

    print("Verified 80 rows. Common quotas:", *quotas)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O to enable the certificate checks")
    run()
