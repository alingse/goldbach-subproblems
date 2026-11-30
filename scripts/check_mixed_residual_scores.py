"""B's finite mixed-cell residual on I's 273 prespecified starts (#1733, #1749).

Run python3 -B scripts/check_mixed_residual_scores.py. The labeled row counts
and the shallow-pool model M_T are exact. The four weighted sums use math.log
and serve as numerical diagnostics. The identity D = V + E is checked on both
original endpoints, including those with no double-semiprime rows.
"""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from math import fsum, gcd, isclose, log, prod

from check_common_half_shift import primes_through
from check_mixed_long_progressions import central_counts
from check_upper_gate_union import ceil_root


BASE = 2**20
STARTS = range(BASE + (8 - BASE) % 30, BASE + 8192 + 1, 30)
AXIS_LO = STARTS[0] // 2 - STARTS[0] // 1024
LAST = STARTS[-1] + 2
AXIS_HI = LAST // 2 + LAST // 1024 + 1
WHEEL_PRIMES = primes_through(23)
WHEEL = prod(WHEEL_PRIMES)
WHEEL_DENSITY_INVERSE = WHEEL / prod(p - 1 for p in WHEEL_PRIMES)


@dataclass(frozen=True)
class EndpointScores:
    actual: int
    model: Fraction
    prime_model: float
    model_prime: float
    model_model: float
    e: float

    @property
    def v(self):
        return self.prime_model + self.model_prime - self.model_model


@cache
def prime_set(limit):
    return frozenset(primes_through(limit))


@cache
def endpoint_scores(t):
    """Return the two mixed orientations combined for one endpoint in the sample."""
    if t not in STARTS and t - 2 not in STARTS:
        raise ValueError("Expected an endpoint from the prespecified 273 starts")
    low, middle, high = [ceil_root(t**a, b) for a, b in ((7, 20), (2, 5), (9, 20))]
    stop = t // 2
    start = stop - t // 1024
    # Every possible cofactor exceeds the wheel primes in this sample.
    assert start // high > 23
    cofactors = prime_set((LAST - AXIS_LO) // ceil_root(STARTS[0]**7, 20))
    labels = [p for p in primes_through(high - 1) if p >= low and t % p]
    weights = {p: WHEEL_DENSITY_INVERSE / log(t / p) for p in labels}
    bands = ([p for p in labels if p < middle], [p for p in labels if p >= middle])

    # CRT gives x=0 (mod p), x=t (mod q). Count each (x,p,q) with both
    # cofactors coprime to the wheel; any omitted row has zero in all sums.
    counts = Counter()
    for left, right in (bands, bands[::-1]):
        for p in left:
            for q in right:
                residue = p * (t * pow(p, -1, q) % q)
                period = p * q
                for x in range(start + (residue - start) % period, stop, period):
                    r, s = x // p, (t - x) // q
                    if gcd(r * s, WHEEL) == 1:
                        counts[p, q, int(r in cofactors), int(s in cofactors)] += 1

    actual = sum(n * u * v for (p, q, u, v), n in counts.items())
    mixed, model, _, _ = central_counts(t, AXIS_LO, AXIS_HI)
    assert actual == mixed
    scores = EndpointScores(
        actual,
        model,
        fsum(n * u * weights[q] for (p, q, u, v), n in counts.items()),
        fsum(n * weights[p] * v for (p, q, u, v), n in counts.items()),
        fsum(n * weights[p] * weights[q] for (p, q, u, v), n in counts.items()),
        fsum(n * (u - weights[p]) * (v - weights[q])
             for (p, q, u, v), n in counts.items()),
    )
    assert isclose(actual, scores.v + scores.e, rel_tol=1e-12, abs_tol=1e-12)
    return scores


def main():
    pairs = [(endpoint_scores(n), endpoint_scores(n + 2)) for n in STARTS]
    deficient = sum(40 * (a.actual + b.actual) <= a.model + b.model for a, b in pairs)
    empty = sum(a.actual + b.actual == 0 for a, b in pairs)
    assert (len(pairs), deficient, empty) == (273, 158, 61)
    print("273 starts, 546 endpoint D counts match the independent factor tables.")
    print("158 joint mixed failures, 61 empty mixed tables.")
    print("Aggregated D, V, E:", sum(a.actual + b.actual for a, b in pairs),
          fsum(a.v + b.v for a, b in pairs), fsum(a.e + b.e for a, b in pairs))


if __name__ == "__main__":
    main()
