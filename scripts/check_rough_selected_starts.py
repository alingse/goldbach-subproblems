"""Select a nearby Goldbach target using only trial division and integer scores.

For M = 8 mod 210, scan T = M + 210*j in increasing j. Count first
coordinates x in [T/1024, T/800) for which both x and T-x are at least
two and have no prime divisor l satisfying 4*l*l <= the coordinate.
The score is this one-order row count divided by
T * product((p-1)/(p-2) for distinct odd p dividing T).
Keep the first maximum. The full window has bit_length(M)**4 members.

After selection, count actual prime pairs in the same physical band.
Run this finite audit with python3 -B scripts/check_rough_selected_starts.py.
"""

from argparse import ArgumentParser
from bisect import bisect_left
from fractions import Fraction
from math import isqrt

from check_common_half_shift import primes_through
from check_opposite_divisor_witnesses import distinct_factors


def rough_flags(limit):
    flags = bytearray([1]) * (limit + 1)
    flags[:2] = bytes(2)
    for prime in primes_through(isqrt(limit) // 2):
        first = 4 * prime**2
        flags[first::prime] = bytes(1 + (limit - first) // prime)
    return flags


def band(target):
    return (target + 1023) // 1024, (target + 799) // 800


def score(target, count):
    numerator, denominator = count, target
    for prime in distinct_factors(target):
        if prime > 2:
            numerator *= prime - 2
            denominator *= prime - 1
    return Fraction(numerator, denominator)


def select(anchor, count):
    largest = anchor + 210 * count
    flags = rough_flags(largest)
    _, stop = band(largest)
    candidates = [x for x in range(2, stop) if flags[x]]
    best_score = Fraction(-1)
    for j in range(1, count + 1):
        target = anchor + 210 * j
        start, stop = band(target)
        left, right = bisect_left(candidates, start), bisect_left(candidates, stop)
        survivors = sum(flags[target - x] for x in candidates[left:right])
        current = score(target, survivors)
        if current > best_score:
            best_score, best_index, best_count = current, j, survivors
    return best_score, best_index, best_count


def check_small_cases():
    # Scanning every integer divisor also catches prime divisors at equality.
    def survives(v):
        return v >= 2 and all(v % d for d in range(2, isqrt(v) // 2 + 1))

    assert list(rough_flags(4100)) == [survives(v) for v in range(4101)]
    for anchor, count in ((8, 2), (12608, 23), (32768, 21)):
        scores = []
        for j in range(1, count + 1):
            target = anchor + 210 * j
            rows = sum(survives(x) and survives(target - x)
                       for x in range(target // 1024, target // 800 + 1)
                       if 1024*x >= target and 800*x < target)
            # Independent normalization from the entire prime list for T.
            correction = Fraction(1)
            for prime in primes_through(target):
                if prime > 2 and target % prime == 0:
                    correction *= Fraction(prime-1, prime-2)
            scores.append((rows / (target * correction), j, rows))
        expected = max(scores, key=lambda item: item[0])
        assert select(anchor, count) == expected


def exact_prime_count(target):
    primes = set(primes_through(target))
    start, stop = band(target)
    return sum(x in primes and target-x in primes for x in range(start, stop))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--anchor", type=int, default=65528)
    parser.add_argument("--count", type=int, help="check only the first COUNT candidates")
    args = parser.parse_args()
    if args.anchor < 8 or args.anchor % 210 != 8:
        parser.error("anchor must be a positive integer congruent to 8 modulo 210")
    full_count = args.anchor.bit_length()**4
    count = full_count if args.count is None else args.count
    if not 1 <= count <= full_count:
        parser.error("count must be between 1 and bit_length(anchor)**4")

    check_small_cases()
    best_score, j, coarse = select(args.anchor, count)
    target = args.anchor + 210*j
    prime_rows = exact_prime_count(target)
    assert prime_rows <= coarse
    print(f"M={args.anchor}, checked={count}/{full_count}, j={j}, T={target}")
    print(f"score={best_score}, rough rows={coarse}, true prime-pair rows={prime_rows}")


if __name__ == "__main__":
    main()
