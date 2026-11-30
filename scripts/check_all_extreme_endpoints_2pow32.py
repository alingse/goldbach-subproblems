"""Certify the exterior weights and /400 qualification in [2^32, 2^32 + 2^18].

Run python3 -B scripts/check_all_extreme_endpoints_2pow32.py from the repository.
Requires C++17, GMP and pkg-config. Optional --rows writes one line per endpoint.
"""

from argparse import ArgumentParser
from array import array
from fractions import Fraction
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory

from check_quartic_row_cost import quartic
from check_semiprime_prime_reuse import primes_through

X = 1 << 32
END = X + (1 << 18)
TOP = END + 6
ROWS = (TOP - X) // 2 + 1
EXTREME = (X // 1024 + 4096, X // 800 - 4096)
QUALIFY = (X // 8, X // 8 + (1 << 25))
THETA_UNIT = 10**9


def odd_segment(start, count, primes):
    # Byte i is 1 precisely when start+2*i survives.
    assert start % 2 and start > 2
    end = start + 2 * (count - 1)
    alive = bytearray(b"\x01") * count
    for p in primes:
        if p*p > end:
            break
        first = max(p*p, (start + p - 1) // p * p)
        if first % 2 == 0:
            first += p
        index = (first - start) // 2
        if index < count:
            alive[index::p] = bytes((count - index - 1) // p + 1)
    return alive

def log_lower(n):
    # Truncated atanh expansions for log 2 and log(n/2^exponent) have positive tails.
    def series(t):
        return 2 * sum(t**(2*i + 1) / (2*i + 1) for i in range(14))

    exponent = n.bit_length() - 1
    base = 1 << exponent
    bound = exponent * series(Fraction(1, 3)) + series(Fraction(n-base, n+base))
    scale = 10**12
    return Fraction(int(bound * scale), scale)


def pair_counts(interval, strip, helper, primes):
    start, stop = interval
    counts = [0] * ROWS
    for left in range(start | 1, stop, 2 * strip):
        size = min(strip, (stop - left + 1) // 2)
        last = left + 2 * (size - 1)
        low = odd_segment(left, size, primes)
        high = odd_segment(X - last, size + ROWS - 1, primes)
        # The lowest possible sum in this strip is X-2(size-1).
        proc = run([helper, str(size), str(len(high)), str(size - 1), str(ROWS)],
                   input=low + high, capture_output=True, check=True)
        coeffs = array("I")
        coeffs.frombytes(proc.stdout)
        assert coeffs.itemsize == 4 and len(coeffs) == ROWS
        counts = [a + b for a, b in zip(counts, coeffs)]
    return counts


def ordinary_unit(interval):
    start, stop = interval
    return int(THETA_UNIT * 2 * log_lower(start) * log_lower(X - stop))


def phi_values(primes):
    values = list(range(X, TOP + 1, 2))
    phi = values.copy()
    for p in [2] + primes:
        first = (-X // 2) % p if p != 2 else 0
        step = p if p != 2 else 1
        for i in range(first, ROWS, step):
            phi[i] -= phi[i] // p
            while values[i] % p == 0:
                values[i] //= p
    for i, rest in enumerate(values):
        if rest > 1:
            phi[i] -= phi[i] // rest
    return phi


def decimal_floor(value, places=9):
    integer = value.numerator * 10**places // value.denominator
    return f"{integer // 10**places}.{integer % 10**places:0{places}d}"


def direct(interval, target, primes):
    # This count does not use the convolution or its index arithmetic.
    left = interval[0] | 1
    length = (interval[1] - left + 1) // 2
    last = left + 2 * (length - 1)
    low = odd_segment(left, length, primes)
    high = odd_segment(target - last, length, primes)
    high.reverse()
    flags = (int.from_bytes(low, "little") & int.from_bytes(high, "little")).to_bytes(length, "little")
    return flags.count(1)


def count_digest(counts):
    return sha256(b"".join(n.to_bytes(4, "little") for n in counts)).hexdigest()


def trial_phi(n):
    result = n
    rest = n
    divisor = 2
    while divisor * divisor <= rest:
        if rest % divisor == 0:
            result -= result // divisor
            while rest % divisor == 0:
                rest //= divisor
        divisor += 1 if divisor == 2 else 2
    return result - result // rest if rest > 1 else result


def solve(strip, rows_file):
    assert 6**12 <= X and 8**12 > END
    assert TOP <= 1024 * EXTREME[0] and 800 * EXTREME[1] < X
    assert EXTREME[1] < QUALIFY[0] and 2 * QUALIFY[1] < X
    primes = primes_through(isqrt(TOP))[1:]  # odd primes only
    with TemporaryDirectory() as temp:
        helper = Path(temp) / "prime_digit_product"
        flags = check_output(["pkg-config", "--cflags", "--libs", "gmp"], text=True).split()
        run(["c++", "-O3", "-std=c++17", "-Wall", "-Wextra", "-Werror",
             Path(__file__).resolve().with_name("prime_digit_product.cpp"), *flags, "-o", helper], check=True)
        ext = pair_counts(EXTREME, strip, helper, primes)
        qual = pair_counts(QUALIFY, strip, helper, primes)
    phi = phi_values(primes)
    ordinary = ordinary_unit(EXTREME)
    quart = int(ordinary * quartic(Fraction(EXTREME[1], X)))
    qualify = ordinary_unit(QUALIFY)
    print("ranges", EXTREME, QUALIFY, "endpoints", ROWS)
    print("lower pair units / 10^9", ordinary, quart, qualify)
    digests = count_digest(ext), count_digest(qual)
    assert digests == ("875c1ad645d4d72055fb6a0ed52a7f2658c9c7a04f1290d404a9da38533d7128",
                       "4dbd38b4908ab7aff44fcce382803b4571ebcc60beaebf27a4fc5603f41c7364")
    print("counts SHA-256", *digests)
    if rows_file:
        with rows_file.open("w") as out:
            out.write("T\textreme_pairs\tordinary_LB_x1e9\tquartic_LB_x1e9\tqualification_pairs\tqualification_LB_x1e9\tphi\n")
            for i in range(ROWS):
                print(X + 2*i, ext[i], ordinary*ext[i], quart*ext[i],
                      qual[i], qualify*qual[i], phi[i], sep="\t", file=out)
    min_count_idx = min(range(ROWS), key=ext.__getitem__)
    print("min single exterior", X + 2*min_count_idx, ext[min_count_idx],
          decimal_floor(Fraction(ordinary * ext[min_count_idx], THETA_UNIT)),
          decimal_floor(Fraction(quart * ext[min_count_idx], THETA_UNIT)))
    checks = {X, X + 2*min_count_idx, X + (1 << 17), TOP}
    for step in (2, 6):
        best = None
        for i, n in enumerate(range(X, END + 1, 2)):
            rows = ext[i] + ext[i + step//2]
            g = gcd(n, step)
            local_factor = {2: 2, 6: 3}[g]
            ratio = Fraction(90_000 * rows, n * local_factor)
            if best is None or ratio < best[0]:
                best = (ratio, n, ext[i], ext[i + step//2])
        ratio, n, c0, c1 = best
        ordinary_ratio = ratio * Fraction(ordinary, THETA_UNIT)
        quart_ratio = ratio * Fraction(quart, THETA_UNIT)
        assert quart_ratio > 1
        print("pair", step, n, gcd(n, step), c0, c1, decimal_floor(ordinary_ratio), decimal_floor(quart_ratio))
        checks.update((n, n + step))
    min_q = min(range(ROWS), key=lambda i: Fraction(qual[i] * phi[i], (X + 2*i)**2))
    t = X + 2*min_q
    relative = Fraction(400 * qualify * qual[min_q] * phi[min_q], THETA_UNIT * t*t)
    assert relative > 1
    print("qualification", t, qual[min_q], phi[min_q], decimal_floor(relative),
          "minimum qualification count", min(qual))
    for target in sorted(checks):
        assert ext[(target - X)//2] == direct(EXTREME, target, primes)
    for target in sorted({X, t, TOP}):
        assert qual[(target - X)//2] == direct(QUALIFY, target, primes)
        assert phi[(target - X)//2] == trial_phi(target)
    print("direct reflected scans", len(checks), "exterior and 3 qualification endpoints")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--strip", type=int, default=1 << 19,
                        help="number of odd coordinates per exact multiplication")
    parser.add_argument("--rows", type=Path, help="write every endpoint and exact weight lower bound as TSV")
    args = parser.parse_args()
    if not 1 <= args.strip <= 1 << 24:
        parser.error("strip must be in [1, 2^24]")
    solve(args.strip, args.rows)
