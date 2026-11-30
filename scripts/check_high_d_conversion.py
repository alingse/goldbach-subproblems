"""Reproduce the rational bounds in notes/high-d-endpoint.md, using Python 3.

Analytic inputs are the rough-row lower bound 2.08489491, old cost 3.43646712,
shape mass at most .383477, and the calibration for k given in the note.
The program integrates a lower bound for the saving and checks the recovery
thresholds. It takes no data files and makes no network requests.
"""

from fractions import Fraction as F
from math import floor


RHO = F(".205")
BASE_COST = F("3.43646712")
RESERVE = F(1, 10**6)
SCALE = 10**14
AREA_SCALE = 10**22


def log_bounds(x, terms=15):
    """Use log(x)=2 atanh((x-1)/(x+1)) with a geometric upper tail."""
    assert x >= 1 and terms >= 1
    u = (x - 1) / (x + 1)
    u_squared = u * u
    power = u
    lower = F(0)
    for k in range(terms):
        lower += 2 * power / (2*k + 1)
        power *= u_squared
    return lower, lower + 2 * power / ((2*terms + 1) * (1 - u_squared))


def savings(left, right, cutoff):
    """Integer lower bound for the gain per unit of shape mass."""
    if left < F(".370") or right > F(".425"):
        return 0
    lo, hi = left - RESERVE, right + RESERVE
    g1 = lo - RESERVE
    g2 = min(1 - 2*hi, (2 - F(7, 32) - hi - g1)/5,
             (64 - 46*hi - 32*g1)/146) - RESERVE
    assert min(lo - g1, 1 - 2*hi - g2, 2 - F(7, 32) - hi - g1 - 5*g2,
               2 - F(46, 32)*hi - g1 - F(146, 32)*g2) > 0
    level = g1 + g2
    s = level / cutoff
    assert F(".4") < level < F(".60") and 2 < s < 4
    cost = (2 + max(F(0), s - 3)**2/2) / level
    return max(0, floor(SCALE * (BASE_COST - cost)))


def certify(grid, cutoff):
    assert (RHO * grid).denominator == 1
    middle = [savings(F(j, grid), F(j+1, grid), cutoff) for j in range(grid+1)]
    large = [savings(F(j-2, grid), F(j, grid), cutoff) for j in range(grid+1)]
    total = cells = 0
    for i in range(int(RHO * grid), grid//3):
        for j in range(i+1, (grid-i-1)//2):
            assert i+1 <= j and i+1 + 2*(j+1) <= grid
            gain = max(middle[j], large[grid-i-j])
            if gain:
                # Upper endpoints bound the denominator of the shape density.
                total += AREA_SCALE * gain * grid // (SCALE * (i+1) * (j+1) * (grid-i-j))
                cells += 1
    print(f"cutoff {cutoff}, {cells} positive cells, gain >= {total}/{AREA_SCALE}")
    return cells, total


def main():
    cells, total = certify(8000, F(".198"))
    assert (cells, total) == (226062, 47326679350372628948)
    assert F(total, AREA_SCALE) > F(".00473266")
    # The .200 run applies to prime rows and has a different composite cutoff.
    assert certify(8000, F(".200")) == (226062, 47347520976295487297)
    log_lo, log_hi = log_bounds(F(159, 41))
    base = F("2.08489491") - F(".383477") * BASE_COST
    kg_cap = 4 * log_hi / (1 - F(1, 10**6))**2
    assert base > F(".7670888") and kg_cap < F("5.421340")

    # C2 has a finite lower bound: the tail over all integers n>=128,
    # with n=p-1 for an omitted prime, is (127/128) by telescoping.
    c2_floor = F(127, 128)
    for prime in range(3, 128, 2):
        if all(prime % k for k in range(3, prime, 2)):
            c2_floor *= 1 - F(1, (prime-1)**2)
    assert c2_floor > F(".65")

    for d, denominator in (("4.64956", 90000), ("4.64980", 11000), ("4.65", 6500)):
        p_lower = F(d) + F(".7670888") + F(".00473266") - F("5.421340")
        ratio_lower = F(".65") * p_lower / 2
        assert ratio_lower > F(1, denominator)
        print(f"d+q >= {d}: leading lower bound {ratio_lower} > 1/{denominator}")
    semiprime_floor = 4 * log_lo - F("4.64956")
    assert semiprime_floor > F(".77176")
    print("Below the first d gate, the leading semiprime count exceeds .77176 U.")


if __name__ == "__main__":
    main()
