"""Recompute the disjoint three-prime partner band using only the standard library.

Write y as three distinct increasing primes and measure their log exponents
in base S=N+2. The grid uses the largest partner exponent u in [.396,.406)
and its smallest exponent below .208. The center x=S-y has a unique least
prime marker with exponent in [.198,.19925). Each cell contributes the
published sieve kernel times a rational lower integral for y, normalized
by U_S=(N/4)*singular_series(S)/log(S)^2. The analytic distribution and
sieve estimates are inputs. Run with python3 -B scripts/check_disjoint_partner_band.py.
"""

from math import comb, factorial
from fractions import Fraction

SCALE = 10**6
DENOMINATOR = 10**24


def grid_certificate():
    total = 0
    cells = strips = 0
    for left in range(396_000, 406_000, 10):
        right = left + 10
        # Across this entire u-strip, s <= 1-u-s <= u. The millionth
        # margins absorb the fact that the three exponents sum to log_S(y).
        smallest_low = max(205_000, SCALE - 2 * left) + 1
        smallest_high = 208_000 - 1
        if smallest_low >= smallest_high:
            continue
        assert 2 * left + smallest_low > SCALE
        assert 2 * smallest_high + right < SCALE
        assert 199_250 < smallest_low < smallest_high < 208_000
        u_low, u_high = Fraction(left, SCALE), Fraction(right, SCALE)
        width = Fraction(smallest_high - smallest_low, SCALE)
        # 1/[u*s*(1-u-s)] >= 4/[u_high*(1-u_low)^2].
        partner_mass = 4 * (u_high - u_low) * width / (u_high * (1 - u_low) ** 2)

        first = left - 1
        second = min(
            SCALE - 2 * right,
            (2 * SCALE - 218_750 - right - first) // 5,
            (32 * (2 * SCALE - first) - 46 * right) // 146,
        ) - 1
        assert 2 * right + second < SCALE
        assert 218_750 + right + first + 5 * second < 2 * SCALE
        assert 46 * right + 32 * first + 146 * second < 64 * SCALE
        strip_cells = 0
        for marker_low in range(198_000, 199_250, 5):
            marker_high = marker_low + 5
            level = first - marker_high + second
            if level < 2 * marker_high + 1:
                break
            assert first < 3 * marker_low and level < 4 * marker_high
            # Lower bound for 2/d * log(d/h-1) * log(h/t), with t,h,d
            # rescaled from millionths and log(v) >= (v-1)/v for v>=1.
            sieve_kernel = (
                Fraction(2 * SCALE * (level - 2 * marker_high), level * (level - marker_high))
                * Fraction(marker_high - marker_low, marker_high)
            )
            contribution = DENOMINATOR * partner_mass * sieve_kernel
            total += contribution.numerator // contribution.denominator
            strip_cells += 1
        strips += bool(strip_cells)
        cells += strip_cells
    return total, cells, strips


def check_full_partner_table():
    # B's certified outward bounds for the original 318,499 marker cells.
    first_moment = Fraction(36_773_988_718_358_059, 10**22)
    third_moment = Fraction(2_485_375_903_482_539, 10**22)
    margin = Fraction(1, SCALE)
    ratios = []
    for edge in range(396_000, 406_000, 10):
        left, right = Fraction(edge, SCALE), Fraction(edge + 10, SCALE)
        low = max(Fraction(205, 1000), 1 - 2 * left) + margin
        high = (1 - right) / 2 - margin
        old_width = high - Fraction(1, 4)
        # This enlarged first-moment table includes the earlier band below .208.
        assert high > Fraction(208, 1000) and low < Fraction(1, 4) < high
        ratio = high * (1 - left - low) / (low * (1 - left - high))
        t = (ratio - 1) / (ratio + 1)
        assert 0 < t < 1
        log_lower = 2 * (t + t**3 / 3 + t**5 / 5)
        ratios.append(log_lower * (1 - left) / (4 * old_width))
    minimum = min(ratios)
    assert len(ratios) == 1000 and minimum > Fraction("1.86954")
    # The third-moment upper bound already allowed this entire union of shapes.
    lower = (minimum * first_moment - third_moment) / 2
    assert lower > Fraction(".00000331325")
    print(f"Full table: {len(ratios)} shape ratios, minimum > 1.86954; q > .00000331325")
    print("The earlier .0000032746954 lower bound is covered by this full table.")


def simplex_upper(arity, cutoff, degree=12):
    # For uniform v on the standard simplex, exponents are cutoff+width*v_i.
    # The unordered density is the integral of 1/product(exponents) divided by arity!.
    width = 1 - arity * cutoff
    scale = arity**arity
    max_deficit = 1 - scale * cutoff**(arity - 1) * (1 - (arity - 1) * cutoff)
    assert width > 0 and 0 < max_deficit < 1
    moments = []
    for j in range(degree + 1):
        coefficients = [comb(j, n) * cutoff**(j - n) * width**n * factorial(n)
                        for n in range(j + 1)]
        poly = [1]
        for _ in range(arity):
            expanded = [0] * (len(poly) + j)
            for i, value in enumerate(poly):
                for n, coefficient in enumerate(coefficients):
                    expanded[i + n] += value * coefficient
            poly = expanded
        # The normalized simplex moment of a monomial is
        # (arity-1)! * product(n_i!) / (arity-1+sum(n_i))!.
        moments.append(scale**j * sum(value * Fraction(factorial(arity - 1),
                                                        factorial(arity - 1 + i))
                                     for i, value in enumerate(poly)))
    deficits = [sum((-1)**j * comb(i, j) * moments[j] for j in range(i + 1))
                for i in range(degree + 1)]
    assert all(0 <= value <= max_deficit**i for i, value in enumerate(deficits))
    scale_mass = width**(arity - 1) * scale / (factorial(arity - 1) * factorial(arity))
    return scale_mass * (sum(deficits) + deficits[-1] * max_deficit / (1 - max_deficit))


def check_one_pass_cap():
    # E's three-capacity bound with spectral parameter 7/32 applies to one
    # linear lower sieve after marking a single prime divisor of the center.
    rho = Fraction(".198")
    level = (5 - Fraction(7, 32)) / 8
    assert level == Fraction(153, 256)
    kernel_cap = (level - 3 * rho)**2 / (2 * rho**3)
    triple = simplex_upper(3, Fraction(".205"))
    quadruple = simplex_upper(4, Fraction(".205"))
    assert triple < Fraction(".372717485997") and quadruple < Fraction(".010759239612")
    assert kernel_cap * (3 * triple + 4 * quadruple) < Fraction(".000999884")
    print("Single marked-prime lower-sieve guarantee, with all free axes: < .000999884")


def main():
    total, cells, strips = grid_certificate()
    assert (total, cells, strips) == (75_165_445_382_134_794, 117_612, 968)
    print(f"{strips} largest-factor strips, {cells:,} positive cells")
    print(f"Historical band lower sum: {total}/{DENOMINATOR}")
    check_full_partner_table()
    check_one_pass_cap()


if __name__ == "__main__":
    main()
