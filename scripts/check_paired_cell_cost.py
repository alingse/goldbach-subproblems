"""B's two independent integer row counts and J's paired cell diagnostics."""
from bisect import bisect_left, bisect_right
from fractions import Fraction as F
from math import ceil

from check_square_residue_certificates import smallest_factors
from check_upper_gate_union import ceil_root, twin_constant_bounds, units


CELLS = 16
CENTER = F(".651411")
CAP = F(".77300119") - CENTER
GATE = F(".01478008")


def cell(n,x):
    return min(CELLS-1,(4*x-n)*CELLS//n)


def factorize(n,least):
    while n > 1:
        p = least[n]
        yield p
        n //= p


def forward(n, least, target=None):
    s = n+2 if target is None else target
    y_min = ceil_root(s**41, 200)
    x_min = ceil_root(s**99, 500)
    semi, q, p = ([0]*CELLS for _ in range(3))
    lower = 0
    for x in range(((n+3)//4)|1,n//2+1,2):
        y = s-x
        lower += int(least[x] == x and least[n-x] == n-x)
        if least[y] < y_min:
            continue
        j = cell(n,x)
        if least[x] == x:
            p[j] += int(least[y] == y)
            a = least[y]
            b = y//a
            semi[j] += int(a < b and least[b] == b)
        elif least[x] >= x_min:
            f = list(factorize(y,least))
            q[j] += int(len(f) in (3,4) and len(set(f)) == len(f))
    return semi,q,p,lower


def by_products(n, least, primes, target=None):
    s = n+2 if target is None else target
    xmax, xmin = n//2, ceil(F(n,4))
    y_min = ceil_root(s**41, 200)
    x_min = ceil_root(s**99, 500)
    semi, q, p = ([0]*CELLS for _ in range(3))

    def visit(remaining, current, first, dest, prime):
        if remaining == 1:
            lo = max(first,bisect_left(primes,ceil(F(s-xmax,current))))
            hi = bisect_right(primes,(s-xmin)//current)
            for last in primes[lo:hi]:
                x = s-last*current
                passes = least[x] == x if prime else x_min <= least[x] < x
                if passes:
                    dest[cell(n,x)] += 1
            return
        for j in range(first,len(primes)):
            value = primes[j]
            if value**remaining*current > s-xmin:
                break
            visit(remaining-1,current*value,j+1,dest,prime)

    for count, dest, isprime in [(1,p,True),(2,semi,True),(3,q,False),(4,q,False)]:
        visit(count,1,bisect_left(primes,y_min),dest,isprime)
    return semi,q,p


def densities(n, t, sieve, primes, twin):
    semiprimes, composite, pairs, lower = forward(n, sieve, t)
    assert (semiprimes, composite, pairs) == by_products(n, sieve, primes, t)
    g, scale = units(n, t, sieve, twin)
    values = [sorted((CELLS * (s-q) / bound - CENTER for bound in scale))
              for s, q in zip(semiprimes, composite)]
    if n == t:
        # Each logarithm exceeds 2. One central diagonal can coincide with its reverse.
        assert 4 * (2 * lower - 1) > n * g / 400
    return [sorted(max(F(0), pair[side]) for pair in values) for side in (0, 1)]


def reverse_mean(left, right):
    return sum(x*y for x,y in zip(left, reversed(right))) / CELLS


def check():
    epsilon = F(2, 90000) / F(".66016")
    assert CAP * (CAP-epsilon) > GATE and CAP > 3600 * epsilon
    targets = range(120002, 120002+64*12, 12)
    sieve = smallest_factors(targets[-1]+2)
    primes = [p for p in range(2, len(sieve)) if sieve[p] == p]
    twin = twin_constant_bounds()
    largest_capped = (F(0), 0)
    for n in targets:
        left = densities(n, n, sieve, primes, twin)
        right = densities(n, n+2, sieve, primes, twin)
        plain = [reverse_mean(x,y) for x,y in zip(left,right)]
        capped = [reverse_mean([min(CAP,z) for z in x], [min(CAP,z) for z in y])
                  for x,y in zip(left,right)]
        assert plain[0] > GATE and capped[1] < GATE
        largest_capped = max(largest_capped, (capped[1], n))
        if n == 120074:
            assert F(".03468239") < plain[0] <= plain[1] < F(".03468540")
            assert F(".00697442") < capped[0] <= capped[1] < F(".00697458")
            m = CELLS
            a, b = left[0], right[0]
            exact_covariance = sum((a[j]-a[i])*(b[m-1-i]-b[m-1-j])
                                   for i in range(m) for j in range(i+1,m)) / m**2
            assert exact_covariance == sum(a)*sum(b)/m**2 - reverse_mean(a,b)
            r = 4
            gaps = [max(0, sides[0][m-r] - sides[1][r-1]) for sides in (left, right)]
            assert F(r*r, m*m)*gaps[0]*gaps[1] > F(".01216601")
            print("N=120074 ordinary and capped intervals (display only):",
                  *(tuple(float(v) for v in pair) for pair in (plain, capped)))
    assert largest_capped[1] == 120410 and largest_capped[0] < F(".01435264")
    print("Upper bounds below gate: ordinary 0/64; capped 64/64; low starts 0/64.")
    print("Largest capped upper bound (display only):", float(largest_capped[0]),
          "at N =", largest_capped[1])


if __name__ == "__main__":
    check()
