"""Enumerate same-endpoint offsets for G's frozen W=6 sample.

Run python3 -B scripts/check_semiprime_rescue_offsets.py from the repository root.
A signed k moves the smaller coordinate by 30*k. Only the 19 nonempty origins
with all supported groups SS are used in the cover. Offsets are fitted to them.
"""

from argparse import ArgumentParser
from collections import defaultdict
from functools import cache
from itertools import groupby, product
from math import isqrt

from check_common_half_shift import primes_through
from check_mod9_signed_prime_tables import SCALE, log_bounds
from check_opposite_divisor_witnesses import prime_segment


FIRST = 6**12 + 26
PRIMES = primes_through(isqrt(FIRST + 30 * 255 + 6))


@cache
def least_factor(x):
    for p in PRIMES:
        if p*p > x:
            break
        if x % p == 0:
            return p
    return x


def prime(x):
    return least_factor(x) == x


def interval(n, left, right, denominator):
    return range((left*n + denominator-1)//denominator,
                 (right*n + denominator-1)//denominator)


def residue(band, a):
    return range(band.start + (a-band.start) % 30, band.stop, 30)


def candidates(t, band, a):
    result = {}
    for x in residue(band, a):
        if not prime(t-x):
            continue
        p = least_factor(x)
        if p == x:
            result[x] = 'P'
        elif p**8 >= t and p < x//p and prime(x//p):
            result[x] = 'S'
    return result


def supported(n, inner):
    us, vs = candidates(n, inner, 13), candidates(n+6, inner, 7)
    rs = [r for r in residue(inner, 13) if prime(r)]
    groups = []
    for u, v, r in product(us, vs, rs):
        s, z = u+v-r, 2*r-v
        coords = (u, v, r, s, z, n-u, n+6-v)
        if len(set(coords)) == 7 and prime(s) and prime(z):
            groups.append(coords)
    all_ss = bool(groups) and all(us[u] == vs[v] == 'S' for u, v, *_ in groups)
    return groups, all_ss


def seven_hits(n, groups):
    # Test every existing true-prime coordinate as a summand at either original end.
    return {(t, x) for coords in groups for x in coords if prime(x)
            for t in (n, n+6) if prime(t-x)}


def offsets(n, pairs, band):
    result = defaultdict(set)
    for t, a, seeds in ((n, 13, {u for u, v in pairs}),
                        (n+6, 7, {v for u, v in pairs})):
        for x in residue(band, a):
            if prime(x) and prime(t-x):
                for source in seeds:
                    k, remainder = divmod(x-source, 30)
                    assert remainder == 0 and k != 0
                    result[k].add((t, x))
    return dict(result)


def minimum_cover(tables):
    # Every complete cover must use one of the offsets for a chosen uncovered
    # origin. The recurrence tries all those choices. Unreachable origins have
    # no set at all and are listed separately.
    masks = defaultdict(int)
    for j, table in enumerate(tables):
        for k in table:
            masks[k] |= 1 << j
    reachable = sum(1 << j for j, table in enumerate(tables) if table)
    choices = [sorted(table, key=lambda k: (abs(k), k)) for table in tables]

    @cache
    def solve(remaining):
        if not remaining:
            return ()
        index = min((j for j in range(len(tables)) if (remaining >> j) & 1),
                    key=lambda j: len(choices[j]))
        best = None
        for k in choices[index]:
            trial = (k,) + solve(remaining & ~masks[k])
            if best is None or len(trial) < len(best):
                best = trial
        return best

    menu = sorted(solve(reachable))
    assert all(not table or any(k in table for k in menu) for table in tables)
    return menu


def gate_pass(n, rows):
    # Each distinct (endpoint, head) is counted with its two orders just once.
    lo = hi = 0
    for t, x in rows:
        xl, xh = log_bounds(x)
        yl, yh = log_bounds(t-x)
        lo += 2*xl*yl
        hi += 2*xh*yh
    assert hi * 200000 < n * SCALE**2 or lo * 200000 > n * SCALE**2
    return lo * 200000 > n * SCALE**2


def report(label, people, detailed):
    tables = [person[label] for person in people]
    menu = minimum_cover(tables)
    reached = [p for p in people if p[label]]
    max_nearest = max(min(map(abs, p[label])) for p in reached)
    print(label, 'reached', len(reached), 'of', len(people),
          'seven-coordinate misses reached', sum(not p['seven'] for p in reached),
          'min-cardinality menu', menu, 'worst nearest |k|', max_nearest)
    full_pass, menu_pass = [], []
    for p in people:
        n, table = p['n'], p[label]
        full_rows = set().union(*table.values())
        menu_rows = set().union(*(table.get(k, set()) for k in menu))
        if gate_pass(n, full_rows):
            full_pass.append(p['j'])
        if gate_pass(n, menu_rows):
            menu_pass.append(p['j'])
        nearest = [k for k in table if abs(k) == min(map(abs, table))]
        print(' j', p['j'], 'N', n, 'seven-miss', not bool(p['seven']),
              'nearest k', sorted(nearest), 'distinct rows all/menu', len(full_rows), len(menu_rows))
        if detailed:
            print('    supported pairs', sorted(p['pairs']))
            print('    full offsets -> (target,low)', {k: sorted(table[k]) for k in sorted(table)})
    print(label, 'j passing parent gate N/200000, all offsets', full_pass, 'menu', menu_pass)


def wide_payment(people):
    # The 19 bands mostly overlap. Sieve their low and high coordinates in two
    # shared segments, then use every eligible x in each person's own band.
    numbers = [person['n'] for person in people]
    low_min, low_max = (min(numbers)+1023)//1024, (max(numbers)-1)//800
    high_min, high_max = min(numbers)-low_max, max(numbers)+6-low_min
    low = prime_segment(low_min, low_max, PRIMES)
    high = prime_segment(high_min, high_max, PRIMES)
    radii = []
    joint_only = lower_wide_paid = 0
    for person in people:
        n, sources = person['n'], person['pairs']
        band = range((n+1023)//1024, (n+799)//800)
        rows = []
        for t, a, seeds in ((n, 13, {u for u, v in sources}),
                            (n+6, 7, {v for u, v in sources})):
            for x in residue(band, a):
                if low[x-low_min] and high[t-x-high_min]:
                    # First radius admitting the row, even if several source
                    # coordinates give the very same (t,x).
                    radius = min(abs(x-seed)//30 for seed in seeds)
                    rows.append((radius, t, x))
        assert len(rows) == len({(t, x) for _, t, x in rows})
        lower_wide_paid += gate_pass(n, [(t, x) for _, t, x in rows if t == n])
        threshold = n * SCALE**2
        lo = hi = count = 0
        for radius, block in groupby(sorted(rows), key=lambda row: row[0]):
            previous_hi, previous_count = hi, count
            for _, t, x in block:
                xl, xh = log_bounds(x)
                yl, yh = log_bounds(t-x)
                lo += 2*xl*yl
                hi += 2*xh*yh
                count += 1
            if lo * 200000 > threshold:
                # Positivity and monotonicity certify every smaller radius fails.
                assert previous_hi * 200000 < threshold and radius > 0
                support = [(s, x) for k, s, x in rows if k <= radius]
                joint_only += not any(gate_pass(n, [(s, x) for s, x in support if s == t])
                                      for t in (n, n+6))
                radii.append((radius, person['j'], n))
                print('wide j', person['j'], 'N', n, 'first paying K', radius,
                      'distinct rows at K-1/K/full', previous_count, count, len(rows),
                      'gate at K-1 <=', f'{(previous_hi*200000*10**8+threshold-1)//threshold}/10^8',
                      'at K >=', f'{lo*200000*10**8//threshold}/10^8')
                break
            assert hi * 200000 < threshold
        else:
            print('wide j', person['j'], 'N', n, 'no paying radius')
    print('wide paid', len(radii), 'of', len(people), 'first-paying radius best/worst (K,j,N)',
          min(radii), max(radii))
    print('at own minimum radius both endpoints needed', joint_only,
          'lower alone pays on its full wide band', lower_wide_paid)


def check(detailed, disjoint):
    people, nonempty = [], 0
    for j in range(256):
        n = FIRST + 30*j
        outer = interval(n, 1080, 1081, 10**6)
        inner = interval(n, 8643, 8645, 8*10**6)
        groups, only_ss = supported(n, inner)
        nonempty += bool(groups)
        if only_ss:
            if disjoint:
                used, selected = set(), []
                for coords in sorted(groups):
                    if used.isdisjoint(coords):
                        selected.append(coords)
                        used.update(coords)
            else:
                selected = groups
            pairs = {(u, v) for u, v, *_ in selected}
            people.append(dict(j=j, n=n, groups=groups, pairs=pairs, seven=seven_hits(n, groups),
                               J=offsets(n, pairs, outer), J0=offsets(n, pairs, inner)))
    print('initial/nonempty/all-SS', 256, nonempty, len(people), 'distinct supported (N,u,v)',
          sum(len(p['pairs']) for p in people), 'supporting groups', sum(len(p['groups']) for p in people))
    print('seven-coordinate miss j', [p['j'] for p in people if not p['seven']])
    assert (nonempty, len(people), sum(not p['seven'] for p in people)) == (108, 19, 4)
    report('J', people, detailed)
    report('J0', people, detailed)
    wide_payment(people)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--rows', action='store_true', help='print all source pairs and recovered rows')
    parser.add_argument('--disjoint', action='store_true', help='use the lexicographic packing of seven-coordinate groups as sources')
    args = parser.parse_args()
    check(args.rows, args.disjoint)
