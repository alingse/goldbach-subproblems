# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.4.6"]
# ///
"""I (#1797). Regenerate the complete [2^20, 2^21] table for N = 8 mod 210.

Use uv run --script scripts/check_mod210_low_list.py [--rows output.tsv].
The proxy lists contain starts for which both strips fail to certify /400.
The last qualification strip or its full-range fallback certifies each endpoint.
The TSV records integer-count masses. Both the integer-count and geometric
length masses are computed from the same local density in the main loop.
"""

from argparse import ArgumentParser
from bisect import bisect_left
from fractions import Fraction
from hashlib import sha256
from math import ceil, isqrt
from pathlib import Path

import numpy as np

from check_common_half_shift import primes_through
from check_mixed_long_progressions import local_density, two_order_weight
from check_mod9_signed_prime_tables import totient_factor, trial_factors
from check_upper_gate_union import ceil_root


POWERS = ((13, 40), (7, 20), (2, 5), (9, 20))
TABLE_SHA256 = "9557c323a699fefedb2d2809cd166e6ad6bef85c1cff804bb769d5fa9fc5a56c"


X = 2**20
SCALE = 2**20


def certificate(values):
    """Compute three nonnegative polynomial upper bounds from four moments."""
    a0, a1, a2, a3, a4 = [sum(v**j for v in values) for j in range(5)]
    b = max(Fraction(0), Fraction(-a1, a2)) if a2 else Fraction(0)
    linear = a0 + 2*b*a1 + b*b*a2
    best = linear
    det = a2*a4-a3*a3
    if det:
        b, c = Fraction(a3*a2-a4*a1, det), Fraction(a3*a1-a2*a2, det)
        if b >= 0 and c >= 0:
            best = min(best, a0+b*a1+c*a2)
    # y is stored as an integer in units of SCALE. On a failure its
    # normalized value z is in [0,1], so 1 + a*z*(1-z) is at least 1.
    # The squared polynomial stays nonnegative for every other member.
    first = Fraction(a1, SCALE) - Fraction(a2, SCALE**2)
    second = Fraction(a2, SCALE**2) - 2*Fraction(a3, SCALE**3) + Fraction(a4, SCALE**4)
    coefficient = max(Fraction(0), -first / second) if second else Fraction(0)
    capped = a0 + 2*coefficient*first + coefficient**2*second
    return int(linear), int(best), int(capped)


