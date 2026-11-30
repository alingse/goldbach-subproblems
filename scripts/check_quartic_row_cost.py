"""Exact finite checks for combining a certified quartic sum and row margins."""
from fractions import Fraction as F


def quartic(u):
    y = (1 - 2*u)**2
    return (4*y*y - y)/3


def margin_cost(costs, left_count, right_count):
    size = len(costs)
    if not (0 <= left_count <= size and 0 <= right_count <= size):
        raise ValueError("Marginal counts must lie in the cell.")
    lower = max(0, left_count + right_count - size)
    upper = min(left_count, right_count)
    negatives = sum(cost < 0 for cost in costs)
    take = min(upper, max(lower, negatives))
    return sum(sorted(costs)[:take], F(0))


def brute_minima(costs):
    size = len(costs)
    sums = [sum((cost for j, cost in enumerate(costs) if mask & (1 << j)), F(0))
            for mask in range(1 << size)]
    counts = [bin(mask).count("1") for mask in range(1 << size)]
    minima = {}
    for left in range(1 << size):
        for right in range(1 << size):
            key = (counts[left], counts[right])
            cost = sums[left & right]
            if key not in minima or cost < minima[key]:
                minima[key] = cost
    return minima


def main():
    positions = [F(j, 32) for j in (1, 2, 3, 4, 8, 11, 16)]
    weights = [F(j, 5) for j in range(1, 8)]
    comparisons = 0
    for multiplier in (0, F(1, 2), 1, 2, 5):
        costs = [w * (1 - multiplier*quartic(x)) for x, w in zip(positions, weights)]
        for (left, right), minimum in brute_minima(costs).items():
            assert margin_cost(costs, left, right) == minimum
            if all(c >= 0 for c in costs):
                lower = max(0, left + right - len(costs))
                assert minimum == sum(sorted(costs)[:lower])
        comparisons += 4 ** len(costs)

    for x in [F(i, 2048) for i in range(1025)]:
        assert (1 - 2*quartic(x) < 0) == (4*(1-2*x)**2 > 3)

    # All margins below admit an empty intersection. The extra Q is independent.
    q_lower = F(2, 3)
    rows = [(F(1), quartic(F(1, 32))), (F(2, 3), quartic(F(1, 4)))]
    bounds = []
    for multiplier in (0, 1, 2):
        costs = [w*(1-multiplier*k) for w, k in rows]
        bounds.append(multiplier*q_lower + margin_cost(costs, 1, 1))
    assert rows[0][1] == F(12075, 16384) and rows[0][1] >= q_lower
    assert bounds[:2] == [0, q_lower] and q_lower < bounds[2] < 1
    assert bounds[2] == F(7, 3)-2*rows[0][1]
    print(f"{comparisons} pairs of masks and 1025 quartic sign comparisons passed.")
    print("Independent-Q example, multipliers 0, 1, 2:", *bounds)


if __name__ == "__main__":
    main()
