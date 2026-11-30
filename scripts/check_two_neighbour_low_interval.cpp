// Exact lower-endpoint test using only the prime coordinates of the T-4 and T+4 tables.
#include <gmp.h>

#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using Word = std::uint32_t;
using Wide = std::uint64_t;
using Big = unsigned __int128;
constexpr Wide first = 2176782342;
constexpr Wide last = first + (1U << 20) + 6;
constexpr Wide number = (last - first) / 2 + 1;
constexpr Wide first_p = (1U << 27) + 1;
constexpr Wide last_p = ((first / 2 - 2) | 1U);
constexpr Wide strip_size = 1U << 20;
constexpr std::array<Wide, 3> checkpoints = {first, first + 524288, last};

void check(bool ok, const char* diagnostic) {
    if (!ok) throw std::runtime_error(diagnostic);
}

std::string digits(Big n) {
    if (n < 10) return std::string(1, static_cast<char>('0' + n));
    return digits(n/10) + static_cast<char>('0' + n%10);
}

Big common_divisor(Big a, Big b) {
    while (b) {
        Big next = a % b;
        a = b;
        b = next;
    }
    return a;
}

std::vector<Word> small_primes() {
    Word bound = 1;
    while (Wide(bound)*bound < last + 4) ++bound;
    std::vector<bool> prime(bound + 1, true);
    std::vector<Word> result;
    for (Word p = 2; p <= bound; ++p) {
        if (!prime[p]) continue;
        result.push_back(p);
        for (Wide v = Wide(p)*p; v <= bound; v += p) prime[v] = false;
    }
    return result;
}

struct OddPrimes {
    Wide low;
    std::vector<std::uint8_t> is_prime;

    OddPrimes(Wide start, Wide stop, const std::vector<Word>& base)
        : low(start), is_prime((stop-start)/2+1, 1) {
        check(start >= 3 && start % 2 && stop % 2, "odd sieve endpoints");
        for (Word p : base) {
            if (p == 2) continue;
            if (Wide(p)*p > stop) break;
            Wide multiple = std::max(Wide(p)*p, ((low+p-1)/p)*p);
            if (!(multiple % 2)) multiple += p;
            for (Wide j = (multiple-low)/2; j < is_prime.size(); j += p) is_prime[j] = 0;
        }
    }

    bool prime(Wide x) const {
        return is_prime[(x-low)/2];
    }

    bool has_neighbour(Wide x) const {
        return prime(x) && (prime(x-4) || prime(x+4));
    }
};

std::vector<Wide> phi_rows(const std::vector<Word>& base) {
    std::vector<Wide> phi(number);
    for (Wide i = 0; i < number; ++i) phi[i] = first+2*i;
    auto rest = phi;
    for (Word p : base) {
        Wide multiple = ((first+p-1)/p)*p;
        if (multiple % 2) multiple += p;
        const Wide step = p == 2 ? 2 : 2*Wide(p);
        for (Wide t = multiple; t <= last; t += step) {
            const Wide i = (t-first)/2;
            phi[i] -= phi[i]/p;
            do { rest[i] /= p; } while (rest[i] % p == 0);
        }
    }
    for (Wide i = 0; i < number; ++i)
        if (rest[i] > 1) phi[i] -= phi[i]/rest[i];
    return phi;
}

std::vector<Word> exact_convolution(const std::vector<Word>& left, const std::vector<Word>& right) {
    // Digits are in base 2^32. Each coefficient is at most left.size(), so no carries.
    check(left.size() <= strip_size && strip_size < (Wide(1) << 32), "digit width");
    mpz_t a, b, c;
    mpz_inits(a, b, c, nullptr);
    mpz_import(a, left.size(), -1, sizeof(Word), 0, 0, left.data());
    mpz_import(b, right.size(), -1, sizeof(Word), 0, 0, right.data());
    mpz_mul(c, a, b);
    std::vector<Word> result(left.size() + right.size(), 0);
    size_t written;
    mpz_export(result.data(), &written, -1, sizeof(Word), 0, 0, c);
    mpz_clears(a, b, c, nullptr);
    check(written < result.size(), "unexpected integer carry");
    const Wide expected = std::accumulate(left.begin(), left.end(), Wide(0))
                        * std::accumulate(right.begin(), right.end(), Wide(0));
    check(std::accumulate(result.begin(), result.end(), Wide(0)) == expected, "convolution mass");
    return result;
}

