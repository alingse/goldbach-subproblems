"""Check ordered prime-pair transfer and the two cross-endpoint coincidences."""

from functools import cache
from itertools import product
from math import isqrt


SHIFTS = (0, -2, 2, -6, 6, -10, 10, -12, 12)


@cache
def is_prime(value):
    return value >= 2 and all(value % divisor for divisor in range(2, isqrt(value) + 1))


@cache
def ordered_pairs(target):
    return frozenset(
        (first, target - first)
        for first in range(2, target - 1)
        if is_prime(first) and is_prime(target - first)
    )


def check_transfers(endpoint_wheels):
    total = coincident = within_wheel_range = 0
    for n, wheel in endpoint_wheels:
        for shift, i, j in product(SHIFTS, (0, 1), (0, 1)):
            source = n + i * wheel + shift
            destination = n + j * wheel
            delta = source - destination
            pulled_back = {
                (first - delta, partner)
                for first, partner in ordered_pairs(source)
                if is_prime(first - delta)
            }
            three_prime_rows = {
                (first, partner)
                for first, partner in ordered_pairs(destination)
                if is_prime(first + delta)
            }
            assert pulled_back == three_prime_rows, (n, wheel, shift, i, j)
            same_target = (
                (i == j and shift == 0)
                or (i == 0 and j == 1 and shift == wheel)
                or (i == 1 and j == 0 and shift == -wheel)
            )
            assert (delta == 0) == same_target
            if same_target:
                assert pulled_back == ordered_pairs(destination)
                coincident += 1
            total += 1
            within_wheel_range += wheel**12 <= n
    return total, coincident, within_wheel_range


if __name__ == "__main__":
    original = check_transfers(product(range(100, 241, 2), (2, 6, 10)))
    in_range = check_transfers(product((4096, 4098, 4100), (2,)))
    assert original == (7668, 852, 0)
    assert in_range == (108, 12, 108)
    for name, (total, coincident, within) in (("original", original), ("in_range", in_range)):
        print(f"{name}: checked={total}, coincident={coincident}, W^12<=N={within}")
