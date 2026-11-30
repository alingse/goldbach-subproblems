"""Compare G's original two-count bounds at N=10^12+2j, 0<=j<15.

Use segmented sieves over the complete first-coordinate band. Bit masks
mark primes and surviving composites in each of four strips and five
residues. Bits belonging to different rows never interact.
"""

from math import gcd, isqrt

from check_common_half_shift import primes_through
from check_opposite_divisor_witnesses import prime_segment
from check_rough_selected_starts import band


BASE = 10**12
STEPS = (2, 6, 10)
OFFSETS = sorted({2*j+w for j in range(15) for w in (0, *STEPS)})


def first_enabled(p, left, stop):
    """First x in [left,stop) with p <= x^(33/100), or stop."""
    power = p**100
    while left < stop:
        mid = (left+stop)//2
        if mid**33 >= power:
            stop = mid
        else:
            left = mid+1
    return left


def sieve_counts():
    left, stop = band(BASE)
    # log(2)>0.69 and log(4/3)>1/4 imply log(x)>20 and log(T-x)>27.
    assert left >= 2**29 and 3*(BASE-stop) >= 4*2**39
    edges = [left + (stop-left)*i//4 for i in range(5)]
    assert (stop-left) % 4 == 0 and all(x % 5 == 0 for x in edges)
    # All later starts shift these edges by one. Only multiples of five
    # change membership, and all such rows were removed by both sieves.
    assert all(band(BASE+k) == (left+1, stop+1) for k in OFFSETS if k)
    primes = primes_through(isqrt(BASE+max(OFFSETS)))
    small = [p for p in primes_through(709) if p**80 <= (BASE+2)**19]
    assert small[-1] == 701 and 709**80 > (BASE+max(OFFSETS))**19
    extra = [(p, first_enabled(p, left, stop)) for p in primes
             if 701 < p <= 1010 and p**100 <= (stop-1)**33]
    assert 1010**100 > (stop-1)**33
    low_primes = primes_through(isqrt(stop))
    # Store PP and both composite-composite counts before taking a
    # positive part. The same target may serve more than one start.
    cells = {k: [[0, 0, 0] for _ in range(20)] for k in OFFSETS}
    for strip, (start, end) in enumerate(zip(edges, edges[1:])):
        block = 2**21
        for a in range(start, end, block):
            b = min(a+block, end)
            lp = prime_segment(a, b-1, low_primes)
            lr = prime_segment(a, b-1, small)
            deep = lr.copy()
            for p, threshold in extra:
                first = ((max(a, threshold)+p-1)//p)*p
                if first < b:
                    deep[first-a::p] = bytes(1+(b-1-first)//p)
            hi = BASE+OFFSETS[-1]-a
            lo = BASE-b+1
            hp = prime_segment(lo, hi, primes)[::-1]
            hr = prime_segment(lo, hi, small)[::-1]
            for i in range(5):
                cell = 5*strip+(a+i) % 5
                lprime = int.from_bytes(lp[i::5], 'little')
                lshallow = int.from_bytes(lr[i::5], 'little') ^ lprime
                ldeep = int.from_bytes(deep[i::5], 'little') ^ lprime
                size = (b-a-i+4)//5
                for k in OFFSETS:
                    j = OFFSETS[-1]-k+i
                    rprime = int.from_bytes(hp[j:j+b-a-i:5], 'little')
                    rcomp = int.from_bytes(hr[j:j+b-a-i:5], 'little') ^ rprime
                    sums = cells[k][cell]
                    sums[0] += (lprime & rprime).to_bytes(size, 'little').count(1)
                    sums[1] += (lshallow & rcomp).to_bytes(size, 'little').count(1)
                    sums[2] += (ldeep & rcomp).to_bytes(size, 'little').count(1)
    return cells


def main():
    cells = sieve_counts()
    print('N W PP shallow_floor deep_floor other_multiple_of_five_floor')
    for j in range(15):
        n = BASE + 2*j
        for w in STEPS:
            rows = cells[2*j] + cells[2*j+w]
            count = sum(p for p, _, _ in rows)
            shallow = sum(max(0, p-c) for p, c, _ in rows)
            deep = sum(max(0, p-c) for p, _, c in rows)
            assert 0 <= shallow <= deep <= count
            special = sum(max(0, p-c) for k, other in ((2*j, n+w), (2*j+w, n))
                          for p, _, c in cells[k][other % 5::5])
            print(n, w, count, shallow, deep, special)
            # Each ordered pair of coordinates contributes twice; the
            # two logs exceed 20 and 27 on the whole physical band.
            g = gcd(n, w)
            phi = sum(gcd(i, g) == 1 for i in range(1, g+1))
            assert 1080*deep*400000*phi*100 > 1379*n*g
            if w == 6 and n % 6 == 2:
                assert 1080*special*400000*phi > n*g


if __name__ == '__main__':
    main()
