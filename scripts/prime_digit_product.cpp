// Multiply two 0/1 polynomials as exact GMP integers and emit selected coefficients.
#include <gmp.h>
#include <cstdint>
#include <cstdio>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using Word = std::uint32_t;

static std::uint64_t read_digits(mpz_t value, std::size_t length) {
    std::vector<unsigned char> bytes(length);
    if (std::fread(bytes.data(), 1, length, stdin) != length)
        throw std::runtime_error("missing sieve digits");
    std::vector<Word> words(bytes.begin(), bytes.end());
    for (Word digit : words)
        if (digit > 1) throw std::runtime_error("non-binary sieve digit");
    mpz_import(value, length, -1, sizeof(Word), 0, 0, words.data());
    return std::accumulate(words.begin(), words.end(), std::uint64_t(0));
}

int main(int argc, char **argv) {
    if (argc != 5) return 2;
    const std::size_t left = std::stoull(argv[1]), right = std::stoull(argv[2]);
    const std::size_t offset = std::stoull(argv[3]), count = std::stoull(argv[4]);
    if (!left || !right || left >= (1ULL << 32) || offset + count > left + right - 1)
        return 2;
    mpz_t a, b, c;
    mpz_inits(a, b, c, nullptr);
    const auto left_sum = read_digits(a, left);
    const auto right_sum = read_digits(b, right);
    if (std::fgetc(stdin) != EOF) return 3;
    mpz_mul(c, a, b);
    std::vector<Word> product(left + right, 0);
    std::size_t written;
    mpz_export(product.data(), &written, -1, sizeof(Word), 0, 0, c);
    mpz_clears(a, b, c, nullptr);
    if (written >= product.size() ||
        std::accumulate(product.begin(), product.end(), std::uint64_t(0)) != left_sum * right_sum)
        return 4;
    return std::fwrite(product.data() + offset, sizeof(Word), count, stdout) == count ? 0 : 5;
}
