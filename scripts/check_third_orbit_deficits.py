"""Exact checks of thirds of the circle, denominator widths, and prime-class moments."""

from fractions import Fraction
from math import gcd, isqrt


def check_rational_arcs(cutoff):
    # The common factor cutoff/X is omitted from every radius.
    radii = {}
    for q in range(1, cutoff + 1):
        for a in range(q):
            if gcd(a, q) != 1:
                continue
            for j in range(3):
                center = (Fraction(a, q) + Fraction(j, 3)) % 1
                radii[center] = max(radii.get(center, Fraction()), Fraction(1, q))
    predicted = {}
    for q in range(1, 3 * cutoff + 1):
        least = q // 3 if q % 3 == 0 and q % 9 else q
        if least <= cutoff:
            for a in range(q):
                if gcd(a, q) == 1:
                    predicted[Fraction(a, q)] = Fraction(1, least)
    assert radii == predicted
    return len(radii)


def check_moments(size):
    modulus = 1009
    generator = next(g for g in range(2, modulus)
                     if all(pow(g, 1008 // ell, modulus) != 1 for ell in (2, 3, 7)))
    root = pow(generator, 1008 // size, modulus)
    phases = [pow(root, index, modulus) for index in range(size)]
    primes = [n for n in range(5, size) if all(n % k for k in range(2, isqrt(n) + 1))]
    def at(p, j):
        return phases[p * j % size] * (1 + p % 7)
    parts = [[sum(at(p, j) for p in primes if p % 3 == a) % modulus
              for j in range(size)] for a in (1, 2)]
    both = [(a+b) % modulus for a, b in zip(*parts)]
    targets = [2 * m*m for m in range(1, 13) if m % 3]
    checks = 0
    for cut in range(1, size // 3 + 1):
        selected = [j for j in range(size) if j % (size // 3) < cut]
        total, separate, mixed = 0, 0, 0
        for j in selected:
            norm1 = parts[0][j] * parts[0][-j]
            norm2 = parts[1][j] * parts[1][-j]
            total += (both[j] * both[-j])**2
            separate += norm1**2 + norm2**2
            mixed += norm1 * norm2
        assert (total - separate - 4*mixed) % modulus == 0
        for n in targets:
            for shift, selected_part in zip((0, 2), parts):
                error = sum((both[j]**2 - selected_part[j]**2)
                            * phases[-(n+shift)*j % size] for j in selected)
                assert error % modulus == 0
                checks += 1
        checks += 1
    return checks


if __name__ == "__main__":
    centers = sum(check_rational_arcs(cut) for cut in range(1, 49))
    checks = sum(check_moments(size) for size in (36, 72, 144))
    print("exact center/radius checks:", centers)
    print("prime-table Fourier and fourth-moment identities:", checks)
