"""Check local factor rectangles at both original endpoints on the common mod-30 classes."""

from collections import Counter, defaultdict
from itertools import combinations
from math import gcd, isqrt

from check_opposite_divisor_witnesses import prime_flags, prime_segment


def factor_boxes(target, low, high, flags, primes, first_prime, width):
    boxes = defaultdict(lambda: defaultdict(set))
    counts = Counter()
    floor_factor = isqrt(target) // 12
    for p in primes:
        if p < floor_factor:
            continue
        if p * p > target - low:
            break
        q_min = max(p + 1, (target - high + p - 1) // p)
        q_max = (target - low) // p
        for q in range(q_min | 1, q_max + 1, 2):
            if not flags[q]:
                continue
            x = target - p * q
            if x % 30 in (1, 19) and first_prime[x-low]:
                boxes[p//width, q//width][p].add(q)
                counts[x % 30] += 1
    return boxes, counts


def inspect(target, other, boxes, high_min, partner_prime, partner_rough, width):
    sides, triples, used = set(), set(), set()
    totals, counts = Counter(), Counter()
    for _, columns in sorted(boxes.items()):
        for p, u in combinations(sorted(columns), 2):
            for q, v in combinations(sorted(columns[p] & columns[u]), 2):
                xs = tuple(target - a*b for a in (p, u) for b in (q, v))
                ys = tuple(other-x for x in xs)
                assert len(set(xs)) == 4 and min(p, u, q, v) > width
                for i, j, gap in ((0, 1, v-q), (2, 3, v-q), (0, 2, u-p), (1, 3, u-p)):
                    assert 0 < gap < width and gap % gcd(ys[i], ys[j]) == 0
                    sides.add(tuple(sorted((xs[i], xs[j]))))
                triples.update(combinations(sorted(xs), 3))
                diff = ys[0]*ys[3] - ys[1]*ys[2]
                assert diff == (other-target)*(u-p)*(v-q)
                totals["all"] += 1
                if not used.isdisjoint(xs):
                    continue
                used.update(xs)
                totals["packed"] += 1
                # Partition a packed rectangle into its two disjoint p-sides.
                for i, j in ((0, 1), (2, 3)):
                    if partner_rough[ys[i]-high_min] and partner_rough[ys[j]-high_min]:
                        assert gcd(ys[i], ys[j]) == 1
                        totals["rough_sides"] += 1
                        if partner_prime[ys[i]-high_min] or partner_prime[ys[j]-high_min]:
                            totals["prime_sides"] += 1
                if not all(partner_rough[y-high_min] for y in ys):
                    continue
                totals["rough"] += 1
                assert gcd(ys[0]*ys[3], ys[1]*ys[2]) == 1
                number_prime = sum(partner_prime[y-high_min] for y in ys)
                counts[number_prime] += 1
    assert sum(counts.values()) == totals["rough"]
    print("T, all rectangles, packed, four rough, histogram of opposite prime corners",
          target, totals["all"], totals["packed"], totals["rough"], [counts[j] for j in range(5)])
    print("opposite rough p-sides and those with a prime partner",
          totals["rough_sides"], totals["prime_sides"])
    return sides, triples


def main():
    n = 30*((2**38+29)//30) + 2
    width = 420
    low, high = (n+1023)//1024, (n-1)//800
    high_min, high_max = n-high, n+6-low
    limit = (n+6-low)//(isqrt(n)//12)
    flags = prime_flags(limit)
    primes = [i for i in range(2, limit+1) if flags[i]]
    first_prime = prime_segment(low, high, primes)
    partner_prime = prime_segment(high_min, high_max, primes)
    partner_rough = prime_segment(high_min, high_max, [p for p in primes if p <= width])
    certificates = []
    for target, other in ((n, n+6), (n+6, n)):
        boxes, counts = factor_boxes(target, low, high, flags, primes, first_prime, width)
        print("T, semiprime rows with x = 1 and 19 mod 30", target, counts[1], counts[19])
        certificates.append(inspect(target, other, boxes, high_min, partner_prime, partner_rough, width))
    for i, label in enumerate(("sides", "triples")):
        left, right = (entry[i] for entry in certificates)
        assert left.isdisjoint(right)
        print(label, "at each endpoint and common", len(left), len(right), len(left & right))


if __name__ == "__main__":
    main()
