"""Verify G's four-moment bounds (#1827) for I's complete mod-210 table.

uv run --script scripts/check_mod210_low_list.py --rows /tmp/mod210.tsv
python3 -B scripts/check_four_moment_limits.py /tmp/mod210.tsv

Scores, polynomial coefficients and witness measures are rational. The matching
measure uses nonnegative real-valued masses on the integer score grid.
"""
from argparse import ArgumentParser
from collections import defaultdict
from csv import DictReader
from fractions import Fraction as F
from hashlib import sha256
from itertools import groupby
from math import ceil, floor, prod
from pathlib import Path

from check_mixed_long_progressions import two_order_weight


X = GRID = 2**20
DIGEST = "9557c323a699fefedb2d2809cd166e6ad6bef85c1cff804bb769d5fa9fc5a56c"


def factor(poly, root):
    """Multiply a coefficient vector (constant term first) by x-root."""
    out = [F(0)] * (len(poly) + 1)
    for i, coeff in enumerate(poly):
        out[i] -= root*coeff
        out[i+1] += coeff
    return out


def integrate(poly, moments):
    return sum(c*m for c, m in zip(poly, moments))


def quadrature(moments, nodes):
    weights = []
    for u in nodes:
        basis = [F(1)]
        for v in nodes:
            if v != u:
                basis = factor(basis, v)
        weights.append(integrate(basis, moments) / prod(u-v for v in nodes if v != u))
    assert min(weights) >= 0
    for j, observed in enumerate(moments):
        assert sum(w*u**j for w, u in zip(weights, nodes)) == observed
    return weights


def moment_bound(moments, left):
    """Bound mass on [0,1], with grid spacing 1/(GRID-1) after rescaling."""
    _, m1, m2, m3, m4 = moments
    if left is None:
        center = (m3-m2)/(m2-m1)
    else:
        center = (m4-(left+1)*m3+left*m2)/(m3-(left+1)*m2+left*m1)
        assert left < center and (left*(GRID-1)).denominator == 1
    i = floor((GRID-1)*center)
    u, v = F(i,GRID-1), F(i+1,GRID-1)
    assert u <= center <= v < 0
    roots = [u,v] if left is None else [left,u,v]
    intercept = 1/prod(-r for r in roots)
    slope = 1/prod(1-r for r in roots) - intercept
    # On the allowed negative grid, (x-u)(x-v)>=0. On [0,1] all
    # factors are positive affine functions. Their product is log-concave
    # and equals 1 at both endpoints, so it majorizes the failure indicator.
    assert slope < 0 < slope+intercept
    poly = [intercept, slope]
    for root in roots:
        poly = factor(poly, root)
    assert poly[0] == sum(poly) == 1
    upper = integrate(poly, moments)
    if left is not None:
        nodes = [left, u, v, F(0), F(1)]
        weights = quadrature(moments, nodes)
        assert weights[-2] + weights[-1] == upper
    return upper


def main(path):
    assert sha256(path.read_bytes()).hexdigest() == DIGEST
    groups = defaultdict(list)
    first = X//16
    units = {"fixed_pairs": two_order_weight(first, X-first-X//512),
             "moving_pairs": two_order_weight(first, X-first-(2*X+2+559)//560)}
    assert tuple(units.values()) == (306,305)
    with path.open() as src:
        for _, pair in groupby(DictReader(src, delimiter="\t"), lambda row: row["N"]):
            rows = list(pair)
            assert len(rows) == 2
            count = sum(int(r["Dmix"]) for r in rows)
            integer = [F(int(r["M_num"]), int(r["M_den"])) for r in rows]
            geometric = [m*F(int(r["T"]), 1024*(int(r["T"])//1024)) for m,r in zip(integer,rows)]
            for label, unit in units.items():
                if all(400*int(r["phi"])*unit*int(r[label]) <= int(r["T"])**2 for r in rows):
                    for convention, mass in (("integer", sum(integer)), ("geometric", sum(geometric))):
                        score = ceil(GRID*(1-40*count/mass))
                        assert (score >= 1) == (40*count < mass)
                        groups[label, convention].append(score)
    expected = {("fixed_pairs","integer"): (3934,1407,2847,2718),
                ("fixed_pairs","geometric"): (3934,1408,2847,2719),
                ("moving_pairs","integer"): (1894,678,1342,1285),
                ("moving_pairs","geometric"): (1894,678,1342,1286)}
    assert groups.keys() == expected.keys()
    for label, scores in groups.items():
        assert -4*GRID <= min(scores) and max(scores) <= GRID
        # x=(score-1)/(GRID-1) puts the first failing grid point at 0.
        moments = [F(sum((s-1)**j for s in scores), (GRID-1)**j) for j in range(5)]
        half_line = moment_bound(moments, None)
        distant_witness = moment_bound(moments, F(-10**9*GRID-1,GRID-1))
        bounded = moment_bound(moments, F(-4*GRID-1,GRID-1))
        assert distant_witness <= half_line and floor(distant_witness) == floor(half_line)
        result = (len(scores), sum(s >= 1 for s in scores), floor(half_line), floor(bounded))
        assert result == expected[label]
        print(*label, "size / actual / half-line / bounded-grid:", *result,
              "bounded witness mass", f"{float(bounded):.7f}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("rows", type=Path, help="TSV from check_mod210_low_list.py --rows")
    main(parser.parse_args().rows)
