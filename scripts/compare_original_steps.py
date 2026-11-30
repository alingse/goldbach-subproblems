"""Count narrow-band prime pairs at the same starts for both legal steps.

W=3 provides a separate odd-target control. For even targets the output
also certifies the earlier trial-count ratio by exact rational inequalities.
"""

from fractions import Fraction
from math import gcd, isqrt

from check_common_half_shift import primes_through
from check_opposite_divisor_witnesses import prime_segment
from check_rough_selected_starts import band, score


def ratio_certificate(target, prime_pairs):
    # Each true pair survives trial division. Every neighbor that survives
    # must avoid 2,3,5,7 in both coordinates in this range.
    k = target.bit_length()**4
    last = target + 210*k
    allowed = sum(gcd(x*(target-x), 210) == 1 for x in range(210))
    row_limit = (7*last + 25599)//25600
    count_limit = k * allowed * ((row_limit + 209)//210)
    target_sum = k*target + 105*k*(k+1)
    return score(target, prime_pairs) * Fraction(target_sum, count_limit)


def margin_rows(n, target, candidates, high_rough, high_prime, ymin):
    left, stop = band(n)
    width = stop-left
    margins = [0]*20
    direct = [0]*20
    for x, x_prime in candidates:
        i = target-x-ymin
        if not (left <= x < stop and high_rough[i]):
            continue
        group = 5*((x-left)*4//width) + x % 5
        right_prime = high_prime[i]
        margins[group] += x_prime - (1-right_prime)
        direct[group] += x_prime*right_prime - (1-x_prime)*(1-right_prime)
    assert margins == direct
    return sum(max(0, value) for value in margins)


def main():
    starts = range(6**12, 6**12+48, 2)
    tested = {n+w for n in starts for w in (0, 2, 3, 6)}
    neighbors = {t+210 for t in tested if t % 2 == 0}
    targets = sorted(tested | neighbors)
    base = primes_through(isqrt(targets[-1]))
    xmin = min(band(t)[0] for t in targets)
    xmax = max(band(t)[1]-1 for t in targets)
    ymin = min(t-band(t)[1]+1 for t in targets)
    ymax = max(t-band(t)[0] for t in targets)
    low = prime_segment(xmin, xmax, base)
    high = prime_segment(ymin, ymax, base)
    assert xmin >= 2**21 and ymin >= 2**31
    prime_positions = [x for x in range(xmin, xmax+1) if low[x-xmin]]
    counts = {}
    for t in targets:
        left, stop = band(t)
        counts[t] = sum(high[t-x-ymin] for x in prime_positions if left <= x < stop)
    assert all(counts[t] > 0 for t in neighbors)
    # The common threshold z=(N+W)^(19/80) lies between 163 and 167
    # throughout. The extra x^.33 cutoff is smaller even at the largest x.
    assert 163**80 < (starts[0]+2)**19 and (starts[-1]+6)**19 < 167**80
    assert xmax**33 < 163**100
    small = primes_through(163)
    low_rough = prime_segment(xmin, xmax, small)
    high_rough = prime_segment(ymin, ymax, small)
    candidates = [(x, low[x-xmin]) for x in range(xmin, xmax+1) if low_rough[x-xmin]]
    guaranteed = {(n, t): margin_rows(n, t, candidates, high_rough, high, ymin)
                  for n in starts for t in (n, n+2, n+6)}
    for residue in (0, 2, 4):
        subset = [n for n in starts if n % 6 == residue]
        for w in (2, 6):
            totals = [counts[n]+counts[n+w] for n in subset]
            floors = [guaranteed[n, n]+guaranteed[n, n+w] for n in subset]
            print(f'N mod 6={residue}, W={w}, starts={len(subset)}, '
                  f'prime-pair sums={min(totals)}..{max(totals)}, '
                  f'margin floors={min(floors)}..{max(floors)}')
    assert all(counts[n+3] == 0 for n in starts)
    assert all(560*counts[n]*5000 >= n*(3 if n % 3 == 0 else 2) for n in starts)
    for w in (0, 2, 6):
        smallest = min((ratio_certificate(n+w, counts[n+w]), n+w) for n in starts)
        print(f'offset={w}, first rows={counts[starts[0]+w]}, '
              f'minimum rows={min(counts[n+w] for n in starts)}, '
              f'trial-ratio lower bound={smallest[0]} at T={smallest[1]}')
        assert smallest[0] >= Fraction(1, 128)


if __name__ == '__main__':
    main()
