"""Exact character enumeration for the conductor cut on a product fibre."""

from collections import Counter
from math import gcd, isqrt


def character_table(q):
    """Extend characters of subgroups one generator at a time, in phase units 1/phi(q)."""
    units = [a for a in range(1, q) if gcd(a, q) == 1]
    order = len(units)
    tables = [{1: 0}]
    generators = []
    for g in units:
        if g in tables[0]:
            continue
        generators.append(g)
        powers = [1]
        x = g
        while x not in tables[0]:
            powers.append(x)
            x = x*g % q
        index = len(powers)
        extended = []
        for old in tables:
            for lift in range(order):
                if index*lift % order == old[x]:
                    extended.append({a*h % q: (phase+j*lift) % order
                                     for a, phase in old.items() for j, h in enumerate(powers)})
        tables = extended
    divisors = [d for d in range(1, q+1) if q % d == 0]
    kernels = {d: [a for a in units if (a-1) % d == 0] for d in divisors}
    conductor = {tuple(values[g] for g in generators):
                 next(d for d in divisors if all(values[a] == 0 for a in kernels[d]))
                 for values in tables}
    assert len(conductor) == order
    return conductor, divisors


def check(q):
    conductor, divisors = character_table(q)
    order = len(conductor)
    omega = sum(1 for p in divisors if p > 1 and
                all(p % d for d in range(2, isqrt(p)+1)))

    def combine(x, i, y, j):
        return tuple((i*a+j*b) % order for a, b in zip(x, y))

    identity = next(x for x, d in conductor.items() if d == 1)
    checks = 0
    for i, j in [(1, -1), (-2, 2), (0, 1), (3, 1), (1, 4), (6, 2)]:
        power_image = Counter(combine(x, i-j, identity, 0) for x in conductor)
        torsion = power_image[identity]
        assert set(power_image.values()) == {torsion}
        assert torsion <= abs(i-j)**(omega+1)
        if q == 16 and (i, j) == (1, -1):
            assert torsion == 4  # (Z/16Z)^* has two independent 2-torsion directions.
        pairs = [(combine(x, 1, y, 1), conductor[combine(x, i, y, j)])
                 for x in conductor for y in conductor]
        for cutoff in sorted({1, 3, 6, max(1, q//4), q}):
            low = [rho for rho, d in conductor.items() if d <= cutoff]
            observed = Counter(eta for eta, d in pairs if d <= cutoff)
            for eta in conductor:
                predicted = torsion * sum(combine(rho, 1, eta, -j) in power_image for rho in low)
                assert observed[eta] == predicted <= cutoff*len(divisors)*torsion
                checks += 1
    return checks


if __name__ == "__main__":
    moduli = [*range(2, 49), 56, 64, 72, 80, 96, 108, 120, 128]
    checks = sum(check(q) for q in moduli)
    print(f"{len(moduli)} moduli, {checks} exact product-fibre counts")
    print("Included q=16 with four square roots of the principal character.")
