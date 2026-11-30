"""Check the original N and N+2 in the registered 4,993-start sample.

For each endpoint T, compare a(T)=A(T)/(T s(T)) with the full window
average m(T)=sum_j A(T_j)/sum_j T_j s(T_j), T_j=T+210j. Since s>=1,
a(T)*sum_j T_j/sum_j A(T_j) is an exact lower bound for a(T)/m(T).
A zero count at T and a positive window total certify an exact failure.
The script stops if these two certificates leave an endpoint undecided.
"""

from fractions import Fraction
from itertools import accumulate

from check_opposite_divisor_witnesses import prime_flags
from check_rough_selected_starts import band, check_small_cases, rough_flags, score


def pair_count(target, flags):
    left, stop = band(target)
    # Aligned bytes store 0 or 1. Their bitwise AND counts the two-coordinate rows.
    first = int.from_bytes(flags[left:stop], 'little')
    second = int.from_bytes(flags[target-left:target-stop:-1], 'little')
    return (first & second).to_bytes(stop-left, 'little').count(1)


def check_endpoints(targets, rough, primes):
    last = targets[-1] + 210 * targets[-1].bit_length()**4
    totals = list(accumulate(
        (pair_count(t, rough) for t in range(targets[0], last+1, 210)),
        initial=0,
    ))
    ratios = []
    true_counts = []
    for i, target in enumerate(targets):
        count = totals[i+1] - totals[i]
        k = target.bit_length()**4
        neighbors = totals[i+k+1] - totals[i+1]
        assert neighbors > 0
        target_sum = k*target + 105*k*(k+1)
        bound = score(target, count) * Fraction(target_sum, neighbors)
        if count and bound < Fraction(1, 128):
            raise ValueError(f'One-sided bound leaves T={target} undecided')
        ratios.append(bound)
        true_count = pair_count(target, primes)
        assert true_count <= count
        true_counts.append(true_count)
    return ratios, true_counts


def main():
    check_small_cases()
    lower, upper = 2**20, 2**21
    starts = range(lower + (8-lower) % 210, upper+1, 210)
    assert len(starts) == 4993
    upper_targets = range(starts[0]+2, starts[-1]+3, 210)
    last = upper_targets[-1]
    rough = rough_flags(last + 210*last.bit_length()**4)
    primes = prime_flags(last)
    results = []
    for targets in (starts, upper_targets):
        bounds, true_counts = check_endpoints(targets, rough, primes)
        failures = [t for t, r in zip(targets, bounds) if r == 0]
        no_prime_rows = [t for t, c in zip(targets, true_counts) if c == 0]
        smallest = min((r, t) for t, r in zip(targets, bounds) if r)
        print(f'endpoint residue={targets[0]%210}, certified={len(bounds)-len(failures)}, '
              f'failures={len(failures)}, zero-rough targets={failures}')
        print(f'least positive lower certificate={smallest[0]} at T={smallest[1]}, '
              f'zero-prime-row endpoints={no_prime_rows}')
        results.append((bounds, true_counts))
    (left, left_true), (right, right_true) = results
    both_fail = [n for n, a, b in zip(starts, left, right) if not a and not b]
    both_zero_true = [n for n, a, b in zip(starts, left_true, right_true) if not a and not b]
    weakest = min((max(a, b), n) for n, a, b in zip(starts, left, right))
    print(f'original pairs with both endpoints failing={both_fail}')
    print(f'least two-endpoint lower certificate={weakest[0]} at N={weakest[1]}')
    print(f'original pairs with zero prime rows in both bands={both_zero_true}')
    for n, lower_count, ratio, upper_count in zip(starts, left_true, right, right_true):
        if upper_count == 0:
            print(f'empty upper prime band T={n+2}, trial-ratio lower bound={float(ratio):.6f}, '
                  f'prime rows at original N={lower_count}')


if __name__ == '__main__':
    main()
