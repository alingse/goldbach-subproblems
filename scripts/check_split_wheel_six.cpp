// Fixed W=6 finite audit of complete splitting modulo 3 and factor subgroups modulo 7.
// From the repository root:
//   c++ -std=c++17 -O3 scripts/check_split_wheel_six.cpp -o /tmp/check_split_wheel_six
//   /tmp/check_split_wheel_six
//
// Each low coordinate x in [N/1024,N/800) represents just one order of a pair.
// Count the two original targets separately, even when they share x.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

using Integer = std::int64_t;
using Flags = std::uint8_t;

constexpr Integer start = 1'000'000'000'022;
constexpr Integer shift = 6;
constexpr Integer upper_target = start + shift;
constexpr Integer band_begin = (start + 1023) / 1024;
constexpr Integer band_end = (start + 799) / 800;
constexpr Integer block_size = 1 << 19;

// Exact cutoff: 707**80 <= upper_target**19 < 708**80 (integer powers).
constexpr int trial_limit = 707;
constexpr Integer prime_limit = 1'000'000;
static_assert(prime_limit * prime_limit <= upper_target &&
              (prime_limit + 1) * (prime_limit + 1) > upper_target);

enum Flag : Flags { rough = 1, split3 = 2, subgroup7 = 4, is_prime = 8 };
constexpr std::array<Flags, 3> masks{rough, rough | split3, rough | split3 | subgroup7};
constexpr std::array<const char*, 3> names{"base", "split3", "split3+subgroup7"};

std::vector<int> primes_through_limit() {
    std::vector<bool> prime(prime_limit + 1, true);
    std::vector<int> result;
    for (int p = 2; p <= prime_limit; ++p) {
        if (!prime[p]) continue;
        result.push_back(p);
        for (Integer k = Integer(p) * p; k <= prime_limit; k += p) prime[k] = false;
    }
    return result;
}

using Subgroups = std::array<std::array<bool, 7>, 7>;

Subgroups subgroups_mod_seven() {
    Subgroups contains{};
    for (int generator = 1; generator < 7; ++generator) {
        int residue = 1;
        do {
            contains[generator][residue] = true;
            residue = (residue * generator) % 7;
        } while (residue != 1);
    }
    return contains;
}

void record_factor(Flags& flags, Integer value, Integer factor, const Subgroups& contains) {
    if (factor % 3 != 1) flags &= ~split3;
    if (!contains[value % 7][factor % 7]) flags &= ~subgroup7;
}

std::vector<Flags> factor_segment(Integer first, Integer end, const std::vector<int>& primes,
                                  const Subgroups& contains) {
    std::vector<Flags> flags(end - first, rough | split3 | subgroup7 | is_prime);
    std::vector<Integer> remaining(end - first);
    for (int p : primes) {
        if (p > trial_limit) break;
        for (Integer i = (p - first % p) % p; i < end - first; i += p) flags[i] = 0;
    }
    for (Integer i = 0; i < end - first; ++i) {
        if (flags[i]) remaining[i] = first + i;
    }

    // Strip each prime p whenever p*p <= the original value. At most one
    // prime above its square root remains. Repeated factors have one residue.
    for (int p : primes) {
        if (p <= trial_limit) continue;
        const Integer square = Integer(p) * p;
        if (square >= end) break;
        const Integer multiple = ((first + p - 1) / p) * p;
        for (Integer value = std::max(square, multiple); value < end; value += p) {
            const Integer i = value - first;
            if (!flags[i]) continue;
            flags[i] &= ~is_prime;
            record_factor(flags[i], value, p, contains);
            do {
                remaining[i] /= p;
            } while (remaining[i] % p == 0);
        }
    }
    for (Integer i = 0; i < end - first; ++i) {
        if (remaining[i] > 1) record_factor(flags[i], first + i, remaining[i], contains);
    }
    return flags;
}

struct Cell {
    Integer prime_pairs = 0;
    Integer composite_pairs = 0;
    Integer prime_left = 0;
    Integer composite_right = 0;
};

int main() {
    const auto primes = primes_through_limit();
    const auto contains = subgroups_mod_seven();
    const std::array<Integer, 2> targets{start, upper_target};
    std::array<std::array<std::array<Cell, 20>, masks.size()>, targets.size()> cells{};

    for (Integer first = band_begin; first < band_end; first += block_size) {
        const Integer end = std::min(band_end, first + block_size);
        const Integer partner_begin = start - end + 1;
        const auto left = factor_segment(first, end, primes, contains);
        const auto right = factor_segment(partner_begin, upper_target - first + 1, primes, contains);
        for (Integer x = first | 1; x < end; x += 2) {
            const Flags low = left[x - first];
            if (!low) continue;
            const int quarter = 4 * (x - band_begin) / (band_end - band_begin);
            const int cell_id = 5 * quarter + x % 5;
            for (std::size_t t = 0; t < targets.size(); ++t) {
                const Flags high = right[targets[t] - x - partner_begin];
                if (!high) continue;
                const bool p = low & is_prime;
                const bool q = high & is_prime;
                for (std::size_t f = 0; f < masks.size(); ++f) {
                    if ((low & high & masks[f]) != masks[f]) continue;
                    auto& cell = cells[t][f][cell_id];
                    cell.prime_pairs += p && q;
                    cell.composite_pairs += !p && !q;
                    cell.prime_left += p;
                    cell.composite_right += !q;
                }
            }
        }
    }

    std::array<Integer, masks.size()> combined{};
    std::cout << "T filter P C net\n";
    for (std::size_t t = 0; t < targets.size(); ++t) {
        for (std::size_t f = 0; f < masks.size(); ++f) {
            Integer prime_pairs = 0, composite_pairs = 0, net = 0;
            for (std::size_t i = 0; i < cells[t][f].size(); ++i) {
                const auto& cell = cells[t][f][i];
                const Integer margin = cell.prime_left - cell.composite_right;
                assert(margin == cell.prime_pairs - cell.composite_pairs);
                assert(cell.prime_pairs == cells[t][0][i].prime_pairs);
                prime_pairs += cell.prime_pairs;
                composite_pairs += cell.composite_pairs;
                net += std::max(Integer(0), margin);
            }
            combined[f] += net;
            std::cout << targets[t] << ' ' << names[f] << ' ' << prime_pairs << ' '
                      << composite_pairs << ' ' << net << '\n';
        }
    }
    for (std::size_t f = 0; f < masks.size(); ++f) {
        std::cout << "combined net " << names[f] << ' ' << combined[f] << '\n';
    }
}
