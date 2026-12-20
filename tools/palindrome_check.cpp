// Check Muellner and Ryzhikov's Conjecture 15 for binary words up to length 36.
// c++ -O3 -std=c++17 tools/palindrome_check.cpp -o /tmp/palindrome_check
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <string>

constexpr int limit = 36;
using Row = std::array<int, limit + 1>;
struct Search {
    // dp[end][begin] is the maximum palindrome length in [begin, end).
    // Empty intervals have length zero. Appending a digit adds just one row.
    std::array<Row, limit + 1> dp{};
    std::string word;
    Row counts{}, failures{};
    std::array<std::string, limit + 1> first_failure{};

    void append(char digit) {
        word.push_back(digit);
        int n = word.size();
        auto &row = dp[n];
        const auto &previous = dp[n - 1];
        row[n - 1] = 1;
        for (int i = n - 2; i >= 0; --i) {
            int best = std::max(previous[i], row[i + 1]);
            if (word[i] == digit) best = std::max(best, 2 + previous[i + 1]);
            row[i] = best;
        }
    }

    void visit(char digit) {
        append(digit);
        int n = word.size();
        // Each word starting with 0 represents itself and its bitwise complement.
        counts[n] += 2;
        if (4 * dp[n][0] < 3 * (n - 2)) {
            if (!failures[n]) first_failure[n] = word;
            failures[n] += 2;
        }
        if (n < limit) {
            if (n == 1 || word[n - 2] != digit) visit(digit);
            visit(digit == '0' ? '1' : '0');
        }
        word.pop_back();
    }
};

int main() {
    Search example;
    const std::string w = "110110110110110" "100" "110" "100100100100100";
    assert(w.size() == limit && w.find("000") == std::string::npos &&
           w.find("111") == std::string::npos);
    for (char c : w) example.append(c);
    std::cout << "Hughes word " << w << "  maximum " << example.dp[limit][0] << '\n';
    assert(example.dp[limit][0] == 25);

    Search search;
    search.visit('0');
    std::cout << "length   words   violations   first example encountered\n";
    for (int n = 1; n <= limit; ++n) {
        // A word ends in a run of either one or two copies of its final digit.
        if (n >= 3) assert(search.counts[n] == search.counts[n-1] + search.counts[n-2]);
        std::cout << n << "  " << search.counts[n] << "  " << search.failures[n];
        if (search.failures[n]) std::cout << "  " << search.first_failure[n];
        std::cout << '\n';
    }
}
