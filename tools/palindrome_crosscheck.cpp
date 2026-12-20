// Cross-check palindrome_check.cpp by generating runs instead of appending digits.
// c++ -O3 -std=c++17 tools/palindrome_crosscheck.cpp -o /tmp/palindrome_crosscheck
#include <bitset>
#include <cassert>
#include <cstdint>
#include <iostream>

using Bits = std::uint64_t;
constexpr int limit = 36;
std::uint64_t tested = 0, violations = 0;

// Longest common subsequence length of the word and its reversal equals the
// longest palindromic subsequence length. In a bit-parallel LCS row a set bit
// marks a column at which the optimum rises by one (Allison and Dix, 1986).
int lcs(Bits word, Bits reverse, int n) {
    const Bits mask = (Bits{1} << n) - 1;
    Bits rises = 0;
    for (Bits i = 1; i <= mask; i <<= 1) {
        const Bits matches = (word & i) ? reverse : (mask ^ reverse);
        const Bits candidates = rises | matches;
        rises = candidates & ~(candidates - ((rises << 1) | 1));
    }
    return std::bitset<limit>(rises).count();
}

void visit(Bits word, Bits reverse, int n, Bits last) {
    ++tested;
    const int best = lcs(word, reverse, n);
    if (4 * best < 3 * (n - 2)) {
        ++violations;
        std::cout << std::bitset<limit>(word).to_string().substr(limit - n)
                  << "  maximum " << best << '\n';
    }
    const Bits next = 1 - last;
    if (n < limit)
        visit((word << 1) | next, reverse | (next << n), n + 1, next);
    if (n + 2 <= limit)
        visit((word << 2) | (3 * next), reverse | ((3 * next) << n), n + 2, next);
}

int main() {
    for (Bits bit = 0; bit < 2; ++bit) {
        visit(bit, bit, 1, bit);
        visit(bit * 3, bit * 3, 2, bit);
    }
    std::cout << tested << " words and " << violations << " violations\n";
    assert(tested == 126491968 && violations == 2);
}
