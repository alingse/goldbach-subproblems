"""Verify the paired central-matrix savings using rational arithmetic."""

from fractions import Fraction
from itertools import accumulate, combinations, product
from math import floor, prod

from check_common_half_shift import primes_through


def pair_variance(values):
    return sum((right - left) ** 2 for left, right in combinations(values, 2))


def check_extrema():
    examples = sharp = 0
    for length in range(2, 9):
        for numerators in product(range(3), repeat=length - 1):
            weights = [Fraction(n, 2) for n in numerators]
            cumulative = list(accumulate(weights, initial=0))
            total = cumulative[-1]
            h = (length - 1 - total) / 2
            deviations = [mass - i for i, mass in enumerate(cumulative)]
            observed = pair_variance(deviations)
            assert observed == length * sum(d * d for d in deviations) - sum(deviations) ** 2
            minimum = 2 * length * sum((h - i) ** 2 for i in range(floor(h) + 1))
            assert observed >= minimum >= Fraction(length, 12) * (length - 1 - total) ** 3
            parabolic = sum(k * (length - k) * v for k, v in enumerate(weights, 1))
            empty = Fraction(length ** 2 * (length ** 2 - 1), 12)
            assert empty - observed == length * parabolic - pair_variance(cumulative)
            assert pair_variance(cumulative) <= total * parabolic
            examples += 1
        for numerator in range(4 * (length - 1) + 1):
            total = Fraction(numerator, 4)
            h = (length - 1 - total) / 2
            clipped = [min(total, max(0, i - h)) for i in range(length)]
            assert clipped[0] == 0 and clipped[-1] == total
            variance = pair_variance([v - i for i, v in enumerate(clipped)])
            assert variance == 2 * length * sum((h - i) ** 2 for i in range(floor(h) + 1))
            sharp += 1
    print(f"Exact variance and savings identities: {examples}; attained minima: {sharp}")


def check_savings():
    cutoff = 5001
    factors = (1 - Fraction(1, (p - 1) ** 2) for p in primes_through(cutoff) if p > 2)
    lower = prod(factors) * Fraction(cutoff - 1, cutoff)
    assert lower > Fraction(33, 50)
    for ratio, saving in [(Fraction(33, 25), Fraction(1695, 100000)),
                          (Fraction(44, 25), Fraction(1273, 100000)),
                          (Fraction(99, 50), Fraction(1133, 100000)),
                          (Fraction(9, 8), Fraction(2, 100))]:
        assert 1 - saving < (1 - Fraction(3, 400) / ratio) ** 3
    assert 1 - Fraction(3, 400) / Fraction(33, 25) == Fraction(175, 176)
    print("C2 > 33/50 and four strict savings thresholds verified")


if __name__ == "__main__":
    check_extrema()
    check_savings()
