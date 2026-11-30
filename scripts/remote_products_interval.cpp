// Certify every original endpoint of E's preselected 6^12 interval.
// Each tested unit residue is reachable by two primes in a fixed remote interval.
#include <algorithm>
#include <cstdint>
#include <gmp.h>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <vector>

using Word = std::uint32_t;
using Wide = std::uint64_t;
using Big = unsigned __int128;
constexpr Wide first = 2176782342, last_start = first + (1 << 20), last = last_start + 6;
constexpr Word strip_width = 1 << 21, strips = 8, endpoints = (last - first) / 2 + 1;
constexpr Wide j_target = 2177152408;

void check(bool test, const char* message) {
    if (!test) throw std::runtime_error(message);
}

std::vector<Word> prime_moduli() {
    Word bound = 1;
    while (Wide(bound + 1) * (bound + 1) <= last) ++bound;
    std::vector<bool> prime(bound + 1, true);
    std::vector<Word> result;
    for (Word p = 2; p <= bound; ++p) {
        if (!prime[p]) continue;
        result.push_back(p);
        for (Wide n = Wide(p) * p; n <= bound; n += p) prime[n] = false;
    }
    return result;
}

// Odd values from low through high. One word per coefficient also permits
// exact polynomial convolution by a single base-2^32 integer multiplication.
std::vector<Word> odd_segment(Wide low, Wide high, const std::vector<Word>& moduli) {
    check(low > 2 && low % 2 && high % 2 && low <= high, "odd segment endpoints");
    std::vector<Word> values((high - low) / 2 + 1, 1);
    for (Word q : moduli) {
        if (q == 2) continue;
        if (Wide(q) * q > high) break;
        Wide start = std::max(Wide(q) * q, ((low + q - 1) / q) * q);
        if (!(start % 2)) start += q;
        for (Wide n = start; n <= high; n += 2 * q) values[(n - low) / 2] = 0;
    }
    return values;
}

// Independent reference for J's chosen target. Enumerate all odd factorizations,
// using no prime list and no residue-class coverage assumption.
std::vector<std::uint8_t> by_factorizations(Wide low, Wide high) {
    std::vector<std::uint8_t> prime((high - low) / 2 + 1, 1);
    for (Wide d = 3; d * d <= high; d += 2) {
        const Wide h = std::max(d, (low + d - 1) / d) | 1;
        for (Wide n = d * h; n <= high; n += 2 * d) prime[(n - low) / 2] = 0;
    }
    return prime;
}

void verify_remote_cover(const std::vector<Word>& moduli) {
    constexpr Word low = 140000001, high = 143999999;
    check(16 * Wide(low) >= last && 8 * Wide(high) <= first && low > moduli.back(),
          "one common remote prime interval");
    const auto sieve = odd_segment(low, high, moduli);
    std::vector<Word> remote;
    for (Word i = 0; i < sieve.size(); ++i)
        if (sieve[i]) remote.push_back(low + 2 * i);
    Word max_used = 0;
    for (Word q : moduli) {
        std::vector<bool> seen(q);
        Word occupied = 0, used = 0;
        for (Word v : remote) {
            ++used;
            const Word a = v % q;
            if (!seen[a]) { seen[a] = true; ++occupied; }
            if (3 * occupied >= 2 * (q - 1)) break;
        }
        check(!seen[0] && 3 * occupied >= 2 * (q - 1), "remote residue coverage");
        max_used = std::max(max_used, used);
    }
    std::cout << "remote primes=" << remote.size() << " prime moduli=" << moduli.size()
              << " largest=" << moduli.back() << " largest prefix used=" << max_used << '\n';
}

std::vector<Word> convolve(const std::vector<Word>& a, const std::vector<Word>& b) {
    static_assert(sizeof(Word) == 4);
    check(a.size() < (Wide(1) << 32), "coefficients have no carries");
    mpz_t left, right, product;
    mpz_inits(left, right, product, nullptr);
    mpz_import(left, a.size(), -1, sizeof(Word), 0, 0, a.data());
    mpz_import(right, b.size(), -1, sizeof(Word), 0, 0, b.data());
    mpz_mul(product, left, right);
    std::vector<Word> out(a.size() + b.size() - 1);
    check(mpz_sizeinbase(product, 2) <= 32 * out.size(), "product length");
    std::size_t exported = 0;
    mpz_export(out.data(), &exported, -1, sizeof(Word), 0, 0, product);
    mpz_clears(left, right, product, nullptr);
    const Wide mass = std::accumulate(a.begin(), a.end(), Wide(0))
                      * std::accumulate(b.begin(), b.end(), Wide(0));
    check(exported <= out.size() && std::accumulate(out.begin(), out.end(), Wide(0)) == mass,
          "convolution mass");
    return out;
}

