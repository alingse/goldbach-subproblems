"""Exact lower Riemann sums for the C/E variants in notes/high-d-endpoint.md.

Recomputes all shape integrals. The rough-row density, shape-volume upper
bound, original cost and analytic calibration are inputs stated in the note.
Run in a public checkout with python3 -B scripts/check_marked_shape_gains.py.
"""

from fractions import Fraction as F
from functools import lru_cache
from math import isqrt

from check_high_d_conversion import log_bounds

OLD = F("3.43646712")
GAIN_SCALE = 10**10
MASS_SCALE = 10**18


def lower_level(lo, hi, cap):
    return min(1 - hi, (57 + 96 * lo) / 160, (32 + 34 * lo) / 73, cap) - F(1, 100000)


def integrate(grid, cap):
    # i/grid <= u <= (i+1)/grid and j/grid <= v <= (j+1)/grid.
    # The third axis has twice this width. Use just one winning axis per cell.
    axis = [combined_interval_gain(F(i, grid), F(i + 1, grid), cap) for i in range(grid)]
    third = [combined_interval_gain(F(i - 2, grid), F(i, grid), cap) for i in range(grid)]
    lower = cells = overlap = 0
    for i in range((205 * grid + 999) // 1000, grid // 3):
        for j in range(i + 1, (grid - i - 3) // 2 + 1):
            k = grid - i - j
            best = max(axis[j], third[k])
            if best:
                cells += 1
                overlap += bool(axis[j] and third[k])
                lower += MASS_SCALE * best * grid // (GAIN_SCALE * (i + 1) * (j + 1) * k)
    return F(lower, MASS_SCALE), cells, overlap


def mark_level(t):
    theta = F(7, 32)
    return min((1 + t) / 2, (1 - (F(3, 2) - 2 * theta) * t) / (1 + theta),
               1 - (theta + 3 * t) / 2) - F(1, 10000)


@lru_cache(maxsize=2)
def credit_tails(step=100):
    # Fixed H/C lower sieve on x/P^-(x), summed from beta to .198.
    grid = 100000
    tail = 0
    result = {F(".198"): F(0)}
    for i in range(19799, 15999, -1):
        a, b = F(i, grid), F(i + 1, grid)
        level = min(mark_level(a), mark_level(b))
        if level > 3 * b:
            x = level / b - 2
            t = (x - 1) / (x + 1)
            log_floor = 2 * (t + t**3 / 3)
            credit = 2 * (b - a) * log_floor / (b * (level - a))
            tail += credit.numerator * MASS_SCALE // credit.denominator
        if i % step == 0:
            result[a] = F(tail, MASS_SCALE)
    return result


@lru_cache(maxsize=None)
def gain_with_marked(level_index):
    v = F(level_index, 10000)
    if v < F(".56"):
        return 0
    best = F(0)
    for beta, credit in credit_tails().items():
        w = max(F(0), v / beta - 3)
        assert w < 1
        # 2 log(1+s)/(2+s) <= s-s^2/(2+w) for 0 <= s <= w.
        upper = (2 + w**2 / 2 - w**3 / (3 * (2 + w))) / v
        best = max(best, OLD - upper + credit)
    return best.numerator * GAIN_SCALE // best.denominator


def combined_interval_gain(lo, hi, cap):
    v = lower_level(lo, hi, cap)
    return gain_with_marked(v.numerator * 10000 // v.denominator)


THETA = F(7, 32)
SLACK = F(1, 10**6)


def compound_level(lo, hi):
    first = lo - SLACK
    second = min(1 - 2*hi,
                 (2 - THETA - hi - first)/5,
                 (2 - (1 + 2*THETA)*hi - first)/(5 - 2*THETA)) - SLACK
    assert first < lo and 2*hi + second < 1
    assert THETA + hi + first + 5*second < 2
    assert (1 + 2*THETA)*hi + first + (5 - 2*THETA)*second < 2
    assert second > 0 and first + second < F(".6")
    return first + second


def saving(lo, hi):
    level = compound_level(lo, hi)
    assert 2*F(".198") < level < F(".590") < 3*F(".198")
    return max(F(0), OLD - 2/level)


def product_axis_gain(mesh=100000):
    eta, other = F(".205"), F(".22")
    totals = [0, 0]
    scale = 10**20
    for i in range(int(2*eta*mesh), int(F(".418")*mesh)):
        left, right = F(i, mesh), F(i+1, mesh)
        improvement = saving(left, right)
        if not improvement:
            continue
        # log((s-eta)/eta) >= 2(s-2eta)/s, increasing in s.
        pair_density = 2*(left-2*eta) / (left*right*(1-left))
        # Both remaining factors on the four-prime table have exponent >= .22.
        last_log = 2*(1-right-2*other)/(1-right)
        value = improvement * pair_density / mesh
        totals[0] += int(scale * value)
        totals[1] += int(scale * value * last_log)
    return tuple(F(x, scale) for x in totals)


def supported_gain(left, right):
    level = compound_level(left, right)
    return gain_with_marked(level.numerator * 10000 // level.denominator)


def triple_pair_gain():
    mesh, mass_scale = 100000, 10**20
    total = positive = 0
    eta = F(".205")
    for j in range(41000, 44000):
        left, right = F(j, mesh), F(j+1, mesh)
        gain = supported_gain(left, right)
        if gain:
            density = 2*(left-2*eta)/(left*right*(1-left))
            total += int(F(gain, GAIN_SCALE) * density * mass_scale / mesh)
            positive += 1
    return F(total, mass_scale), positive


def four_factor_gain(mesh=4000):
    mass_scale = 10**20
    assert mesh % 1000 == 0
    cut = 205*mesh//1000

    @lru_cache(maxsize=None)
    def gain(i, width):
        return supported_gain(F(i, mesh), F(i+width, mesh))

    # Only the largest prime and pairs from the three smaller primes are used.
    # The exact support for each fixed choice can therefore be certified before visiting the cells.
    pair = [gain(i, 2) if 2*cut <= i <= 44*mesh//100 else 0 for i in range(mesh+1)]
    large = [gain(i-3, 3) if 35*mesh//100 <= i <= mesh-3*cut else 0 for i in range(mesh+1)]
    coefficient = mesh * (mass_scale//GAIN_SCALE)
    amounts = [0, 0, 0]
    positive = both = 0
    for i in range(cut, mesh//4):
        for j in range(i+1, (mesh-i)//3):
            pair_ij = pair[i+j]
            for k in range(j+1, (mesh-i-j-4)//2+1):
                last = mesh-i-j-k
                compound = max(pair_ij, pair[i+k], pair[j+k])
                simple = large[last]
                best = max(compound, simple)
                if not best:
                    continue
                den = (i+1)*(j+1)*(k+1)*last
                amounts[0] += coefficient*best//den
                amounts[1] += coefficient*compound//den
                amounts[2] += coefficient*simple//den
                positive += 1
                both += bool(compound and simple)
    return tuple(F(s, mass_scale) for s in amounts), positive, both


def c2_lower(limit=10**6):
    # Round down every finite factor. The remaining product over primes is
    # at least the product of 1-1/n² over all n>=limit, namely (limit-1)/limit.
    primes = bytearray([1])*(limit+1)
    for p in range(2, isqrt(limit)+1):
        if primes[p]:
            primes[p*p::p] = bytes((limit-p*p)//p+1)
    scale = 10**15
    product = scale
    for p in range(3, limit+1, 2):
        if primes[p]:
            square = (p-1)**2
            product = product*(square-1)//square
    return F(product*(limit-1), scale*limit)


def verify_gates(name, baseline, gain, k_gamma, log_lo, gates, residual):
    # All comparisons, including positivity of the margin, are rational.
    for threshold, denominator in gates:
        ratio = F(".66016") * (F(threshold) + baseline + gain - k_gamma) / 2
        assert ratio > F(1, denominator)
        print(f"{name}, d+q >= {threshold}: R/(SG) leading lower bound >",
              f"{int(ratio*10**12)}/10^12 > 1/{denominator}")
    assert 4 * log_lo - F(gates[0][0]) > F(residual)
    print(f"{name}, failed first gate: s_A - q > {residual} eventually")


def main():
    c_gain, cells, both = integrate(10000, F(".600"))
    assert (cells, both) == (451934, 88754)
    assert c_gain == F(5753605758797039, 10**18)
    print("C marked triple cells, two eligible axes, lower sum:", cells, both, c_gain)

    # For both E triple domains (.410,.418) and (.410,.440), the small
    # individual exponents are <=.235 and the last >=.560 in the limiting
    # simplex. Allow for the full C cell widths 2/10000 on either side.
    assert (32+34*(F(".235")+F(2, 10000)))/73 < F(".56")
    assert 1-(F(".560")-F(2, 10000)) < F(".56")

    pair_three, pair_four = product_axis_gain()
    early_extra = pair_three + pair_four
    assert early_extra > F(".00001484666")
    print("E fixed .198 cutoff, triple, four and combined:", pair_three, pair_four, early_extra)
    triple, triple_cells = triple_pair_gain()
    (quad, compound, single), quad_cells, overlapping = four_factor_gain()
    extra = triple + quad
    assert (triple_cells, quad_cells, overlapping) == (1328, 197700, 8162)
    assert quad == compound and quad >= single
    assert extra == F(845062259229203, 20000000000000000000)
    print("E marked triple, four, combined:", triple, quad, extra)
    print("E marked triple and four positive cells, four with both choices:",
          triple_cells, quad_cells, overlapping)
    baseline = F("2.08489491") - OLD*F(".38347673")
    log_lo, log_hi = log_bounds(F(159, 41), 40)
    k_gamma = 4 * log_hi / (1-F(1, 10**6))**2
    assert baseline > F(".76708973606") and k_gamma < F("5.42133938474")
    c2 = c2_lower()
    assert c2 > F(".66016")
    print("C2 computed lower bound:", c2)
    verify_gates("C + E fixed", baseline, c_gain + early_extra, k_gamma, log_lo,
                 [("4.648515", 90000), ("4.648757", 11000), ("4.65", 2000)], ".77281")
    verify_gates("C + E marked", baseline, c_gain + extra, k_gamma, log_lo,
                 [("4.648488", 90000), ("4.648730", 11000), ("4.65", 1960)], ".77284")


if __name__ == "__main__":
    main()
