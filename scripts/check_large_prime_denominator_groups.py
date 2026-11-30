"""Check the complete-numerator sums grouped by their unique large prime."""

from cmath import exp
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, isqrt, log, tau


def primes_below(limit):
    return [p for p in range(2, limit)
            if all(p % t for t in range(2, isqrt(p) + 1))]


@cache
def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


@cache
def ramanujan(q, k):
    # Sum over all q-th roots, then remove proper orders.
    return (q if k % q == 0 else 0) - sum(
        ramanujan(d, k % d) for d in divisors(q) if d < q
    )


def coefficients(weights):
    normalizing = sum(weights.values())
    assert normalizing > 0
    result = {}
    for m, weight in weights.items():
        for q in divisors(m):
            result[q] = result.get(q, 0) + Fraction(weight, m * normalizing)
    return result


def exact_kernel(weights, denominator_weights, p, k):
    direct = sum(weight * ramanujan(q, k % q)
                 for q, weight in denominator_weights.items() if q % p == 0)
    cofactor_mass = sum(weight for m, weight in weights.items()
                        if m % p == 0 and k % (m // p) == 0)
    grouped = Fraction((p * int(k % p == 0) - 1) * cofactor_mass,
                       p * sum(weights.values()))
    return direct, grouped


def physical_congruence(rows, modulus, target):
    return sum(weight for (u, v), weight in rows.items()
               if (u + v - target) % modulus == 0)


def physical_group(weights, p, rows, target):
    result = 0
    for m, weight in weights.items():
        if m % p == 0:
            b = m // p
            result += weight * (physical_congruence(rows, m, target)
                                - Fraction(physical_congruence(rows, b, target), p))
    return result / sum(weights.values())


def check_exact():
    kernel_checks = table_checks = 0
    for h in (9, 14, 21, 36, 55):
        weight_families = [
            {m: (m - h) * (2 * h - m) for m in range(h + 1, 2 * h)},
            {m: (m % 5) ** 2 for m in range(h + 1, 2 * h)},
        ]
        # Includes diagonal rows, nonunits, negative weights and k of either sign.
        rows = {(u, v): (3 * u + v) % 9 - 4
                for u in range(1, 21) for v in range(2, 28) if (u + 2 * v) % 3}
        for weights in weight_families:
            a = coefficients(weights)
            minimum = isqrt(2 * h) + 1
            for cutoff in sorted({minimum, max(minimum, h // 2), h - 1}):
                large = [p for p in primes_below(2 * h) if p > cutoff]
                assert cutoff * cutoff > 2 * h
                assert all(sum(q % p == 0 for p in large) <= 1 for q in a)
                for p in large:
                    for k in range(-2 * h, 2 * h + 1):
                        direct, grouped = exact_kernel(weights, a, p, k)
                        assert direct == grouped, (h, p, k, direct, grouped)
                        kernel_checks += 1
                    for target in (18, 20, 30, 32):
                        direct = sum(weight * exact_kernel(weights, a, p, u + v - target)[0]
                                     for (u, v), weight in rows.items())
                        assert direct == physical_group(weights, p, rows, target)
                        table_checks += 1
    print(f"Exact kernels: {kernel_checks:,}; exact signed row sums: {table_checks:,}")


def check_fourier():
    # Real von Mangoldt coefficients: compare the original complex expression
    # with a direct count of the same ordered rows in the congruence tables.
    checked = 0
    worst = 0.0
    h, limit = 19, 88
    weights = {m: (m - h) * (2 * h - m) for m in range(h + 1, 2 * h)}
    a = coefficients(weights)
    mangoldt = {}
    for p in primes_below(limit + 1):
        n = p
        while n <= limit:
            mangoldt[n] = log(p)
            n *= p
    for target in (70, 72, 82, 84):
        for p in primes_below(2 * h):
            if p <= isqrt(2 * h) + 1:
                continue
            fourier = 0j
            for q, weight in a.items():
                if q % p:
                    continue
                for u in range(q):
                    if gcd(u, q) == 1:
                        s = sum(w * exp(1j * tau * ((n * u) % q) / q)
                                for n, w in mangoldt.items())
                        fourier += float(weight) * s ** 2 * exp(
                            -1j * tau * ((target * u) % q) / q)
            grouped = 0.0
            for m, weight in weights.items():
                if m % p:
                    continue
                b = m // p
                grouped += weight * sum(x * y * (int((r + s - target) % m == 0)
                                        - int((r + s - target) % b == 0) / p)
                                        for r, x in mangoldt.items() for s, y in mangoldt.items())
            error = abs(fourier - grouped / sum(weights.values()))
            assert error < 1e-9, (target, p, error)
            worst = max(worst, error)
            checked += 1
    print(f"Full complex Fourier versus physical Mangoldt sums: {checked}; max error {worst:.2g}")


def check_unit_reflections():
    checked = 0
    for p in primes_below(40):
        weights = {r: (3 * r + 5) ** 2 % 47 for r in range(1, p)}
        total = sum(weights.values())
        mean = Fraction(total, p - 1)
        deviations = {r: weight - mean for r, weight in weights.items()}
        deviations[0] = 0
        for target in range(1, p):
            pairs = sum(weight * weights.get((target - r) % p, 0)
                        for r, weight in weights.items())
            reflection = sum(value * deviations[(target - r) % p]
                             for r, value in deviations.items())
            correction = 2 * mean * deviations[target] + mean ** 2 / p
            assert pairs - Fraction(total ** 2, p) == reflection - correction
            checked += 1
    print(f"Exact unit-class reflections: {checked}")


def check_masked_comparison():
    # The scaled example uses integer weights on primes for exact arithmetic.
    x, h, cutoff = 46, 15, 6
    targets = (x - 2, x)
    original = {p: p.bit_length() for p in primes_below(x + 1)}
    neighbors = {p: set() for p in original if 2 * p not in targets}
    for p in neighbors:
        neighbors[p] = {t - p for t in targets if t - p in neighbors}
    # Orient each edge toward the larger endpoint.
    model = {p: 2 ** len(adjacent) * original[p]
             for p, adjacent in neighbors.items() if all(q < p for q in adjacent)}

    def convolution(weights):
        return [sum(w * weights.get(s - p, 0) for p, w in weights.items())
                for s in range(2 * x + 1)]

    r, r_model = convolution(original), convolution(model)
    assert all(r[t] > 0 and r_model[t] == 0 for t in targets)
    differences = [modified - true for modified, true in zip(r_model, r)]
    gap = max(abs(differences[s]) for s in range(2, 2 * x + 1) if s not in targets)
    normalizing = h - 1  # Unit weight at each integer in (h, 2h).
    pieces = [(p, m // p) for m in range(h + 1, 2 * h)
              for p in primes_below(2 * h) if p > cutoff and m % p == 0]
    absolute_bound = Fraction(4 * x, h) + 2
    checks = 0
    for target, other in (targets, tuple(reversed(targets))):
        kernels = [[(int((s - target) % (p * b) == 0)
                     - Fraction(int((s - target) % b == 0), p)) / normalizing
                    for s in range(2, 2 * x + 1)] for p, b in pieces]
        changes = [sum(d * k for d, k in zip(differences[2:], kernel))
                   for kernel in kernels]
        assert sum(map(abs, changes)) <= Fraction(len(pieces), normalizing) * (
            r[target] + Fraction(r[other], cutoff) + absolute_bound * gap)
        # Exhaust sign corners and indicator masks for this same modified table.
        for choices in ((-1, 1), (0, 1)):
            for mask in product(choices, repeat=len(pieces)):
                rho = Fraction(sum(map(abs, mask)), normalizing)
                combined = [sum(c * k for c, k in zip(mask, row)) for row in zip(*kernels)]
                assert sum(map(abs, combined)) <= rho * absolute_bound
                assert abs(combined[target - 2]) <= rho
                assert abs(combined[other - 2]) <= rho / cutoff
                total_change = sum(c * change for c, change in zip(mask, changes))
                residual = total_change + combined[target - 2] * r[target]
                assert abs(residual) <= rho * (absolute_bound * gap + Fraction(r[other], cutoff))
                checks += 1
    print(f"Exact masked model comparisons on the two endpoints: {checks:,}")


if __name__ == "__main__":
    check_exact()
    check_fourier()
    check_unit_reflections()
    check_masked_comparison()
    # When p² enters the support, the proposed single-p formula may fail.
    witness = exact_kernel({9: 1}, coefficients({9: 1}), 3, 1)
    assert witness == (Fraction(-1, 9), 0)
    print("Prime-square boundary witness: exact -1/9 versus predicted 0.")
