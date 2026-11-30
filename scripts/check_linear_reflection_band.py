"""Finite arithmetic used in the linear reflection sieve on the actual thick windows."""
from fractions import Fraction
from itertools import combinations
from math import gcd, lcm, prod

from check_reflected_sieve import log_bounds


def main():
    progressions = tails = norms = 0
    for target in (18, 20, 34, 56, 72):
        primes = [p for p in (3, 5, 7, 11) if target % p]
        h = {p: Fraction(1, p-2) for p in primes}
        total = 1 + sum(h.values())
        period = prod(primes)
        units = [n for n in range(1, period+1) if gcd(n, period) == 1]
        energy = 0
        for n in units:
            marked = [p for p in primes if (target-n) % p == 0]
            weight = 1 - sum((1+h[p])/total for p in marked)
            pairs = sum((target-n) % (p*q) == 0 for p, q in combinations(primes, 2))
            assert len(marked)**2 == len(marked) + 2*pairs
            energy += weight**2
            tails += 1
        assert energy / len(units) == 1 / total
        norms += 1
        for p in primes:
            for outer in range(1, 14):
                for sieve in range(1, 14):
                    step = lcm(outer, sieve) * p
                    hits = [n for n in range(2*step) if n % outer == n % sieve == 0
                            and (n-target) % p == 0]
                    if (outer*sieve) % p == 0:
                        assert not hits
                    else:
                        assert len(hits) == 2 and hits[1] - hits[0] == step
                    progressions += 1
    lo, hi = log_bounds(Fraction(2), 18)
    assert Fraction('0.59061') < 1/(1+hi) <= 1/(1+lo) < Fraction('0.59062')
    print(f"finite_unit_norms={norms} quadratic_marker_rows={tails} type_I_progressions={progressions}")
    print("double_endpoint_coefficient in (0.59061,0.59062)")


if __name__ == '__main__':
    main()
