// I. Count ordered odd prime pairs with both entries at least 2^exponent.
#include <algorithm>
#include <bit>
#include <charconv>
#include <cstdint>
#include <cstdio>
#include <stdexcept>
#include <string_view>
#include <vector>

using U32 = std::uint32_t;
using U64 = std::uint64_t;

U32 argument(std::string_view value) {
    U32 number = 0;
    auto [end, error] = std::from_chars(value.data(), value.data() + value.size(), number);
    if (error != std::errc{} || end != value.data() + value.size())
        throw std::invalid_argument("expected an unsigned 32-bit integer");
    return number;
}

std::vector<U32> small_primes(U32 maximum) {
    std::vector<U32> primes;
    for (U32 p = 3; U64{p} * p <= maximum; p += 2) {
        bool prime = true;
        for (U32 divisor : primes) {
            if (U64{divisor} * divisor > p)
                break;
            if (p % divisor == 0) {
                prime = false;
                break;
            }
        }
        if (prime)
            primes.push_back(p);
    }
    return primes;
}

std::vector<U64> odd_prime_bits(U32 maximum) {
    const U64 size = (U64{maximum} + 1) / 2;
    std::vector<U64> bits((size + 63) / 64 + 1, ~U64{0});
    bits[0] &= ~U64{1};  // Bit i represents 2i+1.
    const auto primes = small_primes(maximum);
    constexpr U64 segment = U64{1} << 18;
    for (U64 low = 0; low < size; low += segment) {
        const U64 high = std::min(size, low + segment);
        for (U32 p : primes) {
            U64 first = (U64{p} * p - 1) / 2;
            if (first >= high)
                break;
            if (first < low)
                first += ((low - first + p - 1) / p) * p;
            for (U64 i = first; i < high; i += p)
                bits[i / 64] &= ~(U64{1} << (i % 64));
        }
    }
    return bits;
}

U64 read_word(const std::vector<U64>& bits, U64 start) {
    const U32 shift = start % 64;
    const U64 low = bits[start / 64] >> shift;
    return shift == 0 ? low : low | (bits[start / 64 + 1] << (64 - shift));
}

U64 reverse_word(U64 word) {
    constexpr U64 m1 = 0x5555555555555555ULL;
    constexpr U64 m2 = 0x3333333333333333ULL;
    constexpr U64 m4 = 0x0f0f0f0f0f0f0f0fULL;
    constexpr U64 m8 = 0x00ff00ff00ff00ffULL;
    constexpr U64 m16 = 0x0000ffff0000ffffULL;
    word = ((word >> 1) & m1) | ((word & m1) << 1);
    word = ((word >> 2) & m2) | ((word & m2) << 2);
    word = ((word >> 4) & m4) | ((word & m4) << 4);
    word = ((word >> 8) & m8) | ((word & m8) << 8);
    word = ((word >> 16) & m16) | ((word & m16) << 16);
    return (word >> 32) | (word << 32);
}

U64 count_pairs(const std::vector<U64>& bits, U32 target, U32 exponent) {
    const U64 center = target / 2 - 1;
    const U64 first = U64{1} << (exponent - 1);
    if (2 * first > center)
        return 0;
    const U64 last = center - first;
    U64 count = 0;
    U64 i = first;
    for (; i + 63 <= last; i += 64) {
        const U64 left = read_word(bits, i);
        const U64 right = reverse_word(read_word(bits, center - i - 63));
        count += std::popcount(left & right);
    }
    for (; i <= last; ++i) {
        const U64 j = center - i;
        count += (bits[i/64] >> (i%64)) & (bits[j/64] >> (j%64)) & U64{1};
    }
    return count;
}

int main(int argc, char** argv) {
    try {
        if (argc < 3)
            throw std::invalid_argument("usage: count_central_prime_pairs exponent even-target ...");
        const U32 exponent = argument(argv[1]);
        if (exponent < 1 || exponent > 31)
            throw std::invalid_argument("exponent should be between 1 and 31");
        std::vector<U32> targets;
        for (int n = 2; n < argc; ++n) {
            const U32 t = argument(argv[n]);
            if (t < 4 || t % 2 != 0)
                throw std::invalid_argument("each target should be even and at least 4");
            targets.push_back(t);
        }
        const auto bits = odd_prime_bits(*std::max_element(targets.begin(), targets.end()));
        for (U32 target : targets)
            std::printf("%u %llu\n", target, static_cast<unsigned long long>(
                        count_pairs(bits, target, exponent)));
    } catch (const std::exception& error) {
        std::fprintf(stderr, "%s\n", error.what());
        return 1;
    }
}
