// Reproduce the two finite searches in Yufeng Liu, Hexagon 2701.01290v1.
// Build with c++ -std=c++17 -O3 tools/power_sums.cpp -o /tmp/power-sums
// Limits are below 2^32. Each product of two reduced residues fits in uint64_t.
#include <array>
#include <cstdint>
#include <string>
#include <iostream>
#include <numeric>
#include <set>

using UInt = std::uint64_t;

struct Question {
    UInt lo, hi, avoid, limit;
    const char* sequence;
};

constexpr Question first{2, 8, 35, 2'100'000'000, "A057490"};
constexpr Question second{3, 10, 26, 2'500'000'000, "A057283"};

UInt power(UInt a, UInt k, UInt mod) {
    UInt result = 1;
    for (a %= mod; k; k >>= 1) {
        if (k & 1) result = result * a % mod;
        a = a * a % mod;
    }
    return result;
}

bool qualifies(const Question& q, UInt k) {
    if (std::gcd(k, q.avoid) != 1) return false;
    UInt sum = 0;
    for (UInt a = q.lo; a <= q.hi; ++a) sum += power(a, k, k);
    return sum % k == 0;
}

bool prime(UInt n) {
    for (UInt i = 2; i*i <= n; ++i)
        if (n % i == 0) return false;
    return n >= 2;
}

// Any prime solution divides the sum of the bases, 35 or 52. The
// coprimality conditions exclude them all. An even k is either excluded
// or fails because there are three odd bases in 2..8. Thus it suffices
// to search k = p*m with p an odd prime and m odd, m >= p. Trying all
// such p covers every composite, possibly more than once.
std::set<UInt> search(const Question& q, UInt bound) {
    std::set<UInt> hits{1};
    for (UInt p = 3; p*p <= bound; p += 2) {
        if (!prime(p) || q.avoid % p == 0) continue;
        // a^(p*m) and a^m agree mod p. Only m modulo p-1 matters,
        // including for p dividing a since both exponents are positive.
        // Update all powers from r to r+2 by multiplying by a squared.
        std::array<UInt, 11> residues{};
        for (UInt a = q.lo; a <= q.hi; ++a) residues[a] = a % p;
        for (UInt r = 1; r < p-1; r += 2) {
            UInt sum = 0;
            for (UInt a = q.lo; a <= q.hi; ++a) {
                sum += residues[a];
                residues[a] = residues[a] * a * a % p;
            }
            if (sum % p) continue;
            // r+(p-1) is the first m >= p in this residue class.
            for (UInt m = r + p-1; m <= bound/p; m += p-1) {
                const UInt k = p*m;
                if (qualifies(q, k)) hits.insert(k);
            }
        }
    }
    return hits;
}

int main(int argc, char** argv) {
    if (argc > 2 || (argc == 2 && std::string(argv[1]) != "--test")) return 2;
    for (const auto& q : {first, second}) {
        std::set<UInt> plain;
        constexpr UInt small = 30'000;
        for (UInt k = 1; k <= small; ++k)
            if (qualifies(q, k)) plain.insert(k);
        if (plain != search(q, small)) return 1;
        if (!qualifies(q, 1) || (q.lo == 2 &&
            (!qualifies(q, 12'317'783) || !qualifies(q, 206'384'837)))) return 1;
        if (argc == 2) continue;
        auto results = search(q, q.limit);
        std::cout << q.sequence << " through " << q.limit << " coprime to " << q.avoid;
        for (auto k : results) std::cout << ' ' << k;
        std::cout << std::endl;
    }
    return 0;
}
