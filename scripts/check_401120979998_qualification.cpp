// Compile with c++ -std=c++17 -O3.  Exact, single-threaded qualification check.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using u64 = std::uint64_t;
using u128 = __uint128_t;

constexpr u64 N = 401120979998ULL;
constexpr u64 begin = (N + 63) / 64;
constexpr u64 limit = begin + (1ULL << 31);
constexpr u64 block = (1ULL << 23);
constexpr u64 weight_num = 2ULL * 32 * 38 * 69 * 69;
constexpr u64 weight_den = 10000;
static_assert(begin % 2 == 1 && begin > (1ULL << 32));
static_assert(N - limit > (1ULL << 38) && limit < N / 2);
// log 2 > 2(1/3+1/81) = 56/81 > 69/100.

std::vector<unsigned> base_primes() {
    constexpr unsigned bound = 635000;
    static_assert(u64(bound) * bound > N + 2);
    std::vector<bool> composite(bound + 1);
    std::vector<unsigned> primes;
    for (unsigned p = 2; p <= bound; ++p) {
        if (composite[p]) continue;
        primes.push_back(p);
        for (u64 x = u64(p) * p; x <= bound; x += p) composite[x] = true;
    }
    return primes;
}

// An odd-only deterministic Eratosthenes sieve at start, start+2, ...
std::vector<unsigned char> odd_primes(u64 start, u64 length,
                                     const std::vector<unsigned>& primes) {
    assert(start % 2 == 1);
    std::vector<unsigned char> is_prime(length, 1);
    u64 end = start + 2 * (length - 1);
    for (u64 p : primes) {
        if (p == 2) continue;
        if (p * p > end) break;
        u64 first = ((start + p - 1) / p) * p;
        if (first < p * p) first = p * p;
        if (first % 2 == 0) first += p;
        for (u64 i = (first - start) / 2; i < length; i += p) is_prime[i] = 0;
    }
    return is_prime;
}

// This reference check uses no sieve or shared table.
bool trial_prime(u64 n) {
    if (n < 2 || n % 2 == 0) return n == 2;
    for (u64 d = 3; d * d <= n; d += 2)
        if (n % d == 0) return false;
    return true;
}

u64 totient(u64 n) {
    u64 result = n;
    for (u64 d = 2; d * d <= n; ++d) {
        if (n % d != 0) continue;
        result = result / d * (d - 1);
        while (n % d == 0) n /= d;
    }
    return n == 1 ? result : result / n * (n - 1);
}

int main() {
    const auto primes = base_primes();
    const std::array<u64,2> phi{totient(N), totient(N + 2)};
    std::array<u64,2> count{};
    u64 checked = 0;
    for (u64 lo = begin; lo < limit; lo += block) {
        constexpr u64 length = block / 2;
        const u64 right_start = N - (lo + block - 2);
        auto left = odd_primes(lo, length, primes);
        auto right = odd_primes(right_start, length + 1, primes);
        for (u64 i = 0; i < length; ++i) {
            if (!left[i]) continue;
            count[0] += right[length - 1 - i];
            count[1] += right[length - i];
        }
        for (u64 j = 0; j < 65; ++j) {
            u64 i = (length - 1) * j / 64;
            u64 x = lo + 2 * i;
            assert(left[i] == trial_prime(x));
            assert(right[length - 1 - i] == trial_prime(N - x));
            assert(right[length - i] == trial_prime(N + 2 - x));
            checked += 3;
        }
        std::array<u64,2> ratio_million{};
        for (unsigned t = 0; t < 2; ++t) {
            const u64 target = N + 2 * t;
            const u128 num = u128(count[t]) * weight_num * 400 * phi[t];
            const u128 den = u128(target) * target * weight_den;
            ratio_million[t] = static_cast<u64>(num * 1000000 / den);
        }
        if (ratio_million[0] > 1000000 && ratio_million[1] > 1000000) {
            std::cout << "physical prefix [" << begin << "," << lo + block
                      << "), independent primality checks " << checked << "\n";
            for (unsigned t = 0; t < 2; ++t) {
                std::cout << "T=" << N + 2 * t << ", phi=" << phi[t]
                          << ", unordered pairs=" << count[t]
                          << ", ratio > " << ratio_million[t] << "/1000000\n";
            }
            return 0;
        }
    }
    return 1;
}
