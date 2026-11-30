"""Check complete two-target Gauss kernels exactly, using cyclotomic traces."""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from math import factorial, gcd, isqrt


@lru_cache(None)
def divisors(n):
    return [d for d in range(1, n+1) if n % d == 0]


@lru_cache(None)
def phi(n):
    return sum(gcd(a, n) == 1 for a in range(1, n+1))


@lru_cache(None)
def mu(n):
    return 1 if n == 1 else -sum(mu(d) for d in divisors(n) if d != n)


@lru_cache(None)
def ramanujan(n, k):
    return sum(d*mu(n//d) for d in divisors(gcd(n, k)))


def is_zero(terms, order):
    # Tr(P conjugate(P)) is a sum of nonnegative squares at all embeddings.
    terms = [(i, a) for i, a in terms.items() if a]
    if not terms:
        return True
    trace = sum(a*b*ramanujan(order, (i-j) % order)
                for i, a in terms for j, b in terms)
    assert trace >= 0
    return trace == 0


def character_groups(q):
    units = [a for a in range(1, q) if gcd(a, q) == 1]
    size = len(units)
    tables = [{1: 0}]
    for g in units:
        if g in tables[0]:
            continue
        powers, x = [1], g
        while x not in tables[0]:
            powers.append(x)
            x = x*g % q
        step = len(powers)
        tables = [{a*h % q: (phase+j*lift) % size
                   for a, phase in old.items() for j, h in enumerate(powers)}
                  for old in tables for lift in range(size) if step*lift % size == old[x]]
    assert len(tables) == size
    groups = defaultdict(list)
    for values in tables:
        s = next(d for d in divisors(q)
                 if all(values[a] == 0 for a in units if (a-1) % d == 0))
        groups[s].append(values)
    return units, groups


def active(q, s, t):
    reduced = q//gcd(q, t)
    return reduced % s == 0 and gcd(reduced//s, s) == 1 and mu(reduced//s) != 0


def check(q):
    units, groups = character_groups(q)
    size = len(units)
    order = q*size//gcd(q, size)
    ratios = unequal = moments = supports = 0
    for s, chars in groups.items():
        endpoints = range(q)
        for ch in chars:
            kernels = [Counter((ch[a]*(order//size)-t*a*(order//q)) % order
                               for a in units) for t in endpoints]
            for t in endpoints:
                assert is_zero(kernels[t], order) != active(q, s, t)
                supports += 1
            for n in range(10, 35, 2):
                for w in (2, 6, 10, 14):
                    x = n+w
                    if not (active(q, s, n) and active(q, s, x)):
                        continue
                    g, dn, dx = gcd(n, w), gcd(q, n), gcd(q, x)
                    assert gcd(s, (n//g)*(x//g)) == 1
                    u = next(a for a in units if (a*(n//g)-x//g) % s == 0)
                    sign = mu(q//dn//s)*mu(q//dx//s)
                    difference = Counter({j: phi(q//dx)*c for j, c in kernels[x % q].items()})
                    for j, c in kernels[n % q].items():
                        difference[(j-ch[u]*(order//size)) % order] -= sign*phi(q//dn)*c
                    assert is_zero(difference, order)
                    ratios += 1
                    unequal += (dn != dx)
                    if (q, s, n, w) == (12, 3, 10, 6):
                        assert sign == -1 and (q//dn, q//dx) == (6, 3)

        for n in range(10, 35, 2):
            for w in (2, 6, 10, 14):
                x, g = n+w, gcd(n, w)
                if not (active(q, s, n) and active(q, s, x)):
                    continue
                u = next(a for a in units if (a*(n//g)-x//g) % s == 0)
                for j in (1, 2, 3, 5):
                    dj = (x//g)**j-(n//g)**j
                    predicted = sum(phi(d)*mu(s//d) for d in divisors(gcd(s, dj)))
                    terms = Counter((j*ch[u]) % size for ch in chars)
                    terms[0] -= predicted
                    assert abs(predicted) <= gcd(s, dj) and is_zero(terms, size)
                    moments += 1
    return ratios, unequal, moments, supports


def check_large_upper_target():
    n, w, s = 995336320, 2, 1000003
    x, q = n+w, 5*s
    assert w**12 <= n and w % 2 == n % 2 == 0
    assert x == 11+995336311 and gcd(q, 11*995336311) == 1
    for prime in (s, 11, 995336311):
        assert all(prime % d for d in range(2, isqrt(prime)+1))
    assert gcd(q, n) == 5 and gcd(q, x) == 1
    assert (4*n-x) % s == 0 and pow(4, (s-1)//2, s) == 1
    # Here k_N=1, k_X=5 and phi(5s)/phi(s)=4.
    assert mu(5) == -1
    coefficient = Fraction(s*(1-4), 4*(s-1))
    # Rational bounds for e from its Taylor series, then 21 < log(2X) < 43/2.
    e_lower = sum(Fraction(1, factorial(j)) for j in range(9))
    e_upper = e_lower + Fraction(10, 9*factorial(9))
    assert e_upper**21 < 2*x and (2*x)**2 < e_lower**43
    assert 9*Fraction(43, 2)**6 < x < 16*21**6
    h = (x+2)//3  # These bounds certify floor(sqrt(X)/log(2X)^3) = 3.
    assert h*h < 21**3*q*q and q < 2*h
    return coefficient


def check_small_conductor_layer():
    q, s, n, x = 35, 7, 4118, 4120
    units, groups = character_groups(q)
    size = len(units)
    order = q*size//gcd(q, size)
    layers = [Counter(), Counter()]
    assert len(groups[s]) == 5
    for ch in groups[s]:
        gn, gx = (Counter((ch[a]*(order//size)-a*t*(order//q)) % order for a in units)
                  for t in (n, x))
        for projected, layer in zip((gn, gx), layers):
            for i, ci in projected.items():
                for j, cj in (gn+gx).items():
                    # Twice the real part of conj(G_T) (G_N + G_X).
                    layer[(j-i) % order] += ci*cj
                    layer[(i-j) % order] += ci*cj
    expected = (Fraction(21, 8), Fraction(49, 2))
    for layer, value in zip(layers, expected):
        layer[0] -= int(2*size*value)
        assert is_zero(layer, order)
    return expected


if __name__ == "__main__":
    totals = [sum(column) for column in zip(*(check(q) for q in range(2, 40)))]
    # The quadratic mod-7 character is +1 at 2, while the two induced signs differ.
    n, x, q, s = 4118, 4120, 35, 7
    assert 1039+3079 == n and all(len(divisors(p)) == 2 for p in (1039, 3079))
    assert gcd(q, 1039*3079) == 1 and (2*(n//2)-x//2) % s == 0
    assert pow(2, (s-1)//2, s) == 1
    dn, dx = gcd(q, n), gcd(q, x)
    an, ax = (phi(q)//phi(q//d) for d in (dn, dx))
    sign = mu(q//dn//s)*mu(q//dx//s)
    assert Fraction(s*an*(an+sign*ax), phi(q)) == Fraction(-7, 8)
    print(f"q=2..39: {totals[3]} direct support checks, {totals[0]} exact endpoint ratios")
    print(f"{totals[1]} ratios with unequal gcd; {totals[2]} exact primitive moments")
    print("True lower-target row 1039 + 3079 at q=35, s=7: projected coefficient -7/8")
    print("Complete primitive conductor-7 layer (lower, upper):", *check_small_conductor_layer())
    print(f"True upper-target row 11 + 995336311 in the denominator range: {check_large_upper_target()}")
