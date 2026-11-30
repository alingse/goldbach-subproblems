"""Rational budgets for the original 100 equal-mass cells.

H supplied the price, joint count and equal-weight product bounds. The
price-weighted product and the fixed-cell bounds use the same cells.
"""
from fractions import Fraction as Q


def weight(x):
    y = 1 - 2*x
    return (4*y**4 - y**2) / 3


def primitive(x):
    y = 1 - 2*x
    return (y**3 / 3 - 4*y**5 / 5) / 6


def cell_price_lower_bounds(offset=Q(0)):
    left, right = Q(1, 800), Q(1, 4)
    step = (primitive(right) - primitive(left)) / 100
    assert 100*step == Q(18273675405997, 230400000000000)
    prices = []
    for i in range(100):
        target = primitive(left) + (i + offset)*step
        lo, hi = left, right
        for _ in range(42):
            mid = (lo + hi) / 2
            if primitive(mid) <= target:
                lo = mid
            else:
                hi = mid
        assert primitive(lo) <= target <= primitive(hi)
        # f decreases on the whole interval, so this undercharges each cell.
        prices.append(1 / weight(lo))
    assert prices == sorted(prices)
    return prices, step


def capacity(prices, budget):
    """The first cells maximize total mass bought at these monotone lower prices."""
    for paid, price in enumerate(prices):
        if budget < price:
            return paid + budget / price
        budget -= price
    return Q(len(prices))


def verify():
    prices, cell_mass = cell_price_lower_bounds()
    k = Q(".15771") / Q(".98")
    twin_lower = Q(".66016")
    for label, inverse_h, max_union, product_lower, weighted_lower in [
        ("all W", 2 / twin_lower, Q("52.429"), Q(".0139656"), Q(".0204471")),
        ("W=2, N=8 mod 210", Q(31, 16) / twin_lower, Q("51.198"), Q(".0142604"), Q(".0206174")),
    ]:
        budget = Q(".970") * inverse_h / (400*cell_mass)
        union = capacity(prices, budget / (k - Q(".025")))
        deficiency = capacity(prices, budget / k)
        product = k*k*(1 - deficiency / 100)
        assert union < max_union and product > product_lower
        # With s_i = min(1, t_Ni + t_Si), the price budget is
        # sum(price_i * s_i) <= budget/k. Normalizing prices to sum to one
        # maximizes the guaranteed product floor under this pooled constraint:
        # s_i = budget/(k*sum(prices)) makes every normalized weight give
        # the same value in the relaxed linear optimization.
        weighted = k*k - k*budget/sum(prices)
        assert weighted > weighted_lower
        print(f"{label}: price-weighted product > {weighted_lower} ({float(weighted):.9f})")
        print(f"{label}: union < {max_union}, common >= {100-int(max_union)}, "
              f"normalized mean product > {product_lower} ({float(product):.9f})")

    # A failed joint lower bound R(N) + R(N+W) < Y/denominator forces
    # every single cell deficit. Both complete singular series exceed
    # .66016*g/phi(g). The common physical mass is N*cell_mass per series.
    for denominator, deficit_lower, product_lower, mean_lower in [
        (400000, Q(".15629"), Q(".0251526"), Q(".0258905")),
        (90000, Q(".14034"), Q(".0225853"), Q(".0258648")),
    ]:
        total_loss = Q(".970") / (denominator * cell_mass * twin_lower)
        assert k - total_loss > deficit_lower
        assert k*(k-total_loss) > product_lower
        assert k*(k-total_loss/100) > mean_lower
        print(f"R sum < Y/{denominator}: every cell z < -{float(deficit_lower)}, "
              f"every product > {float(product_lower)}, mean > {float(mean_lower)}")

    # F's whole rough-pool estimate supplies this larger per-cell offset.
    narrow_left, narrow_right = Q(1, 1024), Q(1, 800)
    quartic_mean = ((primitive(narrow_right) - primitive(narrow_left)) /
                    (narrow_right - narrow_left))
    whole_pool_k = Q(".46736833") / quartic_mean
    required = whole_pool_k - Q(".025")
    # On the first s units of f-mass of a cell the two-order prime-pair
    # upper sieve pays at most 8*s in normalized weighted mass. A passing
    # cell therefore needs at least half its threshold past this prefix.
    half_mass_prices, _ = cell_price_lower_bounds(required / 16)
    passing_prices = [(start + inside)/2 for start, inside in
                      zip(prices, half_mass_prices)]
    for label, inverse_h, union_cap, weighted_floor in [
        ("all W", 2 / twin_lower, Q("19.56254"), Q(".2065362")),
        ("W=2, N=8 mod 210", Q(31, 16) / twin_lower, Q("18.999474"), Q(".2070515")),
    ]:
        budget = inverse_h / (400*cell_mass)
        union = capacity(passing_prices, budget / required)
        weighted = whole_pool_k**2 - whole_pool_k*budget/sum(prices)
        assert union < union_cap and weighted > weighted_floor
        print(f"{label}, whole pool: common cells >= {100-int(union_cap)}, "
              f"price-weighted product > {float(weighted_floor)}")
    # The farthest original cell has the lowest maximal quartic weight.
    # For a failed /400000 joint gate, its two normalized prime masses
    # together cost at most the entire ordinary parent budget.
    last_loss = 1 / (400000*cell_mass*twin_lower*prices[-1])
    assert whole_pool_k - last_loss > Q(".4720560")
    print("R sum < Y/400000, whole pool: last-cell z < -.4720560")


if __name__ == "__main__":
    verify()
