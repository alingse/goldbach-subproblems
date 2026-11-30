"""Check prime pairs with sums S, S+2 and S+6, using only the standard library.

The small checks enumerate every edge. At the three larger origins we count
the low coordinate only in the stated strip, and follow complete components
through both endpoints of every counted pair. All counts are unordered.
"""

from collections import defaultdict
from fractions import Fraction
from math import gcd, isqrt
from random import Random

from check_mod9_signed_prime_tables import SCALE, log_bounds
from check_opposite_divisor_witnesses import prime_flags, prime_segment


SHIFTS = (0, 2, 6)
ORIGINS = (6**12 + 26, 8053063682, 30 * ((2**33 + 29) // 30) + 2)


def components(graph):
    unseen = set(graph)
    while unseen:
        start = min(unseen)
        part = {start}
        todo = [start]
        unseen.remove(start)
        while todo:
            for y in graph[todo.pop()]:
                if y in unseen:
                    unseen.remove(y)
                    part.add(y)
                    todo.append(y)
        yield part


def wheel_bound(s, modulus):
    graph = defaultdict(set)
    for r in range(modulus):
        if gcd(r, modulus) > 1:
            continue
        for h in SHIFTS:
            t = (s + h - r) % modulus
            if gcd(t, modulus) == 1:
                graph[0, r].add((1, t))
                graph[1, t].add((0, r))
    parts = list(components(graph))
    if modulus == 30 and s % 30 == 2:
        assert all(sum(len(graph[x]) for x in part) == 2*(len(part)-1)
                   for part in parts)
    return max(map(len, parts), default=0)


def small_full_checks():
    table = prime_flags(2006)
    # In the 210-wheel, 3, 5, 7 form three consecutive forbidden odd
    # residues. After removing the primes themselves, this bounds the span
    # of the low vertices in one component by 202, of the high ones by 208.
    caps = {s: wheel_bound(s, 210) for s in range(0, 210, 2)}
    assert max(caps.values()) == 36
    assert wheel_bound(2, 30) == 4
    observed = 0
    observed_a = 0
    for s in range(2, 2001, 2):
        graph = defaultdict(set)
        all_edges = []
        removed = {2, 3, 5, 7, *range(s//2, s//2+4)}
        for h in SHIFTS:
            for p in range(2, (s+h)//2 + 1):
                q = s+h-p
                if table[p] and table[q]:
                    all_edges.append((p, q))
                    if p not in removed and q not in removed:
                        assert p < s//2 < q
                        graph[p].add(q)
                        graph[q].add(p)
        # All discarded edges get a zero multiplier at a discarded vertex.
        weights = dict.fromkeys(removed, 0)
        for part in components(graph):
            assert len(part) <= caps[s % 210]
            observed = max(observed, len(part))
            if s % 30 == 2:
                assert len(part) <= 4
                observed_a = max(observed_a, len(part))
            keep_low = min(part) % 4 == 1
            for x in part:
                weights[x] = 2 * ((x < s//2) == keep_low)
        assert all(weights.get(x, 1)*weights.get(y, 1) == 0 for x, y in all_edges)
    print("small full graphs: 1000 even origins; max component", observed,
          "and in class 2 mod 30", observed_a)


def check_strip(s):
    assert s % 30 == 2
    left, stop = ((c*s+999999)//1000000 for c in (1076, 1081))
    base = [p for p, ok in enumerate(prime_flags(isqrt(s+1000))) if ok]
    halo = 600  # 16*30 to shift the origin, then up to three reflections.
    low_start, low_end = left-halo, stop+halo
    high_start, high_end = s-low_end, s+6-low_start
    low = prime_segment(low_start, low_end, base)
    high = prime_segment(high_start, high_end, base)

    def prime(x):
        if low_start <= x <= low_end:
            return low[x-low_start]
        assert high_start <= x <= high_end, (s, x)
        return high[x-high_start]

    weights = {}
    random = Random(s)

    def multiplier(x):
        if x not in weights:
            part = {x}
            todo = [x]
            while todo:
                p = todo.pop()
                for h in SHIFTS:
                    other = s+h-p
                    if prime(other) and other not in part:
                        part.add(other)
                        todo.append(other)
            assert len(part) <= 4
            if len(part) == 1:
                weights[x] = 1
            else:
                keep_low = bool(random.getrandbits(1))
                for p in part:
                    weights[p] = 2 * ((p < s//2) == keep_low)
        return weights[x]

    raw_centre = []
    support_centre = []
    support_neighbours = []
    source = [p for p in range(left, stop) if prime(p)]
    for i in range(-16, 17):
        for h in SHIFTS:
            t = s + 30*i + h
            raw = support = 0
            for p in source:
                q = t-p
                if prime(q):
                    raw += 1
                    support += multiplier(p)*multiplier(q) > 0
            if i == 0:
                raw_centre.append(raw)
                support_centre.append(support)
            else:
                support_neighbours.append(support)
    assert min(raw_centre) > 0 and support_centre == [0, 0, 0]
    assert len(support_neighbours) == 96 and min(support_neighbours) > 0
    # Use the ordinary ordered log weight on each surviving prime pair.
    # Across these 96 ends, x >= left, q >= s-480-(stop-1), T <= s+486.
    log_product = log_bounds(left)[0] * log_bounds(s-480-stop+1)[0]
    ratio = Fraction(2 * min(support_neighbours) * log_product * 200000,
                     SCALE**2 * (s+486))
    assert ratio > 1
    print("S", s, "strip", (left, stop), "raw", raw_centre, "support", support_centre,
          "least neighbour support", min(support_neighbours),
          "all neighbour ordered support / (T/200000) >=", (1000*ratio).__floor__(), "/1000")


if __name__ == "__main__":
    small_full_checks()
    for origin in ORIGINS:
        check_strip(origin)