std::vector<Wide> totients(const std::vector<Word>& primes) {
    std::vector<Wide> phi(endpoints);
    for (Word i = 0; i < endpoints; ++i) phi[i] = first + 2 * i;
    auto remaining = phi;
    for (Word q : primes) {
        Wide n = ((first + q - 1) / q) * q;
        if (n % 2) n += q;
        for (; n <= last; n += q == 2 ? 2 : 2 * q) {
            const auto index = (n - first) / 2;
            phi[index] -= phi[index] / q;
            do { remaining[index] /= q; } while (remaining[index] % q == 0);
        }
    }
    for (Word i = 0; i < endpoints; ++i)
        if (remaining[i] > 1) phi[i] -= phi[i] / remaining[i];
    return phi;
}

std::vector<Word> strip_counts(Word strip, const std::vector<Word>& primes,
                              const std::vector<Word>& checks, bool direct_only) {
    const Wide left_low = (first / 3 | 1) + 2 * Wide(strip_width) * strip;
    const Wide left_high = left_low + 2 * (strip_width - 1);
    const Wide right_low = first - left_high, right_high = last - left_low;
    check(4 * left_low >= last && 2 * left_high < first && left_high < right_low,
          "disjoint central coordinates");
    check(left_low > (1ULL << 29) && right_low > (1ULL << 30), "log lower bounds");
    const auto a = odd_segment(left_low, left_high, primes);
    const auto b = odd_segment(right_low, right_high, primes);
    std::vector<Word> counts(endpoints);
    if (!direct_only) {
        const auto product = convolve(a, b);
        std::copy_n(product.begin() + strip_width - 1, endpoints, counts.begin());
        const auto trial_left = by_factorizations(left_low, left_high);
        const auto trial_right = by_factorizations(j_target - left_high, j_target - left_low);
        const Word j_index = (j_target - first) / 2;
        Word trial_count = 0;
        for (Word j = 0; j < strip_width; ++j) {
            const Word truth = trial_left[j] * trial_right[strip_width - 1 - j];
            const Word selected = a[j] * b[strip_width - 1 + j_index - j];
            check(truth == selected, "false positive or miss at J target");
            trial_count += truth;
        }
        check(trial_count == counts[j_index], "independent J count");
    }
    for (Word i : checks) {
        Word direct = 0;
        for (std::size_t j = i; j < i + strip_width; ++j)
            direct += b[j] * a[strip_width - 1 + i - j];
        if (direct_only) counts[i] = direct;
        else check(counts[i] == direct, "reverse partner enumeration");
    }
    return counts;
}

int main() {
    Wide boundary = 1;
    for (int i = 0; i < 12; ++i) boundary *= 6;
    check(first == boundary + 6 && last_start < 1000000000000ULL, "legal steps are 2 and 6");
    const auto primes = prime_moduli();
    verify_remote_cover(primes);
    const auto phi = totients(primes);
    std::vector<Word> counts(endpoints);
    const std::vector<Word> checks{0, 1, 2, 3, 17213, endpoints / 2, endpoints - 4, endpoints - 1};
    for (Word strip = 0; strip < strips; ++strip) {
        const auto added = strip_counts(strip, primes, checks, false);
        for (Word i = 0; i < endpoints; ++i) counts[i] += added[i];
    }
    Word worst = 0, above = 0;
    for (Word i = 0; i < endpoints; ++i) {
        const Wide t = first + 2 * i, old = first + 2 * worst;
        if (Big(counts[i]) * phi[i] * old * old < Big(counts[worst]) * phi[worst] * t * t)
            worst = i;
        above += Big(400) * 2320 * counts[i] * phi[i] > Big(3) * t * t;
    }
    Wide reverse_worst = 0;
    for (Word strip = 0; strip < strips; ++strip)
        reverse_worst += strip_counts(strip, primes, {worst}, true)[worst];
    check(reverse_worst == counts[worst], "least normalized endpoint");
    const Wide t = first + 2 * worst;
    const Big numerator = Big(2320) * counts[worst] * phi[worst], denominator = Big(3) * t * t;
    check(Big(56) * numerator > denominator, "original-row weight bound");
    check(denominator <= std::numeric_limits<Wide>::max() &&
          numerator <= std::numeric_limits<Wide>::max(), "printable rational");
    std::cout << "starts=" << (last_start - first) / 2 + 1 << " endpoints=" << endpoints
              << " min central count=" << *std::min_element(counts.begin(), counts.end())
              << " above 1/400=" << above << '\n';
    std::cout << "worst T=" << t << " pairs=" << counts[worst] << " phi=" << phi[worst]
              << " R/(TG) strictly above " << Wide(numerator) << "/" << Wide(denominator) << '\n';
    std::cout << "J target=" << j_target << " positions=" << Wide(strips) * strip_width
              << " true=" << counts[(j_target - first) / 2] << " false=0 misses=0\n";
    check(above == endpoints, "threshold at every original endpoint");
}
