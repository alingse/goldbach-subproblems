"""I. Certified two-column overlap for the first frozen mod-210 member in the p=97 list."""

import csv
from argparse import ArgumentParser
from fractions import Fraction
from math import isqrt
from pathlib import Path

from check_all_extreme_endpoints_2pow32 import decimal_floor, log_lower
from check_common_half_shift import primes_through
from check_opposite_divisor_witnesses import distinct_factors, prime_segment


def totient(n):
    result = n
    for factor in distinct_factors(n):
        result = result // factor * (factor - 1)
    return result


def check(output):
    p, wheel = 97, 210
    origin = 6**12 + 122
    members = [(i, origin+30*b) for i, b in enumerate(2*p*i + i*i % p for i in range(p))
               if (origin+30*b) % wheel == 8]
    anchor_index, n = members[0]
    others = members[1:]
    prime_list = primes_through(isqrt(origin+60*p*p+2)+1)
    phi_wheel = totient(wheel)
    ends = {}
    for h in (0, 2):
        anchor = n+h
        first, stop = (anchor+7)//8, (9*anchor+63)//64
        triple = {t: 0 for _, t in others}
        independent = dict(triple)
        pairs = 0
        for start in range(first, stop, 2**20):
            end = min(stop, start+2**20)
            low_flags = prime_segment(start, end-1, prime_list)
            bottom, top = anchor-end+1, others[-1][1]+h-start
            high_flags = prime_segment(bottom, top, prime_list)
            def partner(t):
                return int.from_bytes(high_flags[t-end+1-bottom:t-start+1-bottom], "big")
            both = int.from_bytes(low_flags, "little") & partner(anchor)
            pairs += both.to_bytes(end-start, "little").count(1)
            for _, t in others:
                triple[t] += (both & partner(t+h)).to_bytes(end-start, "little").count(1)
            # Coordinate summation over every actual anchored first prime.
            pos = low_flags.find(b"\x01")
            while pos >= 0:
                x = start+pos
                if high_flags[anchor-x-bottom]:
                    for _, t in others:
                        independent[t] += high_flags[t+h-x-bottom]
                pos = low_flags.find(b"\x01", pos+1)
        assert triple == independent
        phi = totient(anchor)
        pair_weight_floor = int(2*log_lower(first)*log_lower(anchor-stop+1))
        log_partner_floor = int(log_lower(origin+h-stop+1))
        ratio_per_row = Fraction(len(others)*pair_weight_floor*phi_wheel*log_partner_floor*phi,
                                 30*p*anchor**2)
        ends[h] = triple, ratio_per_row, pair_weight_floor, log_partner_floor, phi, pairs
    records = []
    for i, t in others:
        values = []
        ratios = []
        for h in (0, 2):
            triples, scale, log_weight, partner_log, phi, pairs = ends[h]
            value = scale*triples[t]
            ratios.append(value)
            values.extend((triples[t], log_weight, partner_log, phi, pairs, decimal_floor(value, 10)))
        records.append(("I", p, anchor_index, n, len(others), i, t, *values,
                        int(ratios[0] > Fraction(1, 100)), int(ratios[1] > Fraction(1, 100))))
    print("first member", anchor_index, n, "other frozen members", len(others))
    print("anchor / strip true pair counts", ends[0][-1], ends[2][-1])
    for h in (0, 2):
        triples, scale = ends[h][:2]
        min_t = min(triples, key=triples.get)
        print("h", h, "minimum certified normalized overlap", decimal_floor(scale*triples[min_t], 10),
              "target base", min_t, "minimum true triples", triples[min_t])
    print("both exceed .01", sum(row[-2] and row[-1] for row in records),
          "neither certified above .01", sum(not(row[-2] or row[-1]) for row in records))
    if output is not None:
        fields = ("triple_count", "pair_weight_floor", "partner_log_floor", "phi_anchor",
                  "anchor_strip_prime_pairs", "normalized_overlap_lower")
        with output.open("w", encoding="utf-8", newline="") as fp:
            writer = csv.writer(fp, delimiter="\t", lineterminator="\n")
            writer.writerow(["author", "p", "anchor_index", "N", "number_of_neighbors",
                             "neighbor_index", "neighbor_base"] +
                            [f"{side}_{x}" for side in ("low", "high") for x in fields] +
                            ["low_above_one_percent", "high_above_one_percent"])
            writer.writerows(records)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=Path)
    check(parser.parse_args().rows)
