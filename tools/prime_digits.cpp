// Independent count for Appendix B of https://hexagonmath.org/2612.03753v1.
// Build with c++ -O2 -std=c++17 tools/prime_digits.cpp -o prime-digits
#include <array>
#include <iostream>
#include <vector>

int main() {
    constexpr int limit = 1 << 27; // 8^9, exclusive
    std::vector<bool> composite(limit);
    for (int p = 2; p * p < limit; ++p)
        if (!composite[p])
            for (int x = p * p; x < limit; x += p) composite[x] = true;

    // Output columns: base, k, zero-free primes of length k, cumulative
    // totals for each omitted digit 0, 1, ..., base - 1 (no zero padding).
    constexpr int lengths[] = {11, 10, 9, 9};
    for (int b = 5; b <= 8; ++b) {
        std::array<int, 8> absent{};
        int first = 1;
        for (int k = 1; k <= lengths[b - 5]; ++k) {
            const int past = first * b;
            const int before = absent[0];
            for (int p = first; p < past; ++p) {
                if (p < 2 || composite[p]) continue;
                unsigned mask = 0;
                for (int x = p; x > 0; x /= b) mask |= 1u << (x % b);
                for (int d = 0; d < b; ++d)
                    if (!(mask & (1u << d))) ++absent[d];
            }
            std::cout << b << ' ' << k << ' ' << absent[0] - before;
            for (int d = 0; d < b; ++d) std::cout << ' ' << absent[d];
            std::cout << '\n';
            first = past;
        }
    }
}
