"""Certify the common lower endpoint of W=2 and W=6 on 32 fixed starts.

Run python3 -B scripts/check_residue8_lower_transfer.py from the repository root.
Each ratio uses N G(N)/400000, G(N)=N/phi(N), and both orders of each pair.
"""

from math import gcd, isqrt

from check_all_extreme_endpoints_2pow32 import decimal_floor, log_lower
from check_common_half_shift import primes_through
from check_opposite_divisor_witnesses import prime_segment
from check_two_anchor_shared_threshold import totient


def check():
    anchor, step, size = 2176847198, 210, 32
    prime_list = primes_through(isqrt(anchor + step * (size - 1)))
    results = []
    print("j  N  x19_pairs  ratio_lower_bound")
    for j in range(size):
        n = anchor + step * j
        assert n % 210 == 8 and gcd(n, 6) == 2 and 6**12 <= n
        first = (n + 1023) // 1024
        stop = (n + 799) // 800
        partner_first = n - stop + 1
        low = prime_segment(first, stop - 1, prime_list)
        high = prime_segment(partner_first, n - first, prime_list)
        positions = range(first + (19 - first) % 30, stop, 30)
        pairs = sum(low[x - first] * high[n - x - partner_first] for x in positions)
        # The same two rational log minima bound the weights of all counted rows.
        row_weight = 2 * log_lower(first) * log_lower(partner_first)
        ratio = pairs * row_weight * 400000 * totient(n) / n**2
        assert ratio > 1
        print(j, n, pairs, decimal_floor(ratio, 8))
        results.append((ratio, j, n, pairs))

    ratio, j, n, pairs = min(results)
    print("weakest", j, n, pairs, decimal_floor(ratio, 8))


if __name__ == "__main__":
    check()
