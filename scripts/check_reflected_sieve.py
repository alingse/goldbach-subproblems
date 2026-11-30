"""Exact checks of the reflected quadratic weight and its major-arc factors.

Run with python3 -B check_reflected_sieve.py. Uses only integer and rational
arithmetic; GRH estimates for growing moduli are separate analytic inputs.
"""

from fractions import Fraction as F
from functools import cache
from math import gcd, lcm, prod


def log_bounds(x, terms):
    """Rational enclosure of log(x) for x>1 by the atanh series."""
    r = (x-1)/(x+1)
    low = 2*sum(r**(2*j+1)/(2*j+1) for j in range(terms))
    return low, low + 2*r**(2*terms+1)/((2*terms+1)*(1-r*r))


def check_quadratic():
    # Normal equations for the minimizing polynomial w=1+bK+cK^2. After
    # clearing denominators the three identities have degree at most six.
    for lam in map(F, range(1, 10)):
        D = 1 + lam + lam*lam/2
        a = [F(1), -(lam+F(3, 2))/D, 1/(2*D)]
        moments = [1, lam, lam**2+lam, lam**3+3*lam**2+lam,
                   lam**4+6*lam**3+7*lam**2+lam]
        assert sum(a[i]*moments[i+1] for i in range(3)) == 0
        assert sum(a[i]*moments[i+2] for i in range(3)) == 0
        assert sum(a[i]*a[j]*moments[i+j] for i in range(3) for j in range(3)) == 1/D
    # log(7)=2 atanh(3/4), with a geometric majorant for the remaining tail.
    low, high = log_bounds(F(7), 64)
    def two_endpoints(lam):
        return 2/(1+lam+lam*lam/2)
    assert F("0.41329202507712") < two_endpoints(high) < two_endpoints(low) < F("0.41329202507714")
    print("quadratic_double_energy in (0.41329202507712, 0.41329202507714)")


@cache
def divisors(n):
    return tuple(i for i in range(1, n+1) if n % i == 0)


@cache
def mu(n):
    return 1 if n == 1 else -sum(mu(d) for d in divisors(n) if d < n)


@cache
def phi(n):
    return sum(gcd(i, n) == 1 for i in range(n))


@cache
def ramanujan(q, k):
    return sum(d*mu(q//d) for d in divisors(gcd(q, k)))


@cache
def histogram(target, d, q):
    modulus = lcm(d, q)
    hist = [0]*q
    for x in range(modulus):
        if gcd(x, modulus) == 1 and (x-target) % d == 0:
            hist[x % q] += 1
    return [(i, hits) for i, hits in enumerate(hist) if hits], phi(modulus)


@cache
def from_residues(target, d, e, q):
    left, mass_l = histogram(target, d, q)
    right, mass_r = histogram(target, e, q)
    numerator = sum(h*k*ramanujan(q, (x+y-target) % q)
                    for x, h in left for y, k in right)
    return F(numerator, mass_l*mass_r)


def check_local_factors():
    checked = cancellations = 0
    for target in (8, 18, 22, 30, 42):
        for d in divisors(35):
            for e in divisors(35):
                shared = lcm(d, e)
                if gcd(target, shared) > 1:
                    continue
                for q in range(1, 32):
                    local, rest = gcd(q, shared), q//gcd(q, shared)
                    expected = F(0)
                    if mu(q):
                        expected = F(mu(local)*ramanujan(rest, -target),
                                     phi(d)*phi(e)*phi(rest)**2)
                    assert from_residues(target, d, e, q) == expected
                    checked += 1
                if shared > 1:
                    for rest in (1, 2, 3, 6):
                        assert sum(from_residues(target, d, e, k*rest)
                                   for k in divisors(shared)) == 0
                        cancellations += 1
    print(f"local_coefficients={checked} complete_zero_sums={cancellations}")


@cache
def centered_histogram(target, d, q):
    modulus = lcm(d, q)
    primes = [p for p in divisors(d) if len(divisors(p)) == 2]
    hist = [0]*q
    for x in range(modulus):
        if gcd(x, modulus) == 1:
            hist[x % q] += prod(p-2 if x % p == target % p else -1 for p in primes)
    return [(i, n) for i, n in enumerate(hist) if n], phi(modulus)*prod(p-2 for p in primes)


def centered_gram(target, d, e, q):
    left, left_mass = centered_histogram(target, d, q)
    right, right_mass = centered_histogram(target, e, q)
    # Conjugating the second Fourier amplitude puts x-y in the Ramanujan sum.
    total = sum(a*b*ramanujan(q, (x-y) % q) for x, a in left for y, b in right)
    return F(total, left_mass*right_mass)


def check_major_energy():
    entries = nonzero = 0
    for target in (8, 22, 30, 42):
        for q in (*range(1, 32), 35, 70, 105, 175):
            for d in divisors(35):
                for e in divisors(35):
                    if gcd(target, d*e) != 1:
                        continue
                    expected = F(0)
                    if mu(q) and d == e and q % d == 0:
                        h_inverse = prod(p-2 for p in divisors(d) if len(divisors(p)) == 2)
                        expected = F(d, h_inverse*phi(d)*phi(q//d))
                    assert centered_gram(target, d, e, q) == expected
                    entries += 1
                    nonzero += bool(expected)
    diag = [centered_gram(22, d, d, 35) for d in divisors(35)]
    assert diag == [F(1, 24), F(5, 72), F(7, 120), F(7, 72)]
    delta, gamma = F(1, 25), F(1, 10)
    selberg = (1-gamma)/delta + F(1, 2)
    low, high = log_bounds(1+delta/(1-gamma), 8)
    assert selberg == 23
    assert F("22.99637635487263") < 1/high < 1/low < F("22.99637635487265")
    print(f"energy_Gram_entries={entries} nonzero_diagonal_entries={nonzero} "
          f"q35_diagonal={','.join(map(str, diag))}")
    print(f"minor_Selberg={selberg} optimal in (22.99637635487263, 22.99637635487265)")


def check_reflection():
    # Genuine Mangoldt support with a fixed small prime band for the finite test.
    limit = 1050
    prime_base = {}
    for p in range(2, limit+1):
        if len(divisors(p)) != 2:
            continue
        power = p
        while power <= limit:
            prime_base[power] = p
            power *= p
    rows = exceptional = unchanged = 0
    for target in range(1000, limit+1, 2):
        band = {p for p in (5, 7, 11, 13, 17) if target % p}
        def count(n):
            return sum((target-n) % p == 0 for p in band)
        assert count(target) == len(band)  # Every selected divisor divides zero.
        for n, p in prime_base.items():
            m = target-n
            if m not in prime_base:
                continue
            marks = count(n), count(m)
            assert marks == (int(prime_base[m] in band), int(p in band))
            rows += 1
            if any(marks):
                exceptional += 1
            else:
                unchanged += 1
    assert exceptional and unchanged
    print(f"reflected_prime_power_rows={rows} unmarked={unchanged} exceptional={exceptional}")


if __name__ == "__main__":
    check_quadratic()
    check_local_factors()
    check_major_energy()
    check_reflection()
