"""H’s integer Parseval check, with J’s fixed-gcd multiplier tests. Standard library."""

from fractions import Fraction
from functools import cache
from math import gcd, isqrt

@cache
def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


@cache
def mobius(n):
    if n == 1:
        return 1
    return -sum(mobius(d) for d in divisors(n) if d < n)


@cache
def phi(n):
    return sum(gcd(k, n) == 1 for k in range(n))


@cache
def ramanujan(q, t):
    return sum(d * mobius(q // d) for d in divisors(gcd(q, t)))


def is_prime(n):
    return n >= 2 and all(n % p for p in range(2, isqrt(n) + 1))


def squarefree(n):
    return all(n % (p * p) for p in range(2, isqrt(n) + 1))


def unit_characters(q, units):
    """Extend a character over one cyclic quotient at each step."""
    order = len(units)
    chars = [{1 % q: 0}]
    for g in units:
        known = chars[0]
        if g in known:
            continue
        cosets = [1 % q]
        power = g
        while power not in known:
            cosets.append(power)
            power = power*g % q
        extended = []
        for chi in chars:
            for value in range(order):
                if len(cosets)*value % order != chi[power]:
                    continue
                extended.append({t*x % q: (phase+i*value) % order
                                 for i,t in enumerate(cosets) for x,phase in chi.items()})
        chars = extended
    assert len(chars) == order and all(len(chi) == order for chi in chars)
    return chars


def check():
    actual = [p for p in range(383, 998) if is_prime(p)]
    centers = nonunit = cases = 0
    for q in range(1, 41):
        units = [x for x in range(q) if gcd(x, q) == 1]
        group_order = len(units)
        chars = unit_characters(q, units)
        for smooth_model in (0, len(actual)+5):
            # Multiplication by phi(q) clears the rational mean per unit.
            weights = {x: group_order*sum(1 for p in actual if p % q == x)-smooth_model
                       for x in units}
            additive = 0
            for d in divisors(q):
                additive += sum(u*v*ramanujan(d, x-y)
                                for x,u in weights.items() for y,v in weights.items())
            # Average the sum over all Galois conjugates. This equals the
            # sum over the dual group since that group is permuted by each unit.
            energy_numerator = 0
            kernel = [ramanujan(group_order, i) for i in range(group_order)]
            for chi in chars:
                energy_numerator += sum(
                    u*v*kernel[(chi[x]-chi[y]) % group_order]
                    for x,u in weights.items() for y,v in weights.items())
            multiplicative = Fraction(energy_numerator, phi(group_order))
            assert additive == q*sum(v*v for v in weights.values())
            assert additive*group_order == q*multiplicative
            cases += 1
        for g in divisors(q):
            b = q//g
            for a in range(b):
                if gcd(a, b) != 1:
                    continue
                nums = [(a+b*h) % q for h in range(g)]
                assert len(set(nums)) == g
                for c in nums:
                    d = q//gcd(q,c)
                    assert Fraction(ramanujan(q,c), group_order) == Fraction(mobius(d), phi(d))
                    nonunit += gcd(c,q) > 1
                centers += 1
    print("exact full-energy tests, unreduced centers, nonunit lifts", cases, centers, nonunit)


def check_fixed_gcd():
    cases = 0
    for n in range(2, 201, 2):
        for g in divisors(n):
            if g % 2 or not squarefree(g):
                continue
            for k in range(1, 65):
                left = squarefree(g * k) and gcd(n, g * k) == g
                right = squarefree(k) and gcd(k, n) == 1
                assert left == right
                cases += 1
    print("fixed-gcd equivalences", cases)

    limit = 2310
    n = limit**12
    for g in (2, 6, 210, limit):
        indexed = [g * k for k in range(1, limit // g + 1)
                   if squarefree(k) and gcd(k, n) == 1]
        direct = [w for w in range(2, limit + 1, 2)
                  if squarefree(w) and gcd(n, w) == g]
        assert indexed == direct
        if g == limit:
            assert direct == [limit]
        print(f"N=2310^12, g={g}, legal steps={len(direct)}")


if __name__ == "__main__":
    check()
    check_fixed_gcd()
