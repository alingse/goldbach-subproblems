// Count pairs from T-4 and T+4, or count original pairs directly with --original.
// E's finite interval certificate, with J's radix-two transform. No input files.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <stdexcept>
#include <string_view>
#include <vector>

using Word = std::uint32_t;
using Wide = std::uint64_t;
using Big = unsigned __int128;
constexpr Word field = 998244353;
constexpr Wide first = 2176782336ULL + 6; // 6^12 + 6
constexpr int span = 1 << 20;
constexpr int last_index = (span + 6) / 2;
constexpr int width = 1 << 21;           // number of odd first coordinates per strip
constexpr int transform_size = 1 << 23;
constexpr Wide last = first + 2*last_index;

void require(bool ok, const char* message) {
    if (!ok) throw std::runtime_error(message);
}

Word power(Word base, Word exponent) {
    Word result = 1;
    while (exponent) {
        if (exponent & 1) result = Wide(result)*base % field;
        base = Wide(base)*base % field;
        exponent >>= 1;
    }
    return result;
}

void transform(std::vector<Word>& a, Word root) {
    const int n = static_cast<int>(a.size());
    for (int i = 1, j = 0; i < n; ++i) {
        int bit = n / 2;
        while (j & bit) { j ^= bit; bit /= 2; }
        j ^= bit;
        if (i < j) std::swap(a[i], a[j]);
    }
    for (int length = 2; length <= n; length *= 2) {
        const Word step = power(root, n/length);
        const int half = length/2;
        for (int start = 0; start < n; start += length) {
            Word phase = 1;
            for (int i = start; i < start+half; ++i) {
                const Word left = a[i], right = Wide(phase)*a[i+half] % field;
                a[i] = left + right < field ? left + right : left + right - field;
                a[i+half] = left >= right ? left - right : left + field - right;
                phase = Wide(phase)*step % field;
            }
        }
    }
}

std::vector<unsigned> base_primes() {
    unsigned bound = 1;
    while (Wide(bound)*bound <= last+4) ++bound;
    std::vector<bool> sieve(bound+1, true);
    std::vector<unsigned> primes;
    for (unsigned p = 2; p <= bound; ++p) {
        if (!sieve[p]) continue;
        primes.push_back(p);
        for (Wide i = Wide(p)*p; i <= bound; i += p) sieve[i] = false;
    }
    return primes;
}

struct OddSegment {
    Wide low, high;
    std::vector<std::uint8_t> prime;

    OddSegment(Wide start, Wide end, const std::vector<unsigned>& divisors)
        : low(start), high(end), prime((end-start)/2+1, 1) {
        require(start > 2 && start % 2 && end % 2, "invalid odd segment");
        for (unsigned p : divisors) {
            if (p == 2) continue;
            if (Wide(p)*p > high) break;
            Wide multiple = std::max(Wide(p)*p, ((low+p-1)/p)*p);
            if (multiple % 2 == 0) multiple += p;
            for (Wide x = multiple; x <= high; x += 2*p) prime[(x-low)/2] = 0;
        }
    }

    bool contains_prime(Wide x) const {
        return x >= low && x <= high && x % 2 && prime[(x-low)/2];
    }

    bool has_neighbour(Wide x) const {
        return contains_prime(x) && (contains_prime(x-4) || contains_prime(x+4));
    }
};

// Build the two actual off-target row tables by enumerating their first
// coordinate, project both columns, then reflect the recorded vertices at T.
Word direct_projection(Wide target, const OddSegment& left, const OddSegment& right) {
    std::vector<std::uint8_t> left_seen(left.prime.size()), right_seen(right.prime.size());
    for (Wide x = left.low; x <= left.high; x += 2) {
        if (!left.contains_prime(x)) continue;
        for (Wide sum : {target-4, target+4}) {
            const Wide y = sum-x;
            if (right.contains_prime(y)) {
                left_seen[(x-left.low)/2] = 1;
                right_seen[(y-right.low)/2] = 1;
            }
        }
    }
    Word count = 0;
    for (Wide p = left.low+4; p <= left.high-4; p += 2) {
        const Wide q = target-p;
        require(q >= right.low+4 && q <= right.high-4, "partner outside counted interval");
        count += left_seen[(p-left.low)/2] && right_seen[(q-right.low)/2];
    }
    return count;
}

Word direct_original(Wide target, const OddSegment& left, const OddSegment& right) {
    Word count = 0;
    for (Wide p = left.low+4; p <= left.high-4; p += 2)
        count += left.contains_prime(p) && right.contains_prime(target-p);
    return count;
}

std::vector<Wide> totients(const std::vector<unsigned>& primes) {
    std::vector<Wide> phi(last-first+1), rest;
    std::iota(phi.begin(), phi.end(), first);
    rest = phi;
    for (unsigned p : primes) {
        for (Wide x = ((first+p-1)/p)*p; x <= last; x += p) {
            const auto i = x-first;
            phi[i] -= phi[i]/p;
            do { rest[i] /= p; } while (rest[i] % p == 0);
        }
    }
    for (size_t i = 0; i < rest.size(); ++i)
        if (rest[i] > 1) phi[i] -= phi[i]/rest[i];
    return phi;
}

Wide left_start(int strip) {
    const Wide near_third = first/3;
    return (near_third | 1ULL) + 2*Wide(width)*strip;
}

