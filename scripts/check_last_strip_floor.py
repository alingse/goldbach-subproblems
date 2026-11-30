# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.4.6"]
# ///
"""Certify the original 100th strip for W=2 and the complete mod-210 sample.

The last of the 100 strips on [1/800,1/4] has one hundredth of the integral
of f. Four fixed physical bins bound its positive and negative terms. Units of
the reported integer certificate are 2 log(2)^2/(1000 * SCALE).
For any endpoint left unresolved, evaluate the original quartic on each row
using its common integer denominator 3*T^4 and the same bit-length bounds.
"""
from fractions import Fraction
from math import ceil, isqrt

import numpy as np

from check_common_half_shift import primes_through
from check_outer_cell_costs import primitive, weight


X = 2**20
SCALE = 2**20
BINS = 4


def boundary(index):
    start, end = Fraction(1, 800), Fraction(1, 4)
    target = ((100-index)*primitive(start) + index*primitive(end)) / 100
    lo, hi = start, end
    for _ in range(50):
        mid = (lo + hi) / 2
        if primitive(mid) <= target:
            lo = mid
        else:
            hi = mid
    assert primitive(lo) <= target <= primitive(hi)
    return lo, hi


def cells():
    lo, hi = boundary(99)
    end = Fraction(1, 4)
    # Bracket the four equal physical subdivisions of the true last cell.
    brackets = [(lo + j*(end-lo)/BINS, hi + j*(end-hi)/BINS)
                for j in range(BINS+1)]
    # f decreases on [0, 1/4]. N/(N+2) >= X/(X+2).
    lower = [int(SCALE*weight(right_hi)) for _, right_hi in brackets[1:]]
    upper = [ceil(SCALE*weight(left_lo*Fraction(X, X+2))) for left_lo, _ in brackets[:-1]]
    assert lower[-1] == 0 and upper[-1] > 0
    assert all(0 <= l <= h for l, h in zip(lower, upper))
    return brackets, lower, upper


def row_tables():
    top = 2*X+2
    primes = np.asarray(primes_through(top), dtype=np.int64)
    prime = np.zeros(top+1, dtype=bool)
    prime[primes] = True
    numbers = np.arange(top+1, dtype=np.int64)
    least = numbers.copy()
    for p in primes[:np.searchsorted(primes, isqrt(top)+1)][::-1]:
        least[p*p::p] = p
    quotient = numbers // np.maximum(1, least)
    largest = quotient // np.maximum(1, least[quotient])
    # Charge every rough semiprime and every balanced triple, including any
    # repeated factors and any already-paid shapes. This overcounts losses.
    candidates = prime[quotient] | (prime[largest] & (largest**2 < numbers))
    log_floor = np.zeros(top+1, dtype=np.int16)
    for k in range(1, top.bit_length()):
        log_floor[2**k:2**(k+1)] = k
    return primes, prime, least, candidates, log_floor


def rowwise_floor(n, t, left, right, cutoff, primes, prime, least, candidates, precision=1):
    """Use the exact rational f(p/T) on every prime in the outer interval."""
    inner_start, inner_end = ceil(n*left[1]), ceil(n*right[0])
    lo, hi = primes.searchsorted([ceil(n*left[0]), ceil(n*right[1])])
    numerator = 0
    for prime_value in primes[lo:hi]:
        p = int(prime_value)
        r = t-p
        lp = (p**precision).bit_length()-1
        lr = (r**precision).bit_length()-1
        if prime[r] and inner_start <= p < inner_end:
            price = 738 * lp * lr
        elif candidates[r] and least[r] > cutoff:
            price = -262 * (lp+1) * (lr+1)
        else:
            continue
        y = (t-2*p)**2
        numerator += price*y*(4*y-t*t)
    return SCALE*numerator // (3*t**4*precision**2)


def check():
    brackets, weight_lo, weight_hi = cells()
    primes, prime, least, candidates, logs = row_tables()
    starts = range(X+(8-X)%210, 2*X+1, 210)
    minima = [None, None]
    finer_minima = [None, None]
    minimum_better = None
    unresolved = [0, 0]
    finer_unresolved = [0, 0]
    jointly_unresolved = 0
    cutoff = 1
    for n in starts:
        while (cutoff+1)**80 <= (n+2)**19:
            cutoff += 1
        # Positives use an inner interval, negatives an outer interval, even
        # at a subdividing boundary where the exact rational ceiling is unknown.
        inner, outer = [], []
        for (left_lo, left_hi), (right_lo, right_hi) in zip(brackets, brackets[1:]):
            inner.append(primes.searchsorted([ceil(n*left_hi), ceil(n*right_lo)]))
            outer.append(primes.searchsorted([ceil(n*left_lo), ceil(n*right_hi)]))
        floors = []
        for offset, t in enumerate((n, n+2)):
            floor = 0
            for i in range(BINS):
                a, b = inner[i]
                p = primes[a:b]
                r = t-p
                gain = int(np.sum(prime[r]*logs[p]*logs[r], dtype=np.int64))
                a, b = outer[i]
                p = primes[a:b]
                r = t-p
                pay = candidates[r] & (least[r] > cutoff)
                loss = int(np.sum(pay*(logs[p]+1)*(logs[r]+1), dtype=np.int64))
                floor += 738*weight_lo[i]*gain - 262*weight_hi[i]*loss
            floors.append(floor)
            bound = (floor, n)
            minima[offset] = min(minima[offset], bound) if minima[offset] is not None else bound
            unresolved[offset] += floor <= 0
            if floor <= 0:
                floor = rowwise_floor(n, t, brackets[0], brackets[-1], cutoff,
                                      primes, prime, least, candidates)
            improved = (floor, n)
            previous = finer_minima[offset]
            finer_minima[offset] = min(previous, improved) if previous is not None else improved
            finer_unresolved[offset] += floor <= 0
        better = (max(floors), n)
        minimum_better = min(minimum_better, better) if minimum_better is not None else better
        jointly_unresolved += max(floors) <= 0
    print("starts", len(starts), "unresolved endpoints", unresolved,
          "unresolved at both endpoints", jointly_unresolved)
    print("minimum lower endpoint certificate and N", minima[0])
    print("minimum upper endpoint certificate and N", minima[1])
    print("minimum better endpoint in the four-bin test", minimum_better)
    print("endpoints unresolved after rowwise fallback", finer_unresolved)
    print("minimum lower, upper certificates after rowwise fallback", finer_minima)
    assert len(starts) == 4993 and minimum_better[0] > 0
    assert finer_unresolved == [0, 0] and min(v[0] for v in finer_minima) > 0

    # After clearing cell 100, I's original masks left just this one unordered
    # pair among the 678 members of the geometric mixed/qualification proxy.
    n = 1084238
    cutoff = 1
    while (cutoff+1)**80 <= (n+2)**19:
        cutoff += 1
    for i in (22, 59):
        floors = [rowwise_floor(n, t, boundary(i-1), boundary(i), cutoff,
                                primes, prime, least, candidates, precision=16)
                  for t in (n, n+2)]
        print("last proxy pair at N", n, "cell", i, "endpoint floors", floors)
        assert floors[1] > 0


if __name__ == "__main__":
    check()