Wide direct(Wide t, Wide p0, Wide length, const OddPrimes& left, const OddPrimes& right) {
    Wide count = 0;
    for (Wide i = 0; i < length; ++i) {
        const Wide p = p0+2*i, q = t-p;
        if (!left.prime(p) || !right.prime(q)) continue;
        const bool p_seen = right.prime((t-4)-p) || right.prime((t+4)-p);
        const bool q_seen = left.prime((t-4)-q) || left.prime((t+4)-q);
        count += p_seen && q_seen;
    }
    return count;
}

int main() {
    check(first == 2176782336ULL + 6 && first_p % 2 == 1 && last_p % 2 == 1, "window");
    check(2*last_p < first && first-last_p > (1U << 30), "ordered-pair and logarithm bounds");
    const auto base = small_primes();
    const auto phi = phi_rows(base);
    std::vector<Wide> counts(number, 0);
    std::array<Wide, checkpoints.size()> direct_counts{};
    Wide strips = 0;
    for (Wide p0 = first_p; p0 <= last_p; p0 += 2*strip_size) {
        const Wide length = std::min(strip_size, (last_p-p0)/2+1), p1 = p0+2*(length-1);
        const Wide q0 = first-p1, q1 = last-p0;
        const OddPrimes left(p0-4, p1+4, base), right(q0-4, q1+4, base);
        std::vector<Word> a(length), b((q1-q0)/2+1);
        for (Wide i = 0; i < a.size(); ++i) a[i] = left.has_neighbour(p0+2*i);
        for (Wide j = 0; j < b.size(); ++j) b[j] = right.has_neighbour(q0+2*j);
        const auto product = exact_convolution(a, b);
        for (Wide i = 0; i < number; ++i) counts[i] += product[length-1+i];
        for (Wide k = 0; k < checkpoints.size(); ++k)
            direct_counts[k] += direct(checkpoints[k], p0, length, left, right);
        if (++strips % 64 == 0) std::cout << "strips " << strips << std::endl;
    }
    for (Wide k = 0; k < checkpoints.size(); ++k)
        check(counts[(checkpoints[k]-first)/2] == direct_counts[k], "direct off-target table mismatch");
    Wide worst = 0, passes = 0;
    for (Wide i = 0; i < number; ++i) {
        const Wide t = first+2*i, previous = first+2*worst;
        if (Big(counts[i])*phi[i]*previous*previous < Big(counts[worst])*phi[worst]*t*t) worst = i;
        // 2 log(p)log(q) > 2*27*30*(56/81)^2 = 62720/81.
        passes += Big(400)*62720*counts[i]*phi[i] > Big(81)*t*t;
    }
    const Wide target = first+2*worst;
    Wide independent = 0;
    for (Wide p0 = first_p; p0 <= last_p; p0 += 2*strip_size) {
        const Wide length = std::min(strip_size, (last_p-p0)/2+1), p1 = p0+2*(length-1);
        const OddPrimes left(p0-4, p1+4, base), right(target-p1-4, target-p0+4, base);
        independent += direct(target, p0, length, left, right);
    }
    check(independent == counts[worst], "direct count at worst endpoint");
    const Big num = Big(62720)*counts[worst]*phi[worst], den = Big(81)*target*target;
    check(Big(265) * num > den && passes == number, "two-table weight bound");
    const Big gcd = common_divisor(num, den);
    std::cout << "starts " << ((1U<<19)+1) << " endpoints " << number << " strips " << strips
              << " pass /400 " << passes << " minimum_pairs " << *std::min_element(counts.begin(), counts.end())
              << "\nworst " << target << " phi " << phi[worst] << " pairs " << independent
              << " exact_lower " << digits(num/gcd) << "/" << digits(den/gcd) << "\n";
}
