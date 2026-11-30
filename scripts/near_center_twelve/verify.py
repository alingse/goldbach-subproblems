"""Check the integer tables for the twelve specified endpoint pairs."""

from fractions import Fraction
from math import prod
from pathlib import Path

STEP = 14841476269620
HERE = Path(__file__).resolve().parent


def read_rows(filename):
    return [list(map(int, line.split())) for line in (HERE / filename).read_text().splitlines()]


def totient(n):
    remainder, result = n, n
    p = 2
    while p*p <= remainder:
        if remainder % p == 0:
            result -= result//p
            while remainder % p == 0:
                remainder //= p
        p += 1 if p == 2 else 2
    return result if remainder == 1 else result-result//remainder


def minimum_weight(t, lo, hi):
    return 2 * (lo.bit_length()-1) * ((t-hi+1).bit_length()-1) * Fraction(69,100)**2


def check_tables(audit, mixed, qualify):
    assert STEP == 2*prod([2,3,5,7,11,13,17,19,23,29,31,37])
    assert 2*(Fraction(1,3)+Fraction(1,81)) > Fraction(69,100)
    actual = {(j,e): row for j,e,*row in audit}
    readings = {(j,e): row for j,e,*row in mixed}
    denominator = {j: row for j,*row in qualify}
    keys = {(j,e) for j in range(1,13) for e in (0,1)}
    assert len(audit) == len(mixed) == 24 and actual.keys() == readings.keys() == keys
    assert len(qualify) == 12 and denominator.keys() == {j for j,_ in keys}
    weakest_center, weakest_full = [], []
    for j in range(1,13):
        n = STEP*j-262
        weight, amounts, negative, exact = 0, [], [], []
        for e in (0,1):
            t,lo,hi,z,w4,w3,q,true,cost,s4,a4,b4,m4,s3,a3,b3,m3 = actual[j,e]
            assert t == n+2*e and lo == (2045*t+4095)//4096 and hi == (16361*t+32767)//32768
            assert (z-1)**2 < t//2 <= z**2 and (w4-1)**4 < t <= w4**4
            assert (w3-1)**3 < t <= w3**3
            assert lo*1024 >= 511*t and 2*hi <= t+1
            assert readings[j,e] == [s4,s3,a4,a3,b4,b3]
            assert s4+q == a4+b4+m4 and s3+q == a3+b3+m3
            negative.append(a4+b4-s4)
            certified = a3+b3-s3-cost
            assert a4+b4-s4 < 0 < certified <= true <= q
            amounts.append(certified)
            exact.append(true)
            weight += certified*minimum_weight(t,lo,hi)
        t,left,end,count = denominator[j]
        assert n == t and left == (t+2)//3 and end == (403*t+1199)//1200
        phi = totient(t)
        qualification = 400*minimum_weight(t,left,end)*count*phi/t**2
        assert qualification > 1
        threshold = weight*90000/(2*n)
        assert threshold > 1
        weakest_center.append((threshold,j))
        weakest_full.append((qualification,j))
        print(j,n,*amounts,*negative,*exact,"joint",float(threshold),"old",float(qualification))
    print("weakest joint and full lower",min(weakest_center),min(weakest_full))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that all table checks execute.")
    check_tables(read_rows("center.txt"), read_rows("margins.txt"), read_rows("qualification.txt"))
