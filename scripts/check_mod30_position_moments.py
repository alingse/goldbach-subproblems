"""Recover 0/1 position labels from their count, sum and sum of squares.

The support consists of the x for which x and T-x are units modulo 30.
Width counts consecutive integers, including both ends. Shifting an interval
by 30 preserves its support pattern. Shifting both subsets by the same h
sends (k, s, q) to (k, s+h*k, q+2*h*s+h*h*k), preserving moment collisions.
"""

from itertools import combinations
from math import gcd


def check_interval(target, start, width):
    positions = [x for x in range(start, start + width)
                 if gcd(x, 30) == gcd(target - x, 30) == 1]
    seen = {}
    witness = None
    for size in range(len(positions) + 1):
        for subset in combinations(positions, size):
            key = (size, sum(subset), sum(x*x for x in subset))
            if key in seen:
                if witness is None:
                    witness = (start, seen[key], subset, key)
            else:
                seen[key] = subset
    return witness


def main():
    for target, expected in ((8, 61), (10, 37)):
        for width in range(1, expected + 1):
            witnesses = []
            for start in range(30):
                witness = check_interval(target, start, width)
                if witness is not None:
                    witnesses.append(witness)
            if witnesses:
                break
        if width != expected or not witnesses:
            raise AssertionError(f"unexpected first collision for T = {target} mod 30")
        start, first, second, moments = witnesses[0]
        print(f"T = {target} mod 30: unique through width {width-1}; "
              f"first collision at width {width}")
        print(f"  start residues with a collision: {[w[0] for w in witnesses]}")
        print(f"  [{start}, {start+width-1}]: {first} and {second}, "
              f"both with moments {moments}")


if __name__ == "__main__":
    main()
