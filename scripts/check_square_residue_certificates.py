"""Integer prime certificates, square differences in an AP, and a finite selector."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import isqrt, prod


def smallest_factors(limit):
    table = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if table[p] == p:
            for n in range(p * p, limit + 1, p):
                if table[n] == n:
                    table[n] = p
    return table


def factors(n, table):
    result = []
    while n > 1:
        p = table[n]
        result.append(p)
        n //= p
    return tuple(result)


def compare_certificate(t, table, primes, c_upper):
    # Units of (693/1000)^2. Every ordered pair is counted once.
    units = sum((p.bit_length()-1)*((t-p).bit_length()-1) for p in primes
                if p < t and table[t-p] == t-p and t-p >= 2)
    singular_upper = 2*c_upper*prod(Fraction(p-1, p-2) for p in set(factors(t, table)) if p > 2)
    return Fraction(693, 1000)**2 * units / (t*singular_upper)


def check_energy():
    count = 0
    for stride in (1, 3, 7):
        mod = 2*stride
        for radius in (1, 4):
            indices = [20 + stride*j for j in range(5)]
            for choices in product((None, -radius, 0, radius), repeat=len(indices)):
                selected = [(m, 2*m*m+u) for m, u in zip(indices, choices) if u is not None]
                values = [t for _, t in selected]
                assert len(set(values)) == len(values)
                sums = Counter(t+s for t in values for s in values)
                differences = Counter(t-s for t in values for s in values)
                assert sum(v*v for v in sums.values()) == sum(v*v for v in differences.values())
                for d, actual in differences.items():
                    if d == 0:
                        assert actual == len(selected)
                        continue
                    possible = [n for n in range(d-2*radius, d+2*radius+1)
                                if n != 0 and n % mod == 0]
                    assert len(possible) <= 1 + 2*radius//stride
                    # For 2(i-j)(i+j)=n, the sign and |i-j| fix the pair.
                    bound = 0
                    for n in possible:
                        target = abs(n)//2
                        bound += sum(1 if r*r == target else 2
                                     for r in range(1, isqrt(target)+1) if target % r == 0)
                    assert actual <= bound
                count += 1
    return count


def check_local_triples():
    checked = 0
    for base, stride, offset, radius in ((61, 1, 0, 3), (90, 2, 1, 4), (500, 5, 2, 8)):
        coordinates = [offset + j*stride for j in range(4)]
        length = coordinates[-1]+1
        for perturbations in product((None, -radius, 0, radius), repeat=len(coordinates)):
            points = [(j, 2*(base+j)**2+u) for j, u in zip(coordinates, perturbations)
                      if u is not None]
            sums = defaultdict(lambda: defaultdict(Counter))
            for triple in product(points, repeat=3):
                a = sum(j for j, _ in triple)
                b = sum(j*j for j, _ in triple)
                t = sum(value for _, value in triple)
                assert (b-2*offset*a+3*offset**2) % stride**2 == 0
                left, middle, right = [j for j, _ in triple]
                x, y = left-middle, middle-right
                assert 3*b-a*a == 2*(x*x+x*y+y*y)
                sums[t][a][b] += 1
            for by_a in sums.values():
                assert len(by_a) <= 1 + (6*length**2+6*radius)//(4*base*stride)
                for by_b in by_a.values():
                    assert len(by_b) <= 1 + 3*radius//stride**2
                    for b, ways in by_b.items():
                        if b == 0:
                            assert ways == 1
            checked += 1
    return checked


def run_description(program, k, steps):
    """A binary single-tape machine. A blank separates input k from the data tail."""
    header = program.find("0")
    if header < 0 or 2*header + 1 > len(program):
        return None
    description = program[header+1:2*header+1]
    data = program[2*header+1:]
    states = description.find("0")
    if states < 1:
        return None
    width = states.bit_length()
    table = description[states+1:]
    if len(table) != 3*states*(4+width):
        return None
    transitions = []
    for pos in range(0, len(table), width+4):
        entry = table[pos:pos+width+4]
        symbol, move, dest = int(entry[:2], 2), int(entry[2:4], 2), int(entry[4:], 2)
        if symbol > 2 or move > 2 or dest > states:
            return None
        transitions.append((symbol, move-1, dest))
    tape = {i: int(c) for i, c in enumerate(format(k, "b") + "2" + data)}
    head, state = 0, 0
    for _ in range(steps):
        symbol, direction, state = transitions[3*state + tape.get(head, 2)]
        tape[head] = symbol
        head += direction
        if state == states:
            bits = [tape.get(head+i, 2) for i in range(k+1)]
            if bits[0] != 1 or 2 in bits or tape.get(head+k+1, 2) != 2:
                return None
            return int("".join(map(str, bits)), 2)
    return None


def selected_index(k):
    cap = 9*k//16
    used = set()
    for length in range(cap+1):
        for digits in product("01", repeat=length):
            value = run_description("".join(digits), k, 1 << (32*k))
            if value is not None:
                used.add(value)
    y = 1 << k
    b = 6 << ((k+5)//6)
    first = y + (1-y) % b
    return next((m for m in range(first, 2*y, b) if m not in used), None)


def test_machine():
    # Copy the data tail to the output by moving the head past the input k.
    rules = "00100" + "01100" + "10101"
    description = "10" + rules
    header = "1"*len(description) + "0" + description
    for k, data in ((1, "10"), (2, "101"), (5, "100011")):
        assert run_description(header+data, k, 30) == int(data, 2)
        assert run_description(header+data, k, 1) is None
    assert run_description(header+"10", 4, 30) is None


def self_check():
    assert Fraction(2, 3)*Fraction(79,80)**2 > Fraction(5,8)*Fraction(100,99)
    assert Fraction(693*100,694*101) > Fraction(79,80)
    assert Fraction(5,7)-Fraction(2,3) == Fraction(1,21)
    configurations = check_energy()
    triples = check_local_triples()
    test_machine()
    chosen = [selected_index(k) for k in (7, 10, 12)]
    assert all(m is not None and m % 6 == 1 for m in chosen)
    cases = [(m, t) for m in (49, 61, 73, 85, 97)
             for t in range(2*m*m-2, 2*m*m+7, 2)]
    table = smallest_factors(max(t for _, t in cases))
    primes = [p for p in range(2, len(table)) if table[p] == p]
    c_upper = prod(1-Fraction(1, (p-1)**2) for p in primes if 2 < p <= 100)
    ratios = [compare_certificate(t, table, primes, c_upper) for _, t in cases]
    print(f"shift_configurations={configurations} local_triple_configurations={triples} "
          f"tested_prime_targets={len(ratios)} "
          f"passed_rational_certificates={sum(r >= Fraction(5,8) for r in ratios)}")
    print(f"sample_ratio_min={float(min(ratios)):.6f} "
          f"sample_ratio_max={float(max(ratios)):.6f} finite_selector_indices={chosen}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--index-dyadic", type=int, help="evaluate the finite definition at exponent k")
    options = parser.parse_args()
    if options.index_dyadic is None:
        self_check()
    elif options.index_dyadic < 1:
        parser.error("k must be positive")
    else:
        print(selected_index(options.index_dyadic))
