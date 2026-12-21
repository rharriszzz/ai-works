// Independent check of Vamshi Jandhyala's 697 by 611 result, Hexagon 2612.05432v1.
// Input: one planar_code stream from plantri 5.8 -qc2m2 N, 4 <= N <= 17.
// See reports/afternoon-2026-12-21.md for the network argument and commands.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <utility>
using namespace std;

static void require(bool ok) {
    if (!ok) {
        cerr << "Unexpected graph, stream or arithmetic result\n";
        exit(1);
    }
}

constexpr int W = 697, H = 611;
static void check_layout() {
    // Lower-left x,y and side from Jandhyala (CC BY 4.0), anc/paper/make_fig.py
    // https://hexagonmath.org/2612.05432v1, https://creativecommons.org/licenses/by/4.0/
    static bool covered[H][W];
    const int squares[][3] = {
        {0,0,371}, {371,0,326}, {371,326,41}, {412,326,285},
        {371,367,4}, {375,367,37}, {0,371,240}, {240,371,68},
        {308,371,34}, {342,371,33}, {342,404,35}, {377,404,35},
        {308,405,34}, {240,439,172}
    };
    for (const auto &[x,y,s] : squares)
        for (int j=y; j<y+s; ++j)
            for (int i=x; i<x+s; ++i) {
                require(j<H && i<W && !covered[j][i]);
                covered[j][i]=true;
            }
    for (auto &row : covered) for (bool cell : row) require(cell);
}

// Matrix-tree theorem. Bareiss elimination on the reduced Laplacian.
// Each minor is bounded by 2^15 (at most 15 unit edges).
using Matrix = array<array<long long,8>,8>;
static long long trees(Matrix a, int size) {
    long long prev=1;
    for (int k=0; k<size-1; ++k) {
        const auto pivot=a[k][k];
        require(pivot>0);
        for (int i=k+1; i<size; ++i)
            for (int j=k+1; j<size; ++j) {
                auto v=a[i][j]*pivot-a[i][k]*a[k][j];
                require(v%prev==0);
                a[i][j]=v/prev;
            }
        prev=pivot;
    }
    return a[size-1][size-1];
}

static int candidates(int n) {
    int degree[17]={}, next[17][17]={}, adj[17][17];
    for (int v=0; v<n; ++v) {
        while (int b=getchar()) {
            require(b>0 && b<=n && b-1!=v && degree[v]<n-1);
            adj[v][degree[v]++]=b-1;
        }
        require(degree[v]>=2);
        for (int i=0; i<degree[v]; ++i)
            next[v][adj[v][i]]=1+adj[v][(i+1)%degree[v]];
    }
    int color[17]={}, queue[17]={}, end=1, positive=1;
    color[0]=1;
    for (int i=0; i<end; ++i) {
        int v=queue[i];
        for (int j=0; j<degree[v]; ++j) {
            int w=adj[v][j];
            if (!color[w]) {
                color[w]=-color[v];
                positive+=color[w]==1;
                queue[end++]=w;
            }
            require(color[w]==-color[v]);
        }
    }
    require(end==n);
    // Draw a diagonal in every face joining the smaller color class.
    // Choosing the dual network only exchanges width and height.
    int chosen=positive<=n/2 ? 1 : -1;
    int id[17], count=0;
    for (int v=0; v<n; ++v) if (color[v]==chosen) id[v]=count++;
    require(count>=2 && count<=8);
    pair<int,int> edges[15];
    Matrix lap{};
    int m=0;
    auto change=[&](int a,int b,int sign) {
        lap[a][a]+=sign; lap[b][b]+=sign;
        lap[a][b]-=sign; lap[b][a]-=sign;
    };
    for (int v=0; v<n; ++v) if (color[v]==chosen)
        for (int j=0; j<degree[v]; ++j) {
            int w=adj[v][j], u=next[w][v]-1;
            require(u>=0 && color[u]==chosen && u!=v);
            int t=next[u][w]-1;
            require(t>=0 && next[t][u]==v+1 && next[v][t]==w+1);
            if (v<u) {
                require(m<15);
                edges[m++]={id[v],id[u]};
                change(id[v],id[u],1);
            }
        }
    require(m==n-2);
    // With the pole edge present, its effective resistance is the
    // fraction of spanning trees using it, H/(W+H) or W/(W+H).
    auto total=trees(lap,count-1);
    require(total>0);
    if (total%(W+H)) return 0; // W and H are coprime
    int hits=0;
    for (int i=0; i<m; ++i) {
        auto [a,b]=edges[i];
        change(a,b,-1);
        auto without=trees(lap,count-1);
        change(a,b,1);
        if (without*(W+H)==total*W || without*(W+H)==total*H) ++hits;
    }
    return hits;
}

int main() {
    check_layout();
    for (char c : ">>planar_code<<") if (c) require(getchar()==c);
    int n=getchar(), graphs=0, hits=0;
    require(n>=4 && n<=17);
    for (int b=n; b!=EOF; b=getchar()) {
        require(b==n);
        hits+=candidates(n);
        ++graphs;
    }
    require(!ferror(stdin) && graphs>0);
    cout << n-3 << " squares, " << graphs << " graphs, " << hits << " matching poles\n";
    require(n==17 ? hits>0 : hits==0);
}
