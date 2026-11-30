"""Rational enclosures of the four- and six-moment phase constants.

For an orbit of length q, A(t) is the mean of |cos(pi(t+j/q))|^p.
The integral of A^(a/p) on the unit circle equals its average on [0,1/(2q)]
by periodicity and reflection. Output endpoints are rounded outwards.
"""

from fractions import Fraction as F
from functools import lru_cache


SCALE = 10**11
PANELS = 1024  # per reflection chamber


def atan_bounds(denominator):
    x = F(1, denominator)
    lower = sum((-1)**k * x**(2*k+1) / (2*k+1) for k in range(12))
    return lower, lower + x**25 / 25


atan5 = atan_bounds(5)
atan239 = atan_bounds(239)
# Machin's identity. The exact pi enclosure is narrowed to simpler rationals.
PI_LO, PI_HI = F(3141592653589, 10**12), F(3141592653590, 10**12)
assert PI_LO < 16 * atan5[0] - 4 * atan239[1]
assert 16 * atan5[1] - 4 * atan239[0] < PI_HI < 4


def cos_partial(x, degree):
    term = total = F(1)
    for j in range(1, degree//2 + 1):
        term *= -x*x / (2*j*(2*j-1))
        total += term
    return total


@lru_cache(maxsize=None)
def cos_bounds(t):
    """Integer bounds for SCALE*cos(pi*t) on the decreasing quarter wave."""
    assert 0 <= t <= F(1, 2)
    # The alternating tail starts after degree 14 or 16, where terms decrease.
    lower = SCALE * cos_partial(PI_HI * t, 14)
    upper = SCALE * cos_partial(PI_LO * t, 16)
    return max(0, lower // 1), min(SCALE, -(-upper // 1))


def root_floor(n, k):
    """Return the largest integer r with r**k <= n."""
    lo, hi = 0, 1 << ((n.bit_length()+k-1)//k)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**k <= n:
            lo = mid
        else:
            hi = mid
    return hi if hi**k <= n else lo


def scaled_power(x, power, upper):
    """Round SCALE * x**power down or up, using integer comparisons only."""
    assert x >= 0
    u, v = power.numerator, power.denominator
    num = SCALE**v * x.numerator**u
    den = x.denominator**u
    r = root_floor(num//den, v)
    assert r**v * den <= num < (r+1)**v * den
    return r + int(upper and r**v * den != num)


@lru_cache(maxsize=None)
def cosine_power(t, p):
    lo, hi = cos_bounds(t)
    return scaled_power(F(lo, SCALE), p, False), scaled_power(F(hi, SCALE), p, True)


def certify(orbit, p, a):
    r = a/p
    mesh = 2*orbit*PANELS
    lower_sum = upper_sum = 0
    for i in range(PANELS+1):
        lower = upper = 0
        for j in range(orbit):
            index = (i + 2*PANELS*j) % mesh
            t = F(min(index, mesh-index), mesh)
            c_lo, c_hi = cosine_power(t, p)
            lower += c_lo
            upper += c_hi
        multiplicity = 1 if i in (0, PANELS) else 2
        lower_sum += multiplicity * scaled_power(F(lower, orbit*SCALE), r, False)
        upper_sum += multiplicity * scaled_power(F(upper, orbit*SCALE), r, True)

    # For g=|cos(pi*t)|^p, g' is absolutely continuous since p>1;
    # between successive zeros and maxima its magnitude has a single maximum
    # (proportional to sin(x)*cos(x)^(p-1)). Thus int |g''| <= 4*pi*p.
    # The orbit mean satisfies 1/2 <= A <= 1, since the mean of cos^2 is
    # 1/2 for q>=2 and p<=2. Also |A'|<=pi*p and int |A''|<=4*pi*p.
    # Chain rule gives int |(A^r)''| <= 2*r*(r-1)*(pi*p)^2 + 4*r*pi*p.
    # The linear interpolation error on a cell of length h uses the kernel
    # (t-left)*(right-t)/2 <= h^2/8. Sum it over the full unit circle.
    assert orbit >= 2 and 1 < p <= 2 and 1 <= r <= 2
    curvature = 2*r*(r-1)*(PI_HI*p)**2 + 4*r*PI_HI*p
    error = curvature/(8*mesh**2)
    divisor = 2*PANELS*SCALE
    integral_lo = F(lower_sum, divisor) - error
    integral_hi = F(upper_sum, divisor) + error
    return (scaled_power(integral_lo, 2/a, False),
            scaled_power(integral_hi, 2/a, True))


if __name__ == "__main__":
    for q in (3, 6):
        for moment, p, a, target in (
            (4, F(4, 3), F(2), F(442, 1000)),
            (6, F(6, 5), F(3, 2), F(428, 1000)),
        ):
            lo, hi = certify(q, p, a)
            assert 0 <= lo <= hi < SCALE * target
            print(f"q={q} moment={moment}: [{lo}/{SCALE}, {hi}/{SCALE}] < {target}")
