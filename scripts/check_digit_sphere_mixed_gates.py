"""Recount the two original d=6 digit spheres in I's frozen TSV."""

import csv
from bisect import bisect_left, bisect_right
from fractions import Fraction
from itertools import combinations
from math import isqrt, prod
from pathlib import Path

from check_all_extreme_endpoints_2pow32 import decimal_floor, log_lower, odd_segment
from check_opposite_divisor_witnesses import distinct_factors
from check_semiprime_prime_reuse import primes_through
from check_upper_gate_union import ceil_root


DATA = Path(__file__).resolve().parents[1] / "data/digit-sphere-mixed-gates-d6.tsv"


def count_matches(packed, size):
    return packed.to_bytes(size, "little").count(1)


def recount(t, primes):
    first, stop = (511*t + 1023)//1024, t//2
    lo = first | 1
    hi = t-lo
    odd_count = (stop-lo+1)//2
    cuts = [ceil_root(t**a, b) for a, b in ((13, 40), (7, 20), (2, 5), (9, 20))]
    labels = bytearray((hi-lo)//2+1)
    for p in primes[bisect_left(primes, cuts[1]):bisect_left(primes, cuts[3])]:
        tag = 1 if p < cuts[2] else 2
        for r in primes[bisect_left(primes, (lo+p-1)//p):bisect_right(primes, hi//p)]:
            i = (p*r-lo)//2
            assert r > p and not labels[i]
            labels[i] = tag
    left = int.from_bytes(labels[:odd_count], "little")
    right = int.from_bytes(labels[-odd_count:][::-1], "little")
    d12 = count_matches(left & (right >> 1), odd_count)
    d21 = count_matches((left >> 1) & right, odd_count)
    factor = prod((Fraction(p-(1 if t % p == 0 else 2), p)
                   for p in primes[1:bisect_left(primes, cuts[0])]), start=Fraction(1, 2))
    outer_first = ((t+7)//8) | 1
    outer_stop = (33*t+255)//256
    outer_count = (outer_stop-outer_first+1)//2
    outer_last = outer_first + 2*(outer_count-1)
    low = odd_segment(outer_first, outer_count, primes[1:])
    high = odd_segment(t-outer_last, outer_count, primes[1:])
    outer_pairs = count_matches(
        int.from_bytes(low, "little") & int.from_bytes(high[::-1], "little"), outer_count
    )
    weight = int(2*log_lower(outer_first)*log_lower(t-outer_last))
    phi = int(t * prod(Fraction(p-1, p) for p in distinct_factors(t)))
    qualification = Fraction(400*outer_pairs*weight*phi, t*t)
    return (d12, d21, outer_pairs, weight, phi, qualification,
            (stop-first)*factor, Fraction(t, 1024)*factor)


def main():
    with DATA.open(encoding="utf-8", newline="") as fp:
        rows = list(csv.DictReader(fp, delimiter="\t"))
    expected = []
    for name, centre in (("zero", 0), ("alternating", sum(16**i for i in (1, 3, 5)))):
        for w in range(3):
            for mask in combinations(range(6), w):
                value = centre ^ sum(16**i for i in mask)
                expected.append((name, w, ",".join(map(str, mask)), 210*(16**6+value)+8))
    assert expected == [(r["centre"], int(r["flips"]), r["positions_from_low_end"],
                         int(r["N"])) for r in rows]
    targets = sorted({n+j for _, _, _, n in expected for j in (0, 2)})
    prime_limit = max(isqrt(targets[-1]), targets[-1]//ceil_root(targets[0]**7, 20)+2)
    primes = primes_through(prime_limit)
    ends = {t: recount(t, primes) for t in targets}
    groups = {}
    for row in rows:
        n = int(row["N"])
        pair = [ends[n], ends[n+2]]
        for side, result in zip(("lower", "upper"), pair):
            names = ("D12", "D21", "outer_prime_pairs", "ordered_weight_floor", "phi")
            assert [int(row[f"{side}_{k}"]) for k in names] == list(result[:5])
            assert decimal_floor(result[5], 9) == row[f"{side}_prime_qualification_floor"]
        total = sum(v[0]+v[1] for v in pair)
        for den, key in ((6, "integer"), (7, "length")):
            ratio = total / sum(v[den] for v in pair)
            assert decimal_floor(ratio, 10) == row[f"{key}_mixed_ratio_floor"]
            assert int(ratio < Fraction(1, 40)) == int(row[f"{key}_mixed_low"])
        assert int(all(v[5] < 1 for v in pair)) == int(row["both_prime_uncertified"])
        groups.setdefault((row["centre"], row["flips"]), []).append((ratio, min(v[5] for v in pair)))
    print(f"{len(rows)} memberships, {len(targets)//2} starts, {len(targets)} endpoints")
    for group, values in groups.items():
        print(*group, len(values), *(decimal_floor(min(col), 10) for col in zip(*values)))
    print("minimum individual D/M (geometric length):",
          decimal_floor(min((v[0]+v[1])/v[7] for v in ends.values()), 10))


if __name__ == "__main__":
    main()
