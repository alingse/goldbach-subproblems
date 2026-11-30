"""Check the disjoint congruence classes that isolate even squarefree steps."""
from fractions import Fraction
from itertools import permutations
from math import factorial, gcd, isqrt, prod

from check_same_start_steps import prime_by_miller_rabin



def crt(residue, modulus, value, new_modulus):
    assert gcd(modulus, new_modulus) == 1
    k = (value-residue)*pow(modulus, -1, new_modulus) % new_modulus
    return residue + modulus*k, modulus*new_modulus


def check_squarefree_cofactors():
    d = 6
    squarefree = prime = squareful = 0
    for order in permutations((-4, 4)):
        a, modulus = 1, d
        for q, t in zip((5, 7), order):
            a, modulus = crt(a, modulus, -t*pow(d, -1, q*q), q*q)
        for j in range(2, 66):
            k = a + j*modulus
            assert gcd(d, k) == 1
            if any(k % (s*s) == 0 for s in range(2, isqrt(k)+1)):
                squareful += 1
                continue
            squarefree += 1
            prime += prime_by_miller_rabin(k)
            w = d*k
            assert all(t == 0 or (w+t) % 2 or any((w+t) % (s*s) == 0 for s in (2,5,7))
                       for t in range(-4, 5))
    assert (prime, squarefree-prime, squareful) == (43,84,1)
    for lam in (Fraction(2, 3), Fraction(7, 10), Fraction(37, 50)):
        k = 1-lam
        loss = max(0,2*lam-1) + max(0,3*lam-2)
        exponent = sum(max(0,j*k-lam) for j in range(1,12))
        assert exponent == 66*k-11*lam+loss
        assert 6+(5-lam)+exponent-78*k == -1+loss < 0
        assert 1-lam/2 > Fraction(1,4) + lam/2
    print("squarefree cofactor check: prime, composite squarefree, squareful",
          prime, squarefree-prime, squareful)


def main():
    d, small, radius = 210, 3, 12
    labels = tuple(range(-radius, 0, 4)) + tuple(range(4, radius+1, 4))
    precovered = {t for t in labels if (d+t) % small**2 == 0}
    assert precovered == {-12}
    needed = sorted(set(labels) - precovered)
    witnesses = (11, 13, 17, 19, 23)
    assert len(witnesses) == len(needed)
    classes = {}
    for perm in permutations(needed):
        a, modulus = 1, small
        for p, shift in zip(witnesses, perm):
            value = -shift * pow(d, -1, p*p)
            a, modulus = crt(a, modulus, value, p*p)
        assert gcd(a, modulus) == 1 and a not in classes
        assert all((d*a+t) % (p*p) == 0 for p, t in zip(witnesses, perm))
        classes[a] = perm
    assert len(classes) == factorial(len(needed))
    assert modulus == small*prod(p*p for p in witnesses)
    counts = []
    for a in sorted(classes):
        primes = []
        for k in range(8, 24):
            candidate = a + k*modulus
            if candidate % 2 and prime_by_miller_rabin(candidate):
                primes.append(candidate)
        counts.append(len(primes))
        for p in primes:
            w = d*p
            assert p > d and w % 4 == 2
            for t in range(-radius, radius+1):
                if t:
                    assert (w+t) % 2 or any((w+t) % (s*s) == 0 for s in (2,small,*witnesses))
    assert (sum(counts), counts.count(0)) == (126, 35)
    print("CRT classes, modulus, prime interval", len(classes), modulus, (8*modulus,24*modulus))
    print("prime steps, empty classes, max per class", sum(counts), counts.count(0), max(counts))

    # Test the moment-bucket exponents on both sides of K=Q.
    for lam in (Fraction(2,5), Fraction(1,2), Fraction(3,5), Fraction(13,20)):
        k = 1-lam
        exponent = sum(max(0,j*k-lam) for j in range(1,12))
        loss = max(0,2*lam-1)
        assert exponent == 66*k-11*lam+loss
        relative_power = 6 + (5-lam) + exponent - 78*k
        assert relative_power == -1+loss
        prime_main = 1-lam/2
        error = Fraction(1,2) + lam/4
        assert prime_main > error
    print("moment and prime-union exponent checks", 4)
    check_squarefree_cofactors()


def combine_classes(pairs):
    residue, modulus = 0, 1
    for value, next_modulus in pairs:
        residue, modulus = crt(residue, modulus, value, next_modulus)
    return residue, modulus


def cofactor_class(divisor, shift, prime):
    square = prime * prime
    return -shift * pow(divisor, -1, square) % square, square


def check_original_list():
    divisor = 30
    old = {-4: 17, 4: 19}
    locks = (3, 5)
    radius = 16
    shifts = [t for t in range(-radius, radius + 1, 4) if t]
    precovered = {t for t in shifts if any((divisor + t) % (q*q) == 0 for q in locks)}
    extra = [t for t in shifts if t not in old and t not in precovered]
    primes = (23, 29, 31, 37, 41)
    assert len(primes) == len(extra)
    old_class, old_modulus = combine_classes([cofactor_class(divisor,t,q) for t,q in old.items()])
    classes = set()
    for order in permutations(primes):
        pairs = [(old_class,old_modulus),(1,prod(locks)),(1,2)]
        pairs.extend(cofactor_class(divisor,t,q) for t,q in zip(extra,order))
        residue, modulus = combine_classes(pairs)
        assert gcd(residue,modulus) == 1 and residue % old_modulus == old_class
        assert residue not in classes
        classes.add(residue)
        for cofactor in (residue,residue+modulus):
            w = divisor*cofactor
            assert w % 4 == 2
            for t in range(-radius,radius+1):
                if t == 0 or (w+t) % 2:
                    continue
                assert any((w+t) % (q*q) == 0 for q in (2,*locks,*old.values(),*order))
    print("old shifts", sorted(old), "precovered shifts", sorted(precovered))
    print("additional matched shifts", extra, "distinct lifts", len(classes))


if __name__ == "__main__":
    main()
    check_original_list()
