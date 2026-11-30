"""Exact arithmetic for the low-list certificate. Python 3, standard library."""

import argparse
from fractions import Fraction
from itertools import product

F = Fraction
CENTER = F(".651411")
C2_LOWER = F(".66016")
LOWER_FACTOR = F(".1081037")
SIEVE_BASE = F(".76708973606")
SINGLE_AXIS_GAIN = F(5753605758797039, 10**18)
EXTRA_AXES_GAIN = F(845062259229203, 2 * 10**19)
UPPER_BASE = SIEVE_BASE + SINGLE_AXIS_GAIN + EXTRA_AXES_GAIN
PAIRED_BASE = F(".12144714")
PAIRED_FLOOR = F(".01474531")
# Strict lower bounds with a fixed margin for the uniform asymptotic errors.
GATES = {
    11000: (F(".12119917"), F(".01310207")),
    90000: (F(".12144092"), F(".01312821")),
}


def failure_cap(costs, budget):
    """Each failure spends strictly more than its own positive certified cost."""
    if budget < 0 or any(cost <= 0 for cost in costs):
        raise ValueError("Costs must be positive and the budget nonnegative.")
    spent = F(0)
    for index, cost in enumerate(sorted(costs)):
        spent += cost
        if spent >= budget:
            return index
    return len(costs)


def combined_costs(lower_bounds, upper_caps, margin):
    """Nonpositive upper caps certify success in the combined gate."""
    return [
        max(PAIRED_FLOOR, x * max(0, PAIRED_BASE - margin - h))
        for x, h in zip(lower_bounds, upper_caps) if h > 0
    ]


def check_certificates():
    assert SIEVE_BASE < F("2.08489491") - F("3.43646712") * F(".38347673")
    assert F(".7670897") - F(".007575") - CENTER == LOWER_FACTOR
    assert F(2, 400) / C2_LOWER < F(".007575")
    for divisor, (upper_factor, flat_cost) in GATES.items():
        limit = UPPER_BASE - CENTER - F(2, divisor) / C2_LOWER
        assert limit > upper_factor and LOWER_FACTOR * upper_factor > flat_cost
        print(f"1/{divisor}: strict upper-end factor > {upper_factor}, "
              f"paired cost > {flat_cost}")

    weights = (2, 3, 5, 7, 11, 13)
    cases = 0
    for values in product(range(4), repeat=len(weights)):
        # Here y > 1 marks a failure. Other rows may spend positive weight too.
        budget = sum(x * y for x, y in zip(weights, values))
        assert sum(y > 1 for y in values) <= failure_cap(weights, budget)
        cases += 1
    for rank in range(1, len(weights) + 1):
        boundary = sum(weights[:rank])
        assert failure_cap(weights, boundary) == rank - 1
        assert failure_cap(weights, boundary + F(1, 100)) == rank
    assert failure_cap([], F(0)) == 0
    assert failure_cap([1, 2], F(0)) == 0
    assert failure_cap([3, 2, 1], 3) == 1
    sum_cap = F(2, 90000) / C2_LOWER
    assert PAIRED_BASE * (PAIRED_BASE - sum_cap) > PAIRED_FLOOR
    margin = F(1, 10**8)
    assert combined_costs([1, 1], [-1, 0], margin) == []
    assert combined_costs([F(".13"), F(".11")], [sum_cap, 1], margin) == [
        F(".13") * (PAIRED_BASE - margin - sum_cap), PAIRED_FLOOR
    ]

    start = 6**12 + 6
    count = 2**19 + 1
    residue_counts = {r: sum((start + 2 * i) % 12 == r for i in range(count))
                      for r in (2, 8)}
    assert residue_counts == {2: 87381, 8: 87382}
    print(f"{cases} finite model lists checked, including separate equality tests.")
    print(f"Certified interval: {count} even starts, residue counts {residue_counts}.")
    print("Prime-row certification of the empty low list is a separate interval calculation.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gate", choices=("11000", "90000", "combined"), default="11000")
    parser.add_argument("--budget", type=F, help="Upper bound on the residual paired sum")
    parser.add_argument("--lower", nargs="*", type=F,
                        help="Certified z_N lower bounds, one per residual member")
    parser.add_argument("--upper-caps", nargs="*", type=F,
                        help="Combined gate: certified h_i upper bounds, in the same order")
    parser.add_argument("--margin", type=F, default=F(1, 10**8),
                        help="Combined gate: fixed positive margin for the sieve error")
    args = parser.parse_args()
    if (args.lower is None) != (args.budget is None):
        parser.error("--lower and --budget must occur together")
    if args.gate == "combined" and args.lower is not None:
        if args.upper_caps is None or len(args.upper_caps) != len(args.lower):
            parser.error("--upper-caps requires one entry per --lower value")
    elif args.upper_caps is not None:
        parser.error("--upper-caps requires the combined gate and a list")
    if args.margin <= 0:
        parser.error("--margin must be positive")
    check_certificates()
    if args.lower is not None:
        if any(x < 0 for x in args.lower) or args.budget < 0:
            parser.error("Each lower bound and the budget must be nonnegative")
        lower = [max(LOWER_FACTOR, x) for x in args.lower]
        if args.gate == "combined":
            costs = combined_costs(lower, args.upper_caps, args.margin)
        else:
            factor = GATES[int(args.gate)][0]
            costs = [x * factor for x in lower]
        bound = failure_cap(costs, args.budget)
        print(f"Input list: {len(lower)} members, at most {bound} failures, "
              f"at least {len(lower) - bound} successes.")


if __name__ == "__main__":
    main()
