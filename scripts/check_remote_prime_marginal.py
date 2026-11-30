"""Check the two-prime product collision score using integer arithmetic.

Run python3 -B scripts/check_remote_prime_marginal.py from the repository root.
The X=206 run constructs every histogram in two independent ways. At X=4204
only the coordinates of the two specified 64-row tables are needed.
"""

from collections import Counter
from itertools import product
from math import isqrt

from check_common_half_shift import primes_through


def collision_excess(n, primes, direct):
    # Each remote prime exceeds n. Equal residues may be collected before
    # multiplying; the multiplicities retain every ordered pair, including ties.
    residue_counts = Counter(p % n for p in primes)
    histogram = [0] * n
    for r, copies_r in residue_counts.items():
        for s, copies_s in residue_counts.items():
            histogram[r * s % n] += copies_r * copies_s
    m = len(primes)
    assert sum(histogram) == m * m and histogram[0] == 0
    if direct:
        brute = Counter(p * q % n for p, q in product(primes, repeat=2))
        assert all(histogram[r] == brute[r] for r in range(n))
    collisions = sum(count * count for count in histogram)
    excess = (n - 1) * collisions - m**4
    assert excess >= 0
    return excess


def score_floor(x_limit, denominator, excess_x, excess_y=0, places=10):
    # f(x)=max(0,1-sqrt(X)*excess_x/D), where D=m^4.
    # Return exactly floor(10^places * f(x)*f(y)). For f(x) alone use excess_y=0.
    if x_limit * max(excess_x, excess_y)**2 >= denominator**2:
        return 0
    scale = 10**places
    rational_part = scale * (denominator**2 + x_limit * excess_x * excess_y)
    radical_squared = x_limit * (scale * denominator * (excess_x + excess_y))**2
    radical_ceil = isqrt(radical_squared)
    if radical_ceil**2 < radical_squared:
        radical_ceil += 1
    return (rational_part - radical_ceil) // denominator**2


def decimal_text(scaled, places=10):
    return f"{scaled // 10**places}.{scaled % 10**places:0{places}d}"


def check(x_limit, tables, all_moduli=False):
    prime_list = primes_through(4 * x_limit - 1)
    true_primes = set(prime_list)
    remote = [p for p in prime_list if p >= 2 * x_limit]
    denominator = len(remote)**4
    moduli = (set(range(2, x_limit + 1)) if all_moduli else
              {n for t, heads in tables for x in heads for n in (x, t - x)})
    excess = {n: collision_excess(n, remote, direct=all_moduli) for n in moduli}
    # Compare the unsquared nonnegative score against zero before decimal reporting.
    positive = {n for n, value in excess.items() if x_limit * value**2 < denominator**2}
    prime_moduli = moduli & true_primes
    false_positives = sorted(positive - prime_moduli)
    missed_primes = sorted(prime_moduli - positive)
    worst_single = min(score_floor(x_limit, denominator, excess[n]) for n in prime_moduli)
    print(f"X={x_limit} remote={len(remote)} tested_moduli={len(moduli)} "
          f"prime_moduli={len(prime_moduli)} false_positives={false_positives} "
          f"missed_primes={missed_primes} min_prime_score>={decimal_text(worst_single)}")
    assert not false_positives
    for target, heads in tables:
        real = [x for x in heads if x in true_primes and target - x in true_primes]
        detected = [x for x in heads if x in positive and target - x in positive]
        assert set(detected) <= set(real)
        row_scores = {x: score_floor(x_limit, denominator, excess[x], excess[target - x])
                      for x in real}
        minimum = min(row_scores.values())
        worst = [x for x in real if row_scores[x] == minimum]
        print(f"T={target} rows={len(heads)} true={len(real)} hit={len(detected)} "
              f"min_true_score>={decimal_text(minimum)} weakest_heads={worst}")
        if target == 206:
            assert 103 in detected
            collision_count = (excess[103] + denominator) // 102
            print(f"103+103 collision_probability={collision_count}/{denominator} "
                  f"f(103)>={decimal_text(score_floor(x_limit, denominator, excess[103]))} "
                  f"f(103)^2>={decimal_text(row_scores[103])}")


if __name__ == "__main__":
    check(206, [(200, range(2, 199)), (206, range(2, 205))], all_moduli=True)
    check(4204, [(4202, range(2038, 2102)), (4204, range(2038, 2102))])
