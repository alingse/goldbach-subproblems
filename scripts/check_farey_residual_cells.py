"""Exact endpoint and measure checks for order-ceil(X/Z) mediant cells."""

from fractions import Fraction as F
from math import ceil, gcd


def reduced_points(order):
    return sorted(F(a, q) for q in range(1, order+1)
                  for a in range(q) if gcd(a, q) == 1)


def mediant(first, second):
    return F(first.numerator + second.numerator, first.denominator + second.denominator)


def inverse_test(center, direction, u, scale, z):
    a, q = center.numerator, center.denominator
    m = ceil(scale)
    r = (-direction * pow(a, -1, q)) % q
    neighbor = m - (m-r) % q
    in_cell = u*q*(q+neighbor) <= 1
    near_ok = r > z or 1-q*r*u > q/scale
    far_ok = q-r > z or 1+q*(q-r)*u > q/scale
    return in_cell and near_ok and far_ok


def verify(x, z):
    scale = F(x, z)
    m = ceil(scale)
    points = reduced_points(m)
    circle = [points[-1]-1, *points, F(1)]
    # Include translates on both sides of the cut at zero.
    deleted = [(c+t-1/(c.denominator*scale), c+t+1/(c.denominator*scale))
               for c in reduced_points(z) for t in (-1, 0, 1)]
    checks = 0
    clipped_area = shoulder_area = F(0)
    for left, center, right in zip(circle, circle[1:], circle[2:]):
        q = center.denominator
        for direction, neighbor in ((-1, left), (1, right)):
            edge = mediant(center, neighbor)
            length = abs(edge-center)
            if q <= z:
                shoulder = 1/(q*scale)-length
                assert 0 <= shoulder <= F(q+1, q*(m+1))/scale
                shoulder_area += shoulder
                continue
            r = (-direction * pow(center.numerator, -1, q)) % q
            assert neighbor.denominator == m - (m-r) % q
            low, high = sorted((center,edge))
            cuts = [(max(low,a), min(high,b)) for a,b in deleted if a<=high and b>=low]
            boundaries = sorted({low,high,*(a for a,b in cuts),*(b for a,b in cuts)})
            probes = [*boundaries, *((a+b)/2 for a,b in zip(boundaries,boundaries[1:]))]
            for t in probes:
                expected = not any(a<=t<=b for a,b in cuts)
                assert inverse_test(center,direction,abs(t-center),scale,z) == expected
                checks += 1
            if q <= scale-z:
                assert not cuts
            clipped_area += sum(b-a for a,b in cuts)
    assert clipped_area == shoulder_area
    return checks


if __name__ == '__main__':
    count = total = 0
    for m in range(5, 22):
        for z in range(1, min(5, (m-1)//2)+1):
            # All realizable rounding phases for these integer X and Z.
            for x in range((m-1)*z+1, m*z+1):
                total += verify(x,z)
                count += 1
    # The opposite-side deleted window reaches beyond a high fraction.
    center, scale = F(1,8), F(23,3)
    assert center < 1/scale
    assert not inverse_test(center, 1, F(1,200), scale, 3)
    assert inverse_test(center, 1, F(1,140), scale, 3)
    print(f'{count} integer (X,Z) pairs; {total} endpoint/midpoint checks')
    print('All exact clipped measures equal the corresponding low-cell shoulders.')
