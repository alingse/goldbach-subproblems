"""Check independent occupied-bin scores and crossed quartets on whole progressions."""

from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, prod

from check_common_half_shift import primes_through
from check_opposite_divisor_witnesses import distinct_factors, prime_segment
from check_rough_selected_starts import band


CASES = ((30 * 2**27 + 2, 30, 24),
         (30 * 77 * 2**21 + 1232, 30 * 77, 24),
         (30 * 2**27 + 2, 30 * 2**9, 16))


def axis_table(start, stop, residues, cell_size, trial_primes, primes):
    width = 30 * cell_size
    left = start // width * width
    right = ((stop + width - 1) // width) * width
    truth = prime_segment(left, right-1, primes)
    assert left > trial_primes[-1]
    rough = prime_segment(left, right-1, trial_primes)
    admitted = bytearray(right-left)
    for block in range(0, right-left, width):
        for residue in residues:
            positions = range(block+residue, block+width, 30)
            if any(truth[i] for i in positions):
                for i in positions:
                    admitted[i] = rough[i]
    return left, truth, rough, admitted


def native_positions(origin, low_axis, high_axis):
    low_start, _, low_rough, low_admitted = low_axis
    high_start, _, _, high_admitted = high_axis
    start, stop = band(origin)
    triples = [x for x in range(start+(13-start) % 30, stop, 30)
               if low_admitted[x-low_start] and high_admitted[origin-x-high_start]]
    references = [x for x in range(start+(7-start) % 30, stop, 30)
                  if low_rough[x-low_start] and high_admitted[origin+6-x-high_start]]
    return triples, references


def verified_groups(origin, triples, references, low_axis, high_axis):
    low_start, low_prime, _, _ = low_axis
    high_start, high_prime, _, _ = high_axis
    total = min(len(triples)//3, len(references))
    bad_triples = sum(not (low_prime[x-low_start] and high_prime[origin-x-high_start])
                      for x in triples)
    bad_references = sum(not high_prime[origin+6-x-high_start] for x in references)
    passed = 0
    for j in range(total):
        indices = triples[3*j:3*j+3]
        ref = references[j]
        lows = sum(low_prime[x-low_start] for x in (*indices, ref))
        lower_high = any(high_prime[origin-x-high_start] for x in indices)
        upper_high = high_prime[origin+6-ref-high_start]
        passed += lows >= 3 and lower_high and upper_high
    assert passed >= total - bad_triples - bad_references
    start, stop = band(origin)
    # Each passing group supplies two orders; log(2) > 2/3.
    certificate = Fraction(8 * (start.bit_length()-1)*((origin-stop+1).bit_length()-1)*passed, 9)
    return passed, total, bad_triples, bad_references, certificate * 400000 / (2*origin)


def local_factor(origin, modulus):
    phi = sum(gcd(x, modulus) == 1 for x in range(modulus))
    compatible = sum(gcd(x*(origin-x), modulus) == 1 for x in range(13, modulus, 30))
    answer = Fraction(modulus*compatible, phi**2)
    product = Fraction(30, 64)
    for p in primes_through(modulus):
        if p > 5 and modulus % p == 0:
            roots = 1 if origin % p == 0 else 2
            product *= Fraction(p*(p-roots), (p-1)**2)
    assert answer == product
    return answer


def sliding_identity():
    # Enumerate two independent windows and, separately, the matching pairs.
    tested = 0
    for modulus in (30, 60, 90, 150):
        for d in range(1, 5):
            h = modulus*d
            origin = 6002
            starts = range(410, 443)
            left = [x for x in range(starts.start+1, starts.stop+h)
                    if x % 30 == 13 and x % 7 != 0]
            right = [y for y in range(origin-starts.stop+2, origin-starts.start+h+1)
                     if y % 30 == 19 and y % 11 != 0]
            rect = 0
            pair_count = 0
            for v in starts:
                lows = Counter(x % modulus for x in left if v < x <= v+h and gcd(x, modulus) == 1)
                highs = Counter(y % modulus for y in right
                                if origin-v < y <= origin-v+h and gcd(y, modulus) == 1)
                rect += sum(value*highs[(origin-r) % modulus] for r, value in lows.items())
            exact = 0
            for x in left:
                for y in right:
                    if gcd(x*y, modulus) != 1 or (x+y-origin) % modulus != 0:
                        continue
                    if not origin < x+y <= origin+2*h:
                        continue
                    low = max(starts.start, x-h, origin-y+1)
                    high = min(starts.stop-1, x-1, origin+h-y)
                    exact += max(0, high-low+1)
                    pair_count += 1
            assert rect == exact <= h*pair_count
            tested += 1
    print("two marginal histograms versus exact pair multiplicities", tested)


def audit(origin, modulus, d, show_all):
    origins = [origin+modulus*j for j in range(1, 2*d+1)]
    lo, _ = band(origins[0])
    _, hi = band(origins[-1])
    high_lo = origins[0]-hi+1
    high_hi = origins[-1]+6-lo+1
    cell_size = isqrt(origin.bit_length())
    primes = primes_through(isqrt(high_hi+30*cell_size))
    target_power = (origins[-1] + 6)**19
    trial_primes = [p for p in primes if p**80 < target_power]
    low = axis_table(lo, hi, (7, 13), cell_size, trial_primes, primes)
    high = axis_table(high_lo, high_hi, (1, 19), cell_size, trial_primes, primes)
    # All scores and the selected index are fixed before using pointwise truth.
    tables = [native_positions(n, low, high) for n in origins]
    winner = max(range(len(origins)), key=lambda i: len(tables[i][0]))
    # S(N)/(2*C2) is rational. The common denominator 2*C2 cancels on ranking.
    singular_ratio = []
    for n in origins:
        factors = distinct_factors(n)
        correction = prod(Fraction(p - 1, p - 2) for p in factors if p > 2)
        singular_ratio.append(correction)
    winner_by_ratio = max(range(len(origins)), key=lambda i: len(tables[i][0])/singular_ratio[i])
    ratio = []
    for n, (triples, references) in zip(origins, tables):
        groups, total, bad_low, bad_ref, multiple = verified_groups(n, triples, references, low, high)
        ratio.append(multiple)
        assert multiple > 1
        if show_all or n in (origins[winner], origins[winner_by_ratio]):
            print("N", n, "lower pool", len(triples), "other references", len(references),
                  "passed / groups", groups, total, "false rows", bad_low, bad_ref,
                  "integer weight/floor >", int(multiple))
    print("first maximum of C_j/S(N_j)", winner_by_ratio + 1, origins[winner_by_ratio])
    print("M q D", origin, modulus, d, "Xi", local_factor(origin, modulus), "winner j", winner+1,
          "number over floor", len(ratio), "weakest multiple >", int(min(ratio)))


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--all", action="store_true", help="print every certified original point")
    args = parser.parse_args()
    sliding_identity()
    for params in CASES:
        audit(*params, args.all)
