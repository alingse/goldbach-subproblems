"""Finite, same-member comparison of two upper-endpoint sieve criteria."""
from bisect import bisect_left, bisect_right
from dataclasses import dataclass
from decimal import Context, Decimal, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction
from math import isqrt, prod

from check_common_half_shift import primes_through
from check_residue_phase_budget import root_floor
from check_square_residue_certificates import factors, smallest_factors


BASES = (2**13, 2**15, 2**17)
MEMBERS = 100
DOWN = Context(prec=36, rounding=ROUND_FLOOR)
UP = Context(prec=36, rounding=ROUND_CEILING)


def twin_constant_bounds(limit=100_000):
    """Bound prod_{p>2}(1-1/(p-1)^2) using the full integer tail."""
    lo = hi = Decimal(1)
    for p in primes_through(limit)[1:]:
        square = Decimal((p-1)**2)
        lo = DOWN.multiply(lo, DOWN.subtract(1, UP.divide(1, square)))
        hi = UP.multiply(hi, UP.subtract(1, DOWN.divide(1, square)))
    # sum_{j>=limit} 1/j^2 <= 1/(limit-1).
    return Fraction(lo)*(1-Fraction(1, limit-1)), Fraction(hi)


def ceil_root(n, degree):
    floor = root_floor(n, degree)
    return floor + (floor**degree != n)


def units(n, t, table, twin):
    divisors = set(factors(t, table))
    g = prod(Fraction(p, p-1) for p in divisors)
    local = 2 * prod(Fraction(p-1, p-2) for p in divisors if p > 2)
    scale = Fraction(n, 4) * local
    # Decimal.ln is correctly rounded, so the adjacent values enclose log(t).
    nearest = DOWN.ln(Decimal(t))
    log_lo, log_hi = Fraction(DOWN.next_minus(nearest)), Fraction(DOWN.next_plus(nearest))
    return g, (twin[0]*scale/log_hi**2, twin[1]*scale/log_lo**2)


def above_gate(numerator, unit, threshold):
    lo, hi = sorted(Fraction(threshold)*bound for bound in unit)
    assert numerator >= hi or numerator < lo
    return numerator >= hi


def central_semis(n, s, center_primes, primes, table):
    """Cross-check the least-factor count by enumerating prime products."""
    least = ceil_root(s**41, 200)
    forward = set()
    for m in center_primes:
        y = s-m
        p = table[y]
        q = y//p
        if least <= p < q and table[q] == q:
            forward.add(m)
    reverse = set()
    y_lo, y_hi = s-n//2, s-(n+3)//4
    for p in primes[bisect_left(primes, least):bisect_right(primes, isqrt(y_hi))]:
        lower = max(p+1, (y_lo+p-1)//p)
        for q in primes[bisect_left(primes, lower):bisect_right(primes, y_hi//p)]:
            m = s-p*q
            if table[m] == m:
                reverse.add(m)
    assert forward == reverse
    return len(forward)


def credits_by_least_factor(n, s, table):
    source_min = ceil_root(s**41, 200)
    partner_min = ceil_root(s**99, 500)
    divisions = (ceil_root(s**23, 100), ceil_root(s**26, 100))
    bands = [0, 0, 0]
    for m in range((n+3)//4, n//2+1):
        y = s-m
        if table[m] == m or table[m] < partner_min or table[y] < source_min:
            continue
        source_primes = factors(y, table)
        if len(source_primes) in (3, 4) and len(set(source_primes)) == len(source_primes):
            bands[bisect_right(divisions, table[y])] += 1
    return tuple(bands)


@dataclass(frozen=True)
class Row:
    n: int
    lower_ratio: tuple
    lower_pass: bool
    rough: bool
    credit: bool
    without_band: tuple
    counts: tuple


def observe(n, primes, table, twin):
    s = n+2
    center = primes[bisect_left(primes, (n+3)//4):bisect_right(primes, n//2)]
    lower_primes = sum(table[n-m] == n-m for m in center)
    upper_primes = sum(table[s-m] == s-m for m in center)
    g_n, unit_n = units(n, n, table, twin)
    g_s, unit_s = units(n, s, table, twin)
    # ln x >= (2/3) floor(log2 x). One orientation already suffices.
    log_floor = Fraction(4, 9)*(((n+3)//4).bit_length()-1)*((n//2).bit_length()-1)
    lower_pass = lower_primes*log_floor > n*g_n/400
    assert upper_primes*log_floor > s*g_s/11000
    ratio = (lower_primes/unit_n[1], lower_primes/unit_n[0])
    rough_min = ceil_root(s**2, 7)
    rough = sum(table[s-m] >= rough_min for m in center)
    semis = central_semis(n, s, center, primes, table)
    bands = credits_by_least_factor(n, s, table)
    credit = sum(bands)
    rough_pass = above_gate(rough-semis, unit_s, ".16062")
    credit_pass = above_gate(credit-semis, unit_s, "-.7666797")
    ablated = tuple(above_gate(credit-b-semis, unit_s, "-.7666797") for b in bands)
    return Row(n, ratio, lower_pass, rough_pass, credit_pass, ablated, bands)


def report(title, rows):
    pairs = ((True, False), (False, True), (True, True), (False, False))
    print(title, len(rows), "rough only, credit only, both, neither:",
          *(sum((r.rough, r.credit) == pair for r in rows) for pair in pairs))
    print("passes lost on deleting each band:",
          *(sum(r.credit and not r.without_band[j] for r in rows) for j in range(3)))
    print("credit rows by band:", *(sum(r.counts[j] for r in rows) for j in range(3)))


if __name__ == "__main__":
    limit = max(BASES)+12*MEMBERS+2
    primes = primes_through(limit)
    table = smallest_factors(limit)
    twin = twin_constant_bounds()
    all_rows, pressure = [], []
    for base in BASES:
        start = base+(2-base)%12
        batch = [observe(start+12*j, primes, table, twin) for j in range(MEMBERS)]
        ordered = sorted(batch, key=lambda r: (r.lower_ratio[0], r.n))
        assert max(r.lower_ratio[1] for r in ordered[:10]) < min(r.lower_ratio[0] for r in ordered[10:])
        pressure.extend(ordered[:10])
        all_rows.extend(batch)
        report(str(base), batch)
    report("all", all_rows)
    report("lowest ten per block", pressure)
    print("members failing the lower NG(N)/400 test:", sum(not r.lower_pass for r in all_rows))
