"""J's numerical diagnostic for A #1754 on I's 273 prespecified starts.

The sums below are uncentered second moments of signed scores. A start in
both failure lists has both scores >=1, so every convex combination also
has square >=1 there. Log weights and the twin-prime constant use floats.
"""
from bisect import bisect_left
from math import fsum, isclose, log, prod

from check_common_half_shift import primes_through
from check_mod9_signed_prime_tables import totient_factor, trial_factors


REFERENCE_MEAN = .0293107251557
MIXED_GATE = .025
TWIN_CONSTANT = .6601618158468696


def old_scores(starts):
    """Compute the full ordered two-prime convolution, including the diagonal."""
    last = starts[-1] + 2
    primes = primes_through(last)
    weights = [0.] * (last + 1)
    for p in primes:
        weights[p] = log(p)
    for n in starts:
        ends = []
        for t in (n, n+2):
            half = t // 2
            off = fsum(weights[p]*weights[t-p] for p in primes[:bisect_left(primes, half)])
            actual = 2*off + weights[half]**2
            if t in (starts[0], last):
                full = fsum(weights[p]*weights[t-p] for p in primes[:bisect_left(primes, t+1)])
                assert isclose(actual, full, rel_tol=1e-14)
            scale = 2*TWIN_CONSTANT*t*prod((p-1)/(p-2) for p in set(trial_factors(t)) if p>2)
            gate = t*float(totient_factor(t))/400
            assert scale > gate
            ends.append((scale-actual)/(scale-gate))
        yield min(ends)


def compare(x, y):
    a = fsum(v*v for v in x)
    b = fsum(v*v for v in y)
    c = fsum(u*v for u, v in zip(x,y))
    curvature = fsum((u-v)**2 for u,v in zip(x,y))
    mixed_weight = min(1., max(0., (a-c)/curvature)) if curvature else 0.
    optimal = fsum(((1-mixed_weight)*u + mixed_weight*v)**2 for u,v in zip(x,y))
    print(f"sum x^2={a:.12g}  sum y^2={b:.12g}  sum xy={c:.12g}")
    print(f"Best single raw bound={min(a,b):.12g}; mixed weight={mixed_weight:.12g}; "
          f"convex raw bound={optimal:.12g}; improvement={min(a,b)-optimal:.12g}")


def main():
    from check_mixed_residual_scores import STARTS, endpoint_scores

    x = list(old_scores(STARTS))
    y, model_shift, signed_residual = [], [], []
    common_gap = REFERENCE_MEAN - MIXED_GATE
    for n in STARTS:
        ends = [endpoint_scores(t) for t in (n, n+2)]
        model = float(sum(s.model for s in ends))
        actual = sum(s.actual for s in ends)
        finite_baseline = fsum(s.v for s in ends)
        residue = fsum(s.e for s in ends)
        y.append((REFERENCE_MEAN - actual/model) / common_gap)
        model_shift.append((REFERENCE_MEAN - finite_baseline/model) / common_gap)
        signed_residual.append(-residue / (model*common_gap))
    assert all(isclose(v, a+b, abs_tol=1e-9) for v,a,b in zip(y,model_shift,signed_residual))
    both = sum(u>=1 and v>=1 for u,v in zip(x,y))
    assert (len(x), sum(u>=1 for u in x), sum(v>=1 for v in y), both) == (273, 0, 158, 0)
    print(f"273 starts, true old double lows=0, mixed failures=158, intersection={both}")
    print(f"x range [{min(x):.9g}, {max(x):.9g}]; y range [{min(y):.9g}, {max(y):.9g}]")
    compare(x,y)
    for label, part in (("finite model shift",model_shift), ("negative signed residual",signed_residual)):
        print(f"{label}: sum(x*part)={fsum(u*v for u,v in zip(x,part)):.12g}")


if __name__ == "__main__":
    main()
