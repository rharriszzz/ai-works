// Exhaustively check the six finite schedules in Christopher Nelson,
// https://hexagonmath.org/2612.11452v1 §§2–4. Only the starting numbers come
// from the paper. Build with c++ -std=c++20 -O3 tools/round_tables.cpp -o /tmp/tables
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using Table = std::array<uint16_t, 16>;
constexpr Table seed[] = {
    {11, 15, 23, 24, 27, 33, 42, 43, 65, 69, 89, 90, 93, 95, 104, 123},
    {3, 18, 20, 32, 47, 63, 70, 75, 76, 77, 86, 101, 108, 110, 112, 120},
    {4, 7, 28, 31, 44, 45, 51, 53, 55, 62, 64, 74, 80, 83, 87, 106},
    {6, 12, 14, 17, 34, 40, 48, 50, 67, 68, 71, 82, 85, 92, 100, 115},
    {19, 25, 30, 36, 37, 41, 58, 59, 72, 88, 107, 118, 122, 125, 127, 128},
    {2, 5, 10, 21, 26, 38, 39, 46, 54, 78, 79, 84, 94, 96, 109, 121},
    {1, 52, 56, 60, 61, 66, 81, 91, 98, 103, 105, 113, 116, 117, 124, 126},
    {8, 9, 13, 16, 22, 29, 35, 49, 57, 73, 97, 99, 102, 111, 114, 119},
};

// Multiplication of three-bit colours modulo X^3 + X + 1.
int product(int a, int b) {
    int out = 0;
    while (b) {
        if (b & 1) out ^= a;
        b >>= 1;
        a <<= 1;
        if (a & 8) a ^= 11;
    }
    return out;
}

// Cover the groups other than the one containing the absentee. Each
// position uses a different nonzero slope modulo the prime q.
template<class Emit>
void across_groups(int q, int absent_group, int local, Emit emit) {
    const int s = (local - 1) / 8, u = (local - 1) % 8;
    auto guest = [&](int displacement, int label, int colour) {
        int g = (absent_group + q * q + displacement) % q;
        return 1 + 128 * g + 8 * label + colour;
    };
    if (!s) {
        for (int l = 0; l < 8; ++l)
            for (int t = 1; t < q; ++t) {
                Table table;
                for (int a = 0; a < 16; ++a)
                    table[a] = guest((a + 1) * t, a, product(a / 2, u) ^ l);
                emit(table);
            }
        return;
    }
    const int w = s / 2, r = s % 2, delta = r ? w : u;
    for (int side : {0, 1}) {
        std::array<int, 8> labels, colours;
        int pos = 0;
        for (int a = 0; a < 16; ++a) {
            if (std::popcount(unsigned(s & a)) % 2 != side) continue;
            labels.at(pos) = a;
            colours[pos] = r ? product(a / 2, u)
                             : product(pos & ~1, u) ^ ((a & 1) ? w : 0);
            ++pos;
        }
        for (int l = 0; l < 8; ++l) {
            if (l > (l ^ delta)) continue;
            // With two identical projected colours, ±t make the same table.
            for (int t = 1; t <= (delta ? q - 1 : (q - 1) / 2); ++t) {
                Table table;
                for (int h = 0; h < 8; ++h) {
                    int shift = (h + 1) * t, z = colours[h] ^ l;
                    table[2*h] = guest(shift, labels[h], z);
                    table[2*h+1] = guest(-shift, labels[h], z ^ delta);
                }
                emit(table);
            }
        }
    }
}

void check(int q) {
    const int n = 128 * q + 1;
    std::vector<Table> tables;
    tables.reserve(n * (n - 1) / 16);
    std::vector<uint8_t> counts(n * n);
    std::vector<int> last(n, -1);
    // Guest zero is shared by all groups. In round zero, all groups
    // use the unshifted seed. Otherwise exactly one group uses the seed.
    for (int absent = 0; absent < n; ++absent) {
        int seated = 0;
        auto emit = [&](Table table) {
            std::sort(table.begin(), table.end());
            for (int i = 0; i < 16; ++i) {
                int x = table[i];
                if (x >= n || x == absent || last[x] == absent)
                    throw std::runtime_error("Invalid guest or duplicate seat");
                last[x] = absent;
                ++seated;
                for (int j = 0; j < i; ++j)
                    if (++counts[table[j] * n + x] > 15)
                        throw std::runtime_error("Too many meetings");
            }
            tables.push_back(table);
        };
        int local = absent ? (absent - 1) % 128 + 1 : 0;
        int group = (absent - local) / 128;
        for (int g = group; g < (absent ? group + 1 : q); ++g)
            for (auto table : seed) {
                for (auto &x : table) {
                    x = (x + local) % 129;
                    if (x) x += 128 * g;
                }
                emit(table);
            }
        if (absent && q > 1) across_groups(q, group, local, emit);
        if (seated != n - 1) throw std::runtime_error("Missing seat");
    }
    for (int x = 0; x < n; ++x)
        for (int y = x + 1; y < n; ++y)
            if (counts[x * n + y] != 15) throw std::runtime_error("Missing meeting");
    std::sort(tables.begin(), tables.end());
    if (std::adjacent_find(tables.begin(), tables.end()) != tables.end())
        throw std::runtime_error("Repeated table");
    std::cout << n << " rounds, " << tables.size() << " distinct tables, "
              << n * (n - 1) / 2 << " pairs meet 15 times each\n";
}

int main() {
    for (int q : {1, 17, 19, 23, 29, 47}) check(q);
}