def audit(path):
    first = X+(8-X)%210
    starts = range(first, 2*X+1, 210)
    top = 2*X+2
    primes = primes_through(top)
    prime = np.zeros(top+1, dtype=np.uint8)
    prime[primes] = 1
    smallest = np.arange(top+1, dtype=np.int32)
    for p in reversed(primes[:bisect_left(primes, isqrt(top)+1)]):
        smallest[p*p::p] = p
    semiprime = np.zeros(top+1, dtype=np.int32)
    number = np.arange(2, top+1, dtype=np.int32)
    small = smallest[2:]
    quotient = number//small
    semiprime[2:] = np.where((quotient > small) & (prime[quotient] != 0), small, 0)

    a = X//16
    unit_fixed = two_order_weight(a, X-a-X//512)
    unit_moving = two_order_weight(a, X-a-(top+559)//560)
    q0, q_width = X//8, X//128
    unit_qual = two_order_weight(q0, X-q0-q_width)
    full_unit = two_order_weight(2, X//2)

    def pairs(t, lo, width):
        stop = lo+width
        return int(np.count_nonzero(prime[lo:stop] & prime[t-stop+1:t-lo+1][::-1]))

    records, fixed, moving, true_d = [], [], [], []
    scores = {"integer count": [], "geometric length": []}
    flips = []
    direct_at = {starts[0], starts[len(starts)//2], starts[-1]}
    for n in starts:
        msum, geometric_sum, dsum = Fraction(), Fraction(), 0
        proof = [[], [], []]
        for t in (n, n+2):
            z, l, m, h = [ceil_root(t**p, q) for p, q in POWERS]
            stop = t // 2
            start = stop - t // 1024
            left, right = semiprime[start:stop], semiprime[t-stop+1:t-start+1][::-1]
            hits = int(np.count_nonzero((l <= left) & (left < m) & (m <= right) & (right < h)))
            hits += int(np.count_nonzero((m <= left) & (left < h) & (l <= right) & (right < m)))
            if n in direct_at:
                by_products = set()
                for p in primes[bisect_left(primes,l):bisect_left(primes,h)]:
                    for q in primes[bisect_left(primes,(start+p-1)//p):bisect_left(primes,(stop+p-1)//p)]:
                        y = t-p*q
                        v = int(smallest[y])
                        if l <= v < h and bool(prime[y//v]) and (v < m) != (p < m):
                            by_products.add(p*q)
                assert len(by_products) == hits
            divisors = tuple(p for p in trial_factors(t) if p < z)
            density = local_density(z, divisors)
            model = (stop-start) * density
            geometric_sum += Fraction(t, 1024) * density
            phi = int(t / totient_factor(t))
            counts = (pairs(t,a,X//512), pairs(t,a,(t+559)//560), pairs(t,q0,q_width))
            for group, unit, c in zip(proof,(unit_fixed,unit_moving,unit_qual),counts):
                group.append(400*phi*c*unit > t*t)
            fallback = -1
            if not proof[2][-1]:
                fallback = pairs(t,2,t//2-2)
                proof[2][-1] = 400*phi*fallback*full_unit > t*t
                assert proof[2][-1]
            msum += model
            dsum += hits
            records.append(("I",n,t,hits,model.numerator,model.denominator,*counts,phi,fallback))
        fixed.append(not any(proof[0]))
        moving.append(not any(proof[1]))
        true_d.append(not any(proof[2]))
        for label, mass in (("integer count", msum), ("geometric length", geometric_sum)):
            y = 1 - 40*dsum/mass
            assert y != 0
            scores[label].append((ceil(SCALE*y), y > 0))
        if (40*dsum < msum) != (40*dsum < geometric_sum):
            assert msum < 40*dsum < geometric_sum
            flips.append((n, dsum, msum, geometric_sum))
    raw = ("author\tN\tT\tDmix\tM_num\tM_den\tfixed_pairs\tmoving_pairs\tqualification_pairs"
           "\tphi\tfull_if_required\n"+"".join("\t".join(map(str,x))+"\n" for x in records)).encode()
    assert len(starts) == 4993 and len(records) == 9986
    assert sum(true_d) == 0 and sha256(raw).hexdigest() == TABLE_SHA256
    if path:
        path.write_bytes(raw)
    assert [(n, total) for n, total, _, _ in flips] == [(1882658, 2)]
    for n, total, integer, geometric in flips:
        i = starts.index(n)
        assert fixed[i] and not moving[i]
        print(f"Changed N={n}, mixed rows={total}, integer mass={float(integer):.6f}, "
              f"geometric mass={float(geometric):.6f}, fixed proxy only")
    for convention, samples in scores.items():
        values, all_f = zip(*samples)
        integer = convention == "integer count"
        assert sum(all_f) == (1876 if integer else 1877)
        print(convention, "whole dyadic", len(starts), starts[0], starts[-1], "F", sum(all_f),
              "D", sum(true_d), "true D and F", sum(d and f for d,f in zip(true_d,all_f)))
        for label, selected in (("fixed",fixed),("moving",moving)):
            observed = [y for y,flag in zip(values,selected) if flag]
            joint = sum(f and flag for f,flag in zip(all_f,selected))
            bounds = certificate(observed)
            assert joint <= min(bounds)
            if label == "fixed":
                assert len(observed) == 3934 and joint == (1407 if integer else 1408)
            else:
                assert len(observed) == 1894 and joint == 678
            expected_bounds = {
                ("integer count", "fixed"): (3385, 3385, 2936),
                ("integer count", "moving"): (1615, 1615, 1382),
                ("geometric length", "fixed"): (3386, 3386, 2936),
                ("geometric length", "moving"): (1616, 1616, 1383),
            }
            assert bounds == expected_bounds[convention, label]
            print(label, "proxy", len(observed), "joint", joint, "linear-square, quadratic-square, bounded-score upper",
                  bounds, "two individual smaller", min(len(observed), sum(all_f)))
    _, all_f = zip(*scores["integer count"])
    for lo, hi in ((100,109),(111,113),(115,200)):
        ids = [i for i,n in enumerate(starts) if lo*X <=100*n<=hi*X]
        print("integer-count window",lo,hi,"starts",len(ids),"fixed",sum(fixed[i] for i in ids),
              "moving",sum(moving[i] for i in ids),"mixed",sum(all_f[i] for i in ids))
    print("weights, scale, file SHA256",unit_fixed,unit_moving,unit_qual,SCALE,sha256(raw).hexdigest())


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--rows",type=Path)
    audit(parser.parse_args().rows)
