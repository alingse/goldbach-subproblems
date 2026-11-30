# /// script
# requires-python = ">=3.10"
# dependencies = ["networkx==3.4.2"]
# ///
"""Reproduce D's finite certificate: uv run --script scripts/check_upper_two_moduli.py."""
from collections import Counter
from decimal import Context, Decimal
from fractions import Fraction
from math import isqrt

import networkx as nx


MODULI = (97, 101)


def survivors(lo, hi, trial):
    """Integers in the closed interval left after trial division up to trial."""
    flags = bytearray(b"\x01") * (hi - lo + 1)
    for d in range(2, min(trial, isqrt(hi)) + 1):
        # Composite divisors just repeat deletions already made by prime divisors.
        first = max(d * d, ((lo + d - 1) // d) * d)
        if first <= hi:
            flags[first - lo::d] = bytes(1 + (hi - first) // d)
    return {lo + i for i, flag in enumerate(flags) if flag}


def margins(points):
    counts = []
    for modulus in MODULI:
        residues = Counter(x % modulus for x in points)
        counts.append([residues[r] for r in range(modulus)])
    return counts


def sharp_floor(positions, known_primes, observations):
    """Minimize overlap with the known axis over all labels with the given margins."""
    rows, columns = observations
    demand = [-v for v in rows] + columns
    capacities = Counter((x % len(rows), len(rows) + x % len(columns),
                          int(x in known_primes)) for x in positions)
    graph = nx.MultiDiGraph()
    graph.add_nodes_from((i, {"demand": d}) for i, d in enumerate(demand))
    for (a, b, cost), capacity in capacities.items():
        graph.add_edge(a, b, key=cost, capacity=capacity, weight=cost)
    optimum, flow = nx.network_simplex(graph)

    # Verify the integral solution and a dual lower bound independently.
    balances = [0] * len(demand)
    residual = []
    primal = 0
    for (a, b, cost), capacity in capacities.items():
        used = flow[a][b][cost]
        assert isinstance(used, int) and 0 <= used <= capacity
        balances[a] -= used
        balances[b] += used
        primal += used * cost
        if used < capacity:
            residual.append((a, b, cost))
        if used:
            residual.append((b, a, -cost))
    assert balances == demand
    potential = [0] * len(demand)
    for _ in demand:
        changed = False
        for a, b, cost in residual:
            if potential[b] > potential[a] + cost:
                potential[b] = potential[a] + cost
                changed = True
        if not changed:
            break
    assert all(cost + potential[a] - potential[b] >= 0 for a, b, cost in residual)
    dual = sum(p * d for p, d in zip(potential, demand))
    dual += sum(cap * min(0, cost + potential[a] - potential[b])
                for (a, b, cost), cap in capacities.items())
    assert dual == primal == optimum
    return optimum


def main():
    n, t = 67108868, 67108870
    lo, hi = (n + 1023) // 1024, (n + 799) // 800 - 1
    assert (lo, hi) == (65537, 83886) and 2 * hi < t
    low = survivors(lo, hi, isqrt(hi))
    high = {t - y for y in survivors(t - hi, t - lo, isqrt(t - lo))}
    base = len(low) * len(high)
    singles = [sum(a * b for a, b in zip(row, col))
               for row, col in zip(margins(low), margins(high))]
    assert (base, singles) == (1653751, [16915, 16413])
    print("Base population and single-event counts:", base, *singles)
    print("Trial limit | unknown low, shared low, unknown high, shared high")
    expected = {13: [0, 13, 0, 16], 97: [8, 147, 0, 137], 211: [113, 168, 2, 162]}
    best = 0
    for trial, expected_floors in expected.items():
        low_rough = survivors(lo, hi, trial)
        high_rough = {t - y for y in survivors(t - hi, t - lo, trial)}
        shared = low_rough & high_rough
        floors = []
        for unknown, known, rough in ((low, high, low_rough), (high, low, high_rough)):
            for positions in (rough, shared):
                observations = margins(unknown & positions)
                floors.append(sharp_floor(positions, known, observations))
        assert floors == expected_floors
        best = max(best, *floors)
        print(trial, *floors)

    # Only the calibration reads the two true labels at matching positions.
    actual = len(low & high)
    assert best == actual == 168
    context = Context(prec=40)
    def lower_log(x):
        # Decimal.ln rounds correctly; its predecessor gives a strict lower bound.
        return Fraction(context.next_minus(context.ln(Decimal(x))))

    per_pair = lower_log(lo) * lower_log(t - hi)
    two_orders = 2 * best * per_pair
    gate = Fraction(2 * n, 90000)  # W=2, gcd(N,W)/phi(gcd(N,W))=2.
    factor = two_orders / gate
    assert two_orders > 67151 and factor > Fraction(450284, 10000)
    assert 2 * 4 * per_pair > gate
    print("Calibration, certified count, union upper bound:", actual, best, sum(singles) - best)
    print("Two-order weight exceeds", int(two_orders), "and the gate multiple exceeds",
          f"{int(factor)}.{int(factor * 10**6) % 10**6:06d}")


if __name__ == "__main__":
    main()
