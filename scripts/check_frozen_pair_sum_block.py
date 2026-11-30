"""Check signed prefix rounding, frozen-domain Fourier shifts and the 1/8 budget."""

from cmath import exp
from collections import defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import fsum, gcd, isqrt, log, pi, sin, sqrt


def phase(x):
    return exp(2j * pi * (x % 1))


def crossing(rows, fraction):
    if fraction == 0:
        return 0
    if fraction == 1:
        return len(rows)
    total = sum(rows)
    level = fraction * total
    if total == 0:
        return 0
    prefix = 0
    for index, row in enumerate(rows, 1):
        prefix += row
        if (prefix >= level if total > 0 else prefix <= level):
            return index
    raise AssertionError("Final prefix must cross an intermediate level")


def signed_checks():
    cases = 0
    for length in range(1, 6):
        for rows in product(range(-2, 3), repeat=length):
            for numerator in range(6):
                fraction = Fraction(numerator, 5)
                take = crossing(rows, fraction)
                error = abs(sum(rows[:take]) - fraction * sum(rows))
                assert error <= max(map(abs, rows))
                cases += 1
    return cases


def mask_coefficients(offset, exact=False):
    factors = {-1: Fraction(-1, 4), 0: Fraction(1, 2), 1: Fraction(-1, 4)}
    result = defaultdict(lambda: 0)
    for i, a in factors.items():
        for j, b in factors.items():
            result[i + j] += a * b * (1 if exact else phase(-j * offset))
    return result


def domain(n, w, h):
    cutoff = int(n ** .1)
    while (cutoff + 1)**10 <= n:
        cutoff += 1
    while cutoff**10 > n:
        cutoff -= 1
    forbidden = [((j + .5 - 1/32)/w, (j + .5 + 1/32)/w) for j in range(w)]
    for q in range(1, cutoff + 1):
        for a in range(q):
            if gcd(a, q) == 1:
                for shift in (-1, 0, 1):
                    center = a/q + shift
                    if center + h > 0 and center - h < 1:
                        forbidden.append((max(0, center-h), min(1, center+h)))
    result, right = [], 0
    for a, b in sorted(forbidden):
        if a > right:
            result.append((right, a))
        right = max(right, b)
    if right < 1:
        result.append((right, 1))
    return result


def harmonic(d, intervals):
    if d == 0:
        return sum(b-a for a, b in intervals)
    def value(t):
        numerator, modulus = t.as_integer_ratio()
        return sin(2*pi*((d*numerator) % modulus)/modulus)
    return fsum((value(b) - value(a)) / (2*pi*d)
                for a, b in intervals)


def sample_primes(centers, n, x):
    windows = [(c-1500, c+1500) if i == 1 else (c-230, c+230)
               for i, c in enumerate(centers)]
    windows.extend([(2, 1000), (n-1000, x-2)])
    limit = isqrt(max(b for _, b in windows))
    sieve = bytearray(b"\1") * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            start = p*p
            sieve[start::p] = bytes((limit-start)//p+1)
    divisors = [p for p in range(2, limit + 1) if sieve[p]]
    found = set()
    for a, b in windows:
        segment = bytearray(b"\1") * (b-a+1)
        for p in divisors:
            start = max(p*p, (a+p-1)//p*p)
            if start <= b:
                segment[start-a::p] = bytes((b-start)//p+1)
        found.update(a+i for i, yes in enumerate(segment) if yes)
    central = {p for p in found if 1000 < p < n-1000}
    for t in (n, x):
        p = next(p for p in sorted(found) if p <= 1000 and t-p in found)
        central.update((p, t-p))
    return sorted(central)


def finite_prime_rows(n, w):
    assert w**12 <= n
    x, h = n+w, log(n)**4/n
    delta = .75*h
    cutoff = int(n ** (99/2000))
    assert cutoff in (2, 4)
    # For these cutoffs the only possible nonconstant divisor term is d=3.
    # An even smoothing kernel reproduces the affine primitive in its interior.
    chi3 = 0 if cutoff == 2 else (1-.001-log(3)/log(cutoff))/(1-.002)
    primes = sample_primes([n//2 + round(j/(7*delta)) for j in (-2, 0, 2)], n, x)
    coeff = {}
    for p in primes:
        u, v = (1-chi3 * (t % 3 != 0 and (t-p) % 3 == 0) for t in (n, x))
        coeff[p] = log(p)*(u+v-u*v)
    rows = defaultdict(list)
    for p, q in combinations_with_replacement(primes, 2):
        rows[p+q].append((1 if p == q else 2)*coeff[p]*coeff[q])
    intervals = domain(n, w, h)
    assert intervals
    numerator, denominator = delta.as_integer_ratio()
    def angle(integer):
        return (integer*numerator % denominator)/denominator
    weights = mask_coefficients(angle(w))
    direct, shifted, rounded, errors = [], [], [], []
    for s, line in rows.items():
        mask = sin(pi*angle(s-n))**2 * sin(pi*angle(s-x))**2
        assert abs(sum(a*phase(k*angle(s-n)) for k, a in weights.items()) - mask) < 1e-12
        take = crossing(line, mask)
        if s in (n, x):
            assert take == 0
        diff = sum(line[:take])-mask*sum(line)
        assert abs(diff) <= max(map(abs, line)) + 1e-7
        errors.append(diff*diff)
        for t in (n, x):
            integral = harmonic(s-t, intervals)
            direct.append(mask*sum(line)*integral)
            rounded.append(sum(line[:take])*integral)
            translated = sum(a * phase(k*angle(t-n)) * phase(k*angle(s-t))
                             for k, a in weights.items())
            shifted.append(translated.real*sum(line)*integral)
    assert abs(fsum(shifted) - fsum(direct)) < 1e-6
    assert abs(fsum(rounded) - fsum(direct)) <= 2*sqrt(fsum(errors)) + 1e-7
    assert all(t in rows for t in (n, x))
    count = sum(len(line) for line in rows.values())
    return f"N={n} W={w} D={cutoff} primes={len(primes)} unordered_rows={count} sums={len(rows)}"


def model_peak():
    x = 32768
    radius = 128/x
    def mass(shift):
        a, b = shift-radius, shift+radius
        return (b-a) + fsum((1-j/(x+1))*(sin(2*pi*j*b)-sin(2*pi*j*a))/(pi*j)
                            for j in range(1, x+1))
    low, high = mass(.75*radius), mass(1.5*radius)
    part = -(3*mass(0)/8-low/2+high/8)
    assert low > .995 and high < .002 and abs(part-.125) < .002
    return part


if __name__ == "__main__":
    centered = mask_coefficients(0, exact=True)
    assert sum(centered[k] for k in (-1, 0, 1)) == Fraction(-1, 8)
    assert centered[-2] + centered[2] == Fraction(1, 8)
    beta = 1-1/16+sin(pi/16)/pi
    print(f"signed_prefix_cases={signed_checks()} normalized_single_center={model_peak():.9f}")
    for n, w in [(2**21, 2), (2**42, 6)]:
        print(finite_prime_rows(n, w))
    print(f"block={beta/8:.12f} target_remainder={-7/16-beta/8:.12f} "
          f"remainder_baseline={-9*beta/8:.12f}")
