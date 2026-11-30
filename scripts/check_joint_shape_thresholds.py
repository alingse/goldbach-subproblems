"""C's joint three/four-prime lower sums. Use --full to reintegrate all cells."""

import argparse
from fractions import Fraction as F
from functools import lru_cache

from check_high_d_conversion import log_bounds
from check_marked_shape_gains import (
    GAIN_SCALE, MASS_SCALE, OLD, c2_lower, credit_tails, lower_level,
)

# Exactly rounded lower sums and counts of positive cells, checked by --full.
RECORDED = ((6691508080028026, 1431428), (31807990806670, 832088))


def ceiling(value):
    return -(-value.numerator // value.denominator)


@lru_cache(maxsize=1)
def sieve_integrals():
    """Upper sums for the nonlinear part of the sieve function, scaled to integers."""
    values = [0]
    for j in range(1, 7501):
        a, b = F(j-1, 10000), F(j, 10000)
        t = b / (2+b)
        log_upper = 2*(t + t**3/3 + t**5/5 + t**7/(7*(1-t*t)))
        values.append(values[-1] + ceiling(MASS_SCALE*2*log_upper/(10000*(2+a))))
    return values


@lru_cache(maxsize=None)
def unit_gain(index):
    if index < 5600:
        return 0
    v = F(index, 10000)
    best = F(0)
    for beta, credit in credit_tails(25).items():
        w = max(F(0), v/beta - 3)
        area = F(sieve_integrals()[ceiling(10000*w)], MASS_SCALE)
        best = max(best, OLD - (2+area)/v + credit)
    return best.numerator * GAIN_SCALE // best.denominator


def integrate(factors, mesh):
    def axis(i, width):
        v = lower_level(F(i, mesh), F(i+width, mesh), F(3, 5))
        return unit_gain(v.numerator*10000//v.denominator)

    def complementary(i, width):
        return max(axis(i, width), axis(mesh-i-width, width))

    assert factors in (3, 4) and mesh % 1000 == 0
    cut = 205*mesh//1000
    # For triples, each pair is the complement of one axis. For quadruples
    # we keep the three pairs among the first three axes and their complements.
    evaluate = complementary if factors == 3 else axis
    singles = [evaluate(i, 1) for i in range(mesh)]
    last_width = factors-1
    last_axis = [evaluate(i-last_width, last_width) for i in range(mesh)]
    coefficient = mesh*(MASS_SCALE//GAIN_SCALE)
    total = positive = 0
    if factors == 3:
        for i in range(cut, mesh//3+1):
            for j in range(i+1, (mesh-i-3)//2+1):
                last = mesh-i-j
                best = max(singles[i], singles[j], last_axis[last])
                if best:
                    total += best*coefficient//((i+1)*(j+1)*last)
                    positive += 1
    else:
        pairs = [complementary(i, 2) for i in range(mesh)]
        for i in range(cut, mesh//4+1):
            for j in range(i+1, (mesh-i)//3+1):
                fixed = max(singles[i], singles[j], pairs[i+j])
                for k in range(j+1, (mesh-i-j-4)//2+1):
                    last = mesh-i-j-k
                    best = max(fixed, singles[k], last_axis[last], pairs[i+k], pairs[j+k])
                    if best:
                        total += best*coefficient//((i+1)*(j+1)*(k+1)*last)
                        positive += 1
    return total, positive


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full', action='store_true', help='recompute the two rational lower sums')
    args = parser.parse_args()
    if args.full:
        results = (integrate(3, 16000), integrate(4, 5000))
        assert results == RECORDED
    else:
        results = RECORDED
    print('Reintegrated' if args.full else 'Recorded', 'scaled lower sums and cell counts:', results)
    delta = F(sum(total for total, _ in results), MASS_SCALE)
    assert delta == F(840414508854337, 125000000000000000)
    baseline = F('2.08489491') - OLD * F('.38347673')
    _, log_hi = log_bounds(F(159, 41), 40)
    kg = 4 * log_hi / (1 - F(1, 10**6))**2
    assert c2_lower() > F('.66016')
    assert baseline > F('.76708973606') and kg < F('5.42133938474')
    b = F('4.64752633261')
    assert F('5.42133938474') - F('.76708973606') - delta < b
    pair_threshold = F('9.295087')
    pair_margin = F('.33008') * (pair_threshold - 2*b) - F(1, 90000)
    assert pair_margin > F('0.000000222') and 2*F('4.647544') >= pair_threshold
    print(f'two-end sum >= {pair_threshold}: leading margin above 1/90000 is {pair_margin}')
    for gate, denominator in [('4.647561', 90000), ('4.647803', 11000), ('4.65', 1230)]:
        ratio = (F(gate) + F('.76708973606') + delta - F('5.42133938474')) * F('.66016')/2
        margin = ratio - F(1, denominator)
        assert margin > 0
        print(f'd+q >= {gate}: leading lower bound {ratio} exceeds 1/{denominator} by {margin}')


if __name__ == '__main__':
    main()
