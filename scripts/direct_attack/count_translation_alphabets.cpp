// Inclusion-minimal sets of additional singular maps, with all binary
// translations available for free. Normalization uses output translation only.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <vector>

using Mask = std::array<std::uint64_t, 2>;

Mask intersect(const Mask& x, const Mask& y) {
    return {x[0] & y[0], x[1] & y[1]};
}

int weight(const Mask& x) {
    int count = 0;
    for (auto w : x) for (; w; w &= w - 1) ++count;
    return count;
}

template<int N, int Goal> struct TranslationSearch {
    static_assert(N == 4 || N == 8);
    static_assert(Goal >= 1 && Goal < N);
    using Map = std::array<int, N>;
    static constexpr int all = (1 << N) - 1;
    std::vector<Mask> candidates;
    std::array<std::array<Mask, N>, N> witnesses{};
    std::array<std::uint64_t, N> leaves{};
    int tested = 0, eligible = 0;
    int strict = 0, half = 0, boundary = 0;

    // Recover the minimum rank from cliques in the Cayley graph.
    // At orders 4 and 8 the only intermediate ranks are 2 and 4.
    void check_periods(const Map& a, const int (&R)[N], int live) {
        int r = !live ? 1 : live == all-1 ? N : 2;
        if (r == 2)
            for (int i = 1; i < N; ++i) if (live & (1 << i))
                for (int j = 1; j < i; ++j)
                    if ((live & (1 << j)) && (live & (1 << (i ^ j)))) r = 4;
        int reach[N], periods = 0;
        for (int i = 0; i < N; ++i) {
            reach[i] = R[i] | (1 << i);
            if (!i || R[i] == (1 << i)) ++periods;
        }
        for (int j = 0; j < N; ++j)
            for (int i = 0; i < N; ++i)
                if (reach[i] & (1 << j)) reach[i] |= reach[j];
        int s = 0, killed = 0;
        for (int i = 1; i < N; ++i) {
            assert(bool(live & (1 << i)) == !(reach[i] & 1));
            if (reach[i] & 1) {
                ++killed;
                continue;
            }
            for (int j = 1; j < i; ++j)
                if ((reach[i] & (1 << j)) && (reach[j] & (1 << i))) {
                    ++s;
                    break;
                }
        }
        if (r > 4*s) {
            ++strict;
            assert(periods == r);
        }
        if (r == N/2 && 4*killed+4*s <= 4+r) {
            ++half;
            boundary += r == 4*s;
            for (int x = 0; x < N; ++x)
                for (int y = 0; y < N; ++y)
                    assert(a[x ^ y] == (a[x] ^ a[y]));
        }
    }

    Mask graphs(const Map& a) {
        // R[h] marks every difference that a can produce from difference h.
        int R[N]{};
        for (int x = 0; x < N; ++x)
            for (int y = 0; y < x; ++y)
                R[x ^ y] |= 1 << (a[x] ^ a[y]);
        int merged = 1;
        for (;;) {
            int old = merged;
            for (int h = 1; h < N; ++h)
                if (R[h] & merged) merged |= 1 << h;
            if (old == merged) break;
        }
        int live = all ^ merged;
        check_periods(a, R, live);
        if (merged == 1) return {};  // a permutation
        Mask result{};
        for (int U = live; U; U = (U-1) & live) {
            int outputs = 0;
            for (int h = 1; h < N; ++h)
                if (U & (1 << h)) outputs |= R[h];
            if (!(outputs & ~U)) {
                int pos = U >> 1;
                result[pos / 64] |= std::uint64_t(1) << (pos % 64);
            }
        }
        return result;
    }

    void extend(int k, int first, const Mask& common) {
        for (int i = first; i < int(candidates.size()); ++i) {
            const Mask& F = candidates[i];
            Mask next = intersect(common, F);
            if (next == common || weight(next) < Goal - (k+1)) continue;
            bool valid = true;
            for (int j = 0; j < k; ++j) {
                Mask& w = witnesses[k+1][j];
                w = intersect(witnesses[k][j], F);
                if (w == Mask{}) {
                    valid = false;
                    break;
                }
            }
            if (!valid) continue;
            witnesses[k+1][k] = {common[0] ^ next[0], common[1] ^ next[1]};
            if (next == Mask{}) {
                assert(k+1 >= Goal);
                ++leaves[k+1];
            } else if (k+1 < N-1) {
                extend(k+1, i+1, next);
            }
        }
    }

    void run() {
        int limit = 1;
        for (int i = 1; i < N; ++i) limit *= N;
        std::set<Mask> distinct;
        for (int code = 0; code < limit; ++code) {
            int t = code;
            Map a{};
            for (int x = 1; x < N; ++x) {
                a[x] = t % N;
                t /= N;
            }
            ++tested;
            Mask F = graphs(a);
            if (weight(F) >= Goal-1) {
                ++eligible;
                distinct.insert(F);
            }
        }
        candidates.assign(distinct.begin(), distinct.end());
        Mask universe{};
        for (int j = 1; j < (1 << (N-1)); ++j)
            universe[j/64] |= std::uint64_t(1) << (j%64);
        extend(0, 0, universe);
        std::cout << "n=" << N << " normalized=" << tested << " eligible=" << eligible
                  << " signatures=" << candidates.size();
        for (int k = Goal; k < N; ++k) std::cout << " k" << k << "=" << leaves[k];
        std::cout << " strict=" << strict << " half=" << half
                  << " boundary=" << boundary << '\n';
        assert(leaves[Goal] > 0);
        for (int k = Goal+1; k < N; ++k) assert(!leaves[k]);
    }
};

int main() {
    TranslationSearch<4, 2>().run();
    TranslationSearch<8, 4>().run();
}