void make_strip(int strip, Word root, const std::vector<unsigned>& primes,
                std::vector<Word>& counts, const std::set<int>& direct_indices,
                bool original) {
    const Wide p0 = left_start(strip), p1 = p0 + 2*Wide(width-1);
    const Wide q0 = first-p1, q1 = last-p0;
    require(p0 > (1ULL<<29) && q0 > (1ULL<<30), "logarithm lower bounds");
    require(4*p0 >= last && 2*p1 < first && p1+4 < q0-4, "central strips disjoint");
    OddSegment left(p0-4, p1+4, primes), right(q0-4, q1+4, primes);
    std::vector<Word> a(transform_size), b(transform_size);
    const auto indicator = original ? &OddSegment::contains_prime : &OddSegment::has_neighbour;
    for (int i = 0; i < width; ++i) a[i] = (left.*indicator)(p0+2*i);
    for (int j = 0; j < width+last_index; ++j) b[j] = (right.*indicator)(q0+2*j);
    const Wide mass = std::accumulate(a.begin(), a.end(), Wide(0))
                    * std::accumulate(b.begin(), b.end(), Wide(0));
    transform(a, root);
    transform(b, root);
    for (int i = 0; i < transform_size; ++i) a[i] = Wide(a[i])*b[i] % field;
    transform(a, power(root, field-2));
    const Word inverse_size = power(transform_size, field-2);
    for (Word& v : a) v = Wide(v)*inverse_size % field;
    require(std::accumulate(a.begin(), a.end(), Wide(0)) == mass, "convolution mass");
    const auto direct = original ? direct_original : direct_projection;
    for (int index : direct_indices)
        require(a[width-1+index] == direct(first+2*index, left, right),
                "literal row count disagrees");
    for (int i = 0; i <= last_index; ++i) counts[i] += a[width-1+i];
}

int main(int argc, char** argv) {
    const bool original = argc == 2 && std::string_view(argv[1]) == "--original";
    if (argc > 1 && !original) {
        std::cerr << "Usage: " << argv[0] << " [--original]\n";
        return 2;
    }
    const int strips = original ? 2 : 8;
    require(2*width+last_index-1 <= transform_size && width < field, "nonwrapping length/count");
    require((field-1) % transform_size == 0, "field length");
    for (Word p = 2; p <= field/p; ++p) require(field % p != 0, "field must be prime");
    const Word root = power(3, (field-1)/transform_size);
    require(power(root, transform_size) == 1 && power(root, transform_size/2) != 1, "root order");
    Wide sixth_power_twelve = 1;
    for (int i = 0; i < 12; ++i) sixth_power_twelve *= 6;
    require(first-6 == sixth_power_twelve && last < 1000000000000ULL, "legal step range");
    const auto primes = base_primes();
    const auto phi = totients(primes);
    std::vector<Word> counts(last_index+1);
    const std::set<int> direct_indices = {0, 1, 2, 3, 17213, last_index/2, last_index-3, last_index};
    for (int strip = 0; strip < strips; ++strip)
        make_strip(strip, root, primes, counts, direct_indices, original);

    // Each counted pair contributes both orders, each with log p log q
    // > 29*30*(2/3)^2. Thus R(T) > 2320*count/3.
    Word min_count = *std::min_element(counts.begin(), counts.end());
    int worst = 0, well_above_upper = 0, well_above_lower = 0, starts_above_lower = 0;
    for (int i = 0; i <= last_index; ++i) {
        const Wide target = first+2*i;
        const Wide previous = first+2*worst;
        if (Big(counts[i])*phi[2*i]*previous*previous
                < Big(counts[worst])*phi[2*worst]*target*target) worst = i;
        const Big num = Big(2320)*counts[i]*phi[2*i];
        const Big den = Big(3)*target*target;
        const unsigned threshold = original ? 400 : 8664;
        require(Big(threshold)*num > den, "normalized weight certificate below threshold");
        well_above_upper += 11000*num > den;
        well_above_lower += 400*num > den;
        if (i <= span/2 && 400*num > den) ++starts_above_lower;
        require(Big(90000)*2320*counts[i] > Big(9)*target, "parent working threshold");
    }
    const auto direct = original ? direct_original : direct_projection;
    Wide direct_worst = 0;
    for (int strip = 0; strip < strips; ++strip) {
        const Wide p0 = left_start(strip), p1 = p0+2*Wide(width-1);
        OddSegment left(p0-4, p1+4, primes), right(first-p1-4, last-p0+4, primes);
        direct_worst += direct(first+2*worst, left, right);
    }
    require(direct_worst == counts[worst], "least normalized member differs");
    std::cout << "mode=" << (original ? "original" : "two-nearby")
              << " first=" << first << " last_start=" << first+span << " last_target=" << last
              << " starts=" << span/2+1 << " targets=" << counts.size() << " strips=" << strips
              << " ntt_length=" << transform_size << " min_count=" << min_count << '\n';
    std::cout << "minimum_R_over_TG_certificate at=" << first+2*worst
              << " count=" << counts[worst] << " phi=" << phi[2*worst]
              << " targets_above_1/11000=" << well_above_upper
              << " targets_above_1/400=" << well_above_lower
              << " literal_row_checks=" << strips*(direct_indices.size()+1) << '\n';
    if (original)
        std::cout << "true_lower_endpoints_at_or_below_1/400=" << span/2+1-starts_above_lower
                  << " out_of=" << span/2+1
                  << " true_endpoints_at_or_below_1/400=" << counts.size()-well_above_lower
                  << " out_of=" << counts.size() << '\n';
}
