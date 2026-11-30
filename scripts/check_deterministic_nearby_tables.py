"""Exact conditional-expectation selection, followed by finite deletion and row checks."""

from functools import lru_cache
from itertools import combinations
from math import comb, isqrt


@lru_cache(None)
def failed_completions(total, wins, draws, allowed_hits):
    """Count fixed-size subsets containing at most allowed_hits of the wins."""
    lower = max(0, draws - (total - wins))
    upper = min(allowed_hits, draws, wins)
    return sum(comb(wins, j) * comb(total - wins, draws - j)
               for j in range(lower, upper + 1))


def select(identifiers, witnesses, size, deletions):
    """Ignore current target rows. All weights and all decisions are integers."""
    remaining = list(sorted(identifiers))
    count = len(remaining)
    denominator = comb(count, size)
    protected = {
        vertex: hits for vertex, hits in witnesses.items()
        if 2 * len(witnesses) * failed_completions(count, len(hits), size, deletions)
        <= denominator
    }
    selected = []
    potential = sum(failed_completions(count, len(hits), size, deletions)
                    for hits in protected.values())
    states = {vertex: [len(hits), deletions] for vertex, hits in protected.items()}
    assert 2 * potential <= denominator
    while len(selected) < size:
        count = len(remaining)
        draws = size - len(selected) - 1
        costs = {}
        for identifier in remaining:
            cost = 0
            for vertex, (wins, allowed) in states.items():
                hit = int(identifier in protected[vertex])
                cost += failed_completions(count - 1, wins - hit, draws, allowed - hit)
            costs[identifier] = cost
        # Every valid unordered completion occurs once for each possible first draw.
        assert sum(costs.values()) == (draws + 1) * potential
        chosen = min(remaining, key=lambda identifier: (costs[identifier], identifier))
        next_denominator = comb(count - 1, draws)
        assert costs[chosen] * denominator <= potential * next_denominator
        potential, denominator = costs[chosen], next_denominator
        selected.append(chosen)
        remaining.remove(chosen)
        for vertex, values in states.items():
            if chosen in protected[vertex]:
                values[0] -= 1
                values[1] -= 1
    assert potential == 0
    assert all(len(set(selected) & hits) > deletions for hits in protected.values())
    return tuple(selected), set(protected)


def prime_flags(maximum):
    flags = bytearray([1]) * (maximum + 1)
    flags[:2] = bytes(2)
    for p in range(2, isqrt(maximum) + 1):
        if flags[p]:
            flags[p*p::p] = bytes((maximum - p*p) // p + 1)
    return flags


def main():
    # The finite test sets H independently of N to have enough distinct tables.
    # Its purpose is the selection and deletion lemma, not the analytic H range.
    anchor, horizon, size, deletions = 3000, 180, 28, 2
    flags = prime_flags(anchor + horizon)
    excluded = {6, 34}
    steps = [w for w in range(2, horizon + 1, 2) if w not in excluded
             and all(w % (p*p) for p in range(2, isqrt(w) + 1))]
    coordinates = range(isqrt(anchor) | 1, anchor - isqrt(anchor) + 1, 2)
    # Selection tests only the partner N+w-v. v need not be a prime.
    witnesses = {v: {w for w in steps if flags[anchor+w-v]} for v in coordinates}
    chosen, protected = select(steps, witnesses, size, deletions)
    assert protected
    # Now read complete nearby tables as certified sets of prime coordinates.
    primes = [v for v in range(2, len(flags)) if flags[v]]
    tables = {w: {p for p in primes if p < anchor+w and flags[anchor+w-p]} for w in chosen}
    targets = range(anchor, anchor + horizon + 1, 2)
    originals = {t: {p for p in primes if p < t and flags[t-p]} for t in targets}
    protected_primes = {p for p in protected if flags[p]}
    certified = {t: protected_primes & {t-p for p in protected_primes} for t in targets}
    total_actual = sum(map(len, originals.values()))
    total_certified = sum(map(len, certified.values()))
    assert total_certified and total_certified <= total_actual
    worst_misses = postdeletions = legal_observations = 0
    for num_deleted in range(deletions + 1):
        for erased in combinations(chosen, num_deleted):
            postdeletions += 1
            remaining = set(chosen) - set(erased)
            visible = set.union(*(tables[w] for w in remaining))
            assert protected_primes <= visible
            for t in targets:
                # Keep only observations made without reading the target's own table.
                if t-anchor in remaining:
                    continue
                legal_observations += 1
                recovered = {p for p in visible if t-p in visible}
                assert certified[t] <= recovered <= originals[t]
                worst_misses = max(worst_misses, len(originals[t]-recovered))
    print("candidate, selected", len(steps), chosen)
    print("odd coordinates, protected, protected primes", len(witnesses), len(protected), len(protected_primes))
    print("targets, deletion sets, target/deletion checks without own table", len(targets), postdeletions,
          legal_observations)
    print("all ordered rows counted once per target, protected ordered rows, maximum missed in one check",
          total_actual, total_certified, worst_misses)


if __name__ == "__main__":
    main()
