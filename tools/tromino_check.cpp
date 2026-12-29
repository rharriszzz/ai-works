// Independent audit of the finite enumeration in Lemma 3.2, Hexagon 2612.10731v1.
// Compile with c++ -std=c++20 -O3 tools/tromino_check.cpp -o /tmp/tromino-check
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <vector>

using Board = std::uint64_t;
constexpr Board cell(int x, int y) { return Board(1) << (8*y+x); }
constexpr Board top = 255, left = 0x0101010101010101ULL;
std::array<std::vector<Board>,64> through;
std::unordered_map<Board,bool> memo;
Board required;

// Every tile chosen here must include one as-yet-uncovered marked cell.
// Stopping once there are none left also permits partial packings.
// The mark mask stays fixed while a memo table is populated.
bool covers(Board free) {
    const Board todo = free & required;
    if (!todo) return true;
    if (auto it = memo.find(free); it != memo.end()) return it->second;
    const int pivot = std::countr_zero(todo);
    for (Board tile : through[pivot])
        if ((free & tile) == tile && covers(free ^ tile))
            return memo[free] = true;
    return memo[free] = false;
}

std::vector<Board> reservations(int e) {
    const std::array<Board,4> a{cell(3,0),cell(0,3),cell(7,3),cell(3,7)};
    const std::array<Board,4> b{cell(4,0),cell(0,4),cell(7,4),cell(4,7)};
    std::vector<Board> result{0};
    for (int side=e; side<4; ++side) {
        const auto count=result.size();
        for (std::size_t i=0; i<count; ++i) {
            result.push_back(result[i] | a[side]);
            result.push_back(result[i] | a[side] | b[side]);
        }
    }
    return result;
}

int main() {
    int placements=0;
    for (int y=0; y<7; ++y) for (int x=0; x<7; ++x) {
        Board square=cell(x,y)|cell(x+1,y)|cell(x,y+1)|cell(x+1,y+1);
        for (Board miss=square; miss; miss&=miss-1) {
            const Board tile=square ^ (miss & -miss);
            ++placements;
            for (Board q=tile; q; q&=q-1) through[std::countr_zero(q)].push_back(tile);
        }
    }
    if (placements!=196) return 1;
    const std::array<Board,3> marks{cell(0,0),top,top|left|cell(1,1)};
    const std::array<Board,3> holes{cell(0,0)|cell(1,0)|cell(0,1),
        top|cell(0,1)|cell(7,1),top|left|cell(7,1)|cell(1,7)};
    std::cout << "Sides   masks   retained   tests   failures\n";
    for (int e=0; e<=2; ++e) {
        memo.clear();
        required=marks[e];
        std::vector<Board> kept;
        int masks=0, tests=0, failures=0;
        for (Board h=holes[e];; h=(h-1)&holes[e]) {
            ++masks;
            if (covers(~h)) kept.push_back(h);
            if (!h) break;
        }
        memo.clear();
        required=~Board(0);
        auto edges=reservations(e);
        for (Board h: kept) for (Board p: edges) {
            Board rest=~(h|p);
            if (std::popcount(rest)%3) continue;
            ++tests;
            if (!covers(rest)) ++failures;
        }
        std::cout << e << "   " << masks << "   " << kept.size() << "   "
                  << tests << "   " << failures << std::endl;
        if (failures || kept.size()!=std::array<unsigned,3>{7,780,86788}[e]
            || tests!=std::array<int,3>{189,7020,260364}[e]) return 1;
    }
    // Negative control from section 3.3. Dropping the extra mark breaks the lemma.
    const Board six = cell(3,0)|cell(5,0)|cell(7,0)|cell(0,3)|cell(0,5)|cell(0,7);
    const Board free = ~(top|left) | six;
    required=top|left; memo.clear();
    if (!covers(free)) return 1;
    required=marks[2]; memo.clear();
    if (covers(free)) return 1;
    required=~Board(0); memo.clear();
    if (covers(free ^ cell(7,3))) return 1;
    std::cout << "Negative control passed. Six exposed cells coverable, extra mark isolated, 54 cells untileable.\n";
}
