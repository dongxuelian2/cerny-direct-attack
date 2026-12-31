// Labelled states, unordered sets of distinct transformations, one marked letter.
// Each worker owns whole conjugacy classes of choices for the marked letter.
#include <algorithm>
#include <array>
#include <atomic>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <limits>
#include <numeric>
#include <string>
#include <thread>
#include <vector>

using Bits = std::uint64_t;
constexpr Bits limit = std::numeric_limits<Bits>::max();

template<int N> struct Count {
    static constexpr int pairs = N * (N - 1) / 2;
    static constexpr int words = ((1 << pairs) + 63) / 64;
    using Mask = std::array<Bits, words>;
    using Map = std::array<int, N>;
    static constexpr int multi = pairs + 1;
    static constexpr int strong = multi + N;
    using Counts = std::array<Bits, strong + N>;

    std::vector<Map> maps;
    std::vector<Mask> fixed;
    std::vector<std::pair<int, int>> marked;
    Mask universe{};
    int edge[N][N]{};

    static int code(const Map& a) {
        int j = 0;
        for (int x : a) j = j * N + x;
        return j;
    }

    Count() {
        int bit = 1;
        for (int i = 0; i < N; ++i)
            for (int j = i + 1; j < N; ++j, bit <<= 1)
                edge[i][j] = edge[j][i] = bit;
        assert(bit == (1 << pairs));
        for (int g = 1; g < bit; ++g) universe[g / 64] |= Bits(1) << (g % 64);
        int size = 1;
        for (int i = 0; i < N; ++i) size *= N;
        for (int idx = 0; idx < size; ++idx) {
            int d = idx;
            Map a{};
            for (int i = N - 1; i >= 0; --i, d /= N) a[i] = d % N;
            assert(code(a) == idx);
            maps.push_back(a);
            Mask m{};
            for (int g = 1; g < bit; ++g) {
                bool ok = true;
                for (int i = 0; i < N && ok; ++i)
                    for (int j = i + 1; j < N; ++j)
                        if ((g & edge[i][j]) && !(g & edge[a[i]][a[j]])) {
                            ok = false;
                            break;
                        }
                if (ok) m[g / 64] |= Bits(1) << (g % 64);
            }
            fixed.push_back(m);
        }

        std::vector<bool> seen(size);
        for (int idx = 0; idx < size; ++idx) if (!seen[idx]) {
            Map p{}, b{};
            std::iota(p.begin(), p.end(), 0);
            int multiplicity = 0;
            do {
                for (int q = 0; q < N; ++q) b[p[q]] = p[maps[idx][q]];
                int z = code(b);
                if (!seen[z]) {
                    seen[z] = true;
                    ++multiplicity;
                }
            } while (std::next_permutation(p.begin(), p.end()));
            marked.emplace_back(idx, multiplicity);
        }
        int total = 0;
        for (auto [id, weight] : marked) total += weight;
        assert(total == size);
    }

    static bool intersects(const Mask& a, const Mask& b) {
        for (int j = 0; j < words; ++j)
            if (a[j] & b[j]) return true;
        return false;
    }

    bool multipartite(const Mask& family) const {
        // The largest preserved graph contains every other one.
        int j = words-1;
        while (j >= 0 && !family[j]) --j;
        assert(j >= 0);
        int g = 64*j;
        for (Bits x = family[j]; x > 1; x >>= 1) ++g;
        assert(g > 0 && g < (1 << pairs));
        for (int x = 0; x < N; ++x)
            for (int y = x+1; y < N; ++y)
                if (!(g & edge[x][y]))
                    for (int z = 0; z < N; ++z)
                        if (bool(g & edge[x][z]) != bool(g & edge[y][z])) return false;
        return true;
    }

    // Each witness set consists of graphs preserved by every chosen letter
    // except its owner and violated by that owner.
    struct Search {
        const Count& c;
        Counts counts{};
        std::array<Mask, pairs + 1> common{};
        std::array<std::array<Mask, pairs + 1>, pairs + 1> witness{};
        std::array<std::vector<int>, pairs + 1> choices{};
        std::array<int, pairs + 1> chosen{};

        void equality_case() {
            for (int u = 0; u < N-1; ++u)
                if (!c.multipartite(witness[N-1][u])) return;
            int p = 0;
            std::array<int, N> reach{};
            for (int x = 0; x < N; ++x) reach[x] = 1 << x;
            int max_moved = 0;
            for (int u = 0; u < N-1; ++u) {
                const Map& a = c.maps[chosen[u]];
                int image = 0, moved = 0;
                for (int x = 0; x < N; ++x) {
                    image |= 1 << a[x];
                    reach[x] |= 1 << a[x];
                    moved += x != a[x];
                }
                max_moved = std::max(max_moved, moved);
                p += image == (1 << N)-1;
            }
            for (int z = 0; z < N; ++z)
                for (int x = 0; x < N; ++x)
                    if (reach[x] & (1 << z)) reach[x] |= reach[z];
            bool sc = std::all_of(reach.begin(), reach.end(),
                                  [](int v) { return v == (1 << N)-1; });
            if (N >= 4 && p == 0) assert(max_moved == 1);
            if (N >= 4 && sc) assert(2*p >= N-2);
            assert(counts[multi+p] < limit && counts[strong+p] < limit);
            ++counts[multi+p];
            if (sc) ++counts[strong+p];
        }

        void append(int k, int i) {
            const int a = choices[k][i];
            chosen[k] = a;
            const Mask& m = c.fixed[a];
            const Mask& old = common[k];
            Mask& now = common[k+1];
            auto& sets = witness[k+1];
            Bits live = 0, lost = 0;
            for (int j = 0; j < words; ++j) {
                live |= now[j] = old[j] & m[j];
                lost |= sets[k][j] = old[j] & ~m[j];
            }
            if (!lost) return;
            for (int u = 0; u < k; ++u) {
                Bits any = 0;
                for (int j = 0; j < words; ++j)
                    any |= sets[u][j] = witness[k][u][j] & m[j];
                if (!any) return;
            }
            assert(k < pairs);
            if (!live) {
                assert(counts[k+1] < limit);
                ++counts[k+1];
                if (k+1 == N-1) equality_case();
                return;
            }
            // The witness-edge injection bounds the final size by 'pairs'.
            if (k + 1 == pairs) return;
            auto& next = choices[k+1];
            next.clear();
            for (int t = i+1; t < int(choices[k].size()); ++t) {
                int b = choices[k][t];
                if (intersects(sets[k], c.fixed[b])) next.push_back(b);
            }
            for (int t = 0; t < int(next.size()); ++t) append(k+1, t);
        }

        Counts run(int a) {
            common[0] = c.universe;
            choices[0].push_back(a);
            for (int b = 0; b < int(c.maps.size()); ++b)
                if (b != a) choices[0].push_back(b);
            append(0, 0);
            return counts;
        }
    };

    void run(int workers) const {
        std::atomic<int> task{0};
        std::vector<Counts> totals(marked.size());
        std::vector<std::thread> pool;
        for (int w = 0; w < workers; ++w) pool.emplace_back([&]() {
            for (;;) {
                int j = task.fetch_add(1);
                if (j >= int(marked.size())) break;
                auto [a, weight] = marked[j];
                Search s{*this};
                auto partial = s.run(a);
                for (int k = 1; k < int(partial.size()); ++k) {
                    assert(partial[k] <= limit / weight);
                    totals[j][k] = partial[k] * weight;
                }
            }
        });
        for (auto& t : pool) t.join();
        std::cout << "n=" << N << " marked_classes=" << marked.size();
        int max_k = 0;
        auto total = [&](int k, int marks) {
            Bits sum = 0;
            for (const auto& row : totals) {
                assert(row[k] <= limit - sum);
                sum += row[k];
            }
            assert(sum % marks == 0);
            return sum / marks;
        };
        for (int k = 1; k <= pairs; ++k) {
            Bits sum = total(k, k);
            if (sum) {
                std::cout << " k" << k << "=" << sum;
                max_k = k;
            }
        }
        assert(max_k == (N == 2 ? 1 : N));
        std::cout << " M=" << max_k << std::endl;
        for (int p = 0; p <= N-2; ++p) {
            Bits all = total(multi+p, N-1), sc = total(strong+p, N-1);
            assert(sc <= all);
            std::cout << "  p=" << p << " multipartite=" << all << " strong=" << sc << '\n';
        }
    }
};

int main(int argc, char** argv) {
    int jobs = argc == 2 ? std::stoi(argv[1]) : 4;
    if (jobs < 1 || jobs > 32 || argc > 2) return 2;
    Count<2>().run(jobs);
    Count<3>().run(jobs);
    Count<4>().run(jobs);
    Count<5>().run(jobs);
}
