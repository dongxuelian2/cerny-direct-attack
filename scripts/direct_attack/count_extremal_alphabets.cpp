// Search all sufficiently large inclusion-minimal synchronizing alphabets.
// Branch on a graph which a future letter must fail to preserve.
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
#include <utility>
#include <vector>

using Graph = std::uint16_t;
using Family = std::vector<Graph>;
using Indices = std::vector<int>;
using Count = std::uint64_t;
constexpr Count max_count = std::numeric_limits<Count>::max();

template<int N, int Goal> struct Problem {
    static constexpr int pairs = N*(N-1)/2;
    static constexpr int graphs = 1 << pairs;
    static_assert(N >= 4 && N <= 6 && Goal >= N);
    using Map = std::array<int, N>;

    struct Letter {
        Map a{};
        int rank = 0;
        bool eligible = false;
        Family kept;
        std::array<Count, graphs/64> bits{};

        bool preserves(int g) const {
            return (bits[g/64] >> (g%64)) & 1;
        }

        bool preserves_some(const Family& family) const {
            for (Graph g : family) if (preserves(g)) return true;
            return false;
        }

        void restrict_to(const Family& family, Family& result) const {
            result.clear();
            for (Graph g : family) if (preserves(g)) result.push_back(g);
        }
    };

    std::vector<Letter> letters;
    std::vector<std::pair<int, int>> marked;
    std::array<int, graphs> low{};
    int edge[N][N]{};
    bool reverse_order;

    // Remaining deletion graphs are independent over the binary field.
    bool enough(const Family& family, int needed) const {
        if (needed <= 0) return true;
        if (int(family.size()) < needed) return false;
        int basis[pairs]{};
        for (int x : family) {
            while (x) {
                int j = low[x];
                if (basis[j]) {
                    x ^= basis[j];
                } else {
                    basis[j] = x;
                    if (--needed == 0) return true;
                    break;
                }
            }
        }
        return false;
    }

    static int encode(const Map& a) {
        int i = 0;
        for (int y : a) i = i*N + y;
        return i;
    }

    void fill(int i, std::vector<Graph>& pre) {
        Letter& b = letters[i];
        int code = i;
        bool used[N]{};
        for (int x = N-1; x >= 0; --x) {
            int y = b.a[x] = code % N;
            code /= N;
            b.rank += !used[y];
            used[y] = true;
        }
        assert(encode(b.a) == i);
        int inverse[pairs]{};
        for (int x = 0; x < N; ++x)
            for (int y = 0; y < x; ++y) {
                int f = edge[b.a[x]][b.a[y]];
                if (f) inverse[low[f]] |= edge[x][y];
            }
        for (int g = 1; g < graphs; ++g) {
            pre[g] = pre[g & (g-1)] | inverse[low[g]];
            if ((pre[g] & g) == g) {
                b.bits[g/64] |= Count(1) << (g%64);
                b.kept.push_back(Graph(g));
            }
        }
        b.eligible = enough(b.kept, Goal-1);
    }

    // Cross-check the mask recurrence by direct edge tests on each
    // representative, including maps eliminated by the dimension test.
    void validate(const Letter& b) const {
        for (int g = 1; g < graphs; ++g) {
            bool preserved = true;
            for (int x = 0; x < N && preserved; ++x)
                for (int y = 0; y < x; ++y)
                    if ((edge[x][y] & g) && !(edge[b.a[x]][b.a[y]] & g)) {
                        preserved = false;
                        break;
                    }
            assert(b.preserves(g) == preserved);
        }
    }

    explicit Problem(bool reverse) : reverse_order(reverse) {
        for (int i = 1; i < graphs; ++i) low[i] = i % 2 ? 0 : low[i/2]+1;
        int j = 0;
        for (int x = 0; x < N; ++x)
            for (int y = 0; y < x; ++y) edge[x][y] = edge[y][x] = 1 << j++;
        int size = 1;
        for (int x = 0; x < N; ++x) size *= N;
        letters.resize(size);
        std::vector<Graph> pre(graphs);
        for (int i = 0; i < size; ++i) fill(i, pre);

        std::vector<bool> seen(size);
        for (int i = 0; i < size; ++i) if (!seen[i]) {
            const Letter& a = letters[i];
            validate(a);
            Map p{}, b{};
            std::iota(p.begin(), p.end(), 0);
            int weight = 0;
            do {
                for (int x = 0; x < N; ++x) b[p[x]] = p[a.a[x]];
                int z = encode(b);
                assert(letters[z].eligible == a.eligible && letters[z].kept.size() == a.kept.size());
                if (!seen[z]) {
                    seen[z] = true;
                    ++weight;
                }
            } while (std::next_permutation(p.begin(), p.end()));
            if (a.eligible && a.rank < N) marked.emplace_back(i, weight);
        }
        assert(std::all_of(seen.begin(), seen.end(), [](bool x) { return x; }));
    }

    struct Totals {
        Count by_ties[pairs+1][pairs+1]{};
        Count nodes[pairs+1]{};
    };

    struct Search {
        const Problem& p;
        Totals& total;
        std::array<Family, pairs+1> live{}, temp{};
        Family private_graphs[pairs+1][pairs+1];
        std::array<Indices, pairs+1> available{}, viable{};
        int path[pairs]{};

        Search(const Problem& p, Totals& t) : p(p), total(t) {}

        // Direct check by closure of the mergeable pairs at a positive leaf.
        bool synchronizes(int k, int omit) const {
            int merged = 0, old;
            do {
                old = merged;
                for (int j = 0; j < k; ++j) if (j != omit) {
                    const auto& a = p.letters[path[j]].a;
                    for (int x = 0; x < N; ++x)
                        for (int y = 0; y < x; ++y)
                            if (a[x] == a[y] || (merged & p.edge[a[x]][a[y]]))
                                merged |= p.edge[x][y];
                }
            } while (merged != old);
            return merged == graphs-1;
        }

        void leaf(int k) {
            assert(k >= Goal && synchronizes(k, -1));
            int ties = 0;
            for (int i = 0; i < k; ++i) {
                assert(!synchronizes(k, i));
                const auto& a = p.letters[path[i]];
                if (a.rank < N && a.kept.size() == p.letters[path[0]].kept.size()) ++ties;
            }
            assert(ties > 0 && total.by_ties[k][ties] < max_count);
            ++total.by_ties[k][ties];
        }

        void visit(int k) {
            ++total.nodes[k];
            const auto& L = live[k];
            if (L.empty()) return leaf(k);
            if (k == pairs) return;
            auto& C = viable[k];
            C.clear();
            for (int v : available[k]) {
                const auto& a = p.letters[v];
                bool ok = true;
                for (int j = k-1; j >= 0; --j)
                    if (!a.preserves_some(private_graphs[k][j])) {
                        ok = false;
                        break;
                    }
                if (!ok) continue;
                a.restrict_to(L, temp[k]);
                if (temp[k].size() < L.size() && p.enough(temp[k], Goal-k-1)) C.push_back(v);
            }
            if (int(C.size()) < std::max(1, Goal-k)) return;

            // Any live graph works. Prefer few choices and stop at a forced one.
            int best = int(C.size())+1, target = -1;
            for (std::size_t i = 0; i < L.size(); ++i) {
                int g = L[p.reverse_order ? L.size()-1-i : i];
                int count = 0;
                for (int v : C)
                    if (!p.letters[v].preserves(g) && ++count >= best) break;
                if (count == 0) return;
                if (count < best) {
                    best = count;
                    target = g;
                    if (best == 1) break;
                }
            }

            // Put the possible breakers first. Each extension belongs to
            // exactly one branch, determined by its first breaker.
            int end = 0;
            for (int j = 0; j < int(C.size()); ++j)
                if (!p.letters[C[j]].preserves(target)) std::swap(C[j], C[end++]);
            assert(end == best);
            for (int i = 0; i < end && int(C.size())-i >= Goal-k; ++i) {
                path[k] = C[i];
                const auto& a = p.letters[C[i]];
                auto& next = live[k+1];
                auto& fresh = private_graphs[k+1][k];
                next.clear();
                fresh.clear();
                for (Graph g : L) (a.preserves(g) ? next : fresh).push_back(g);
                for (int j = 0; j < k; ++j)
                    a.restrict_to(private_graphs[k][j], private_graphs[k+1][j]);
                available[k+1].assign(C.begin()+i+1, C.end());
                visit(k+1);
            }
        }

        void run(int mark) {
            path[0] = mark;
            const auto& a = p.letters[mark];
            Indices choices;
            for (int z = 0; z < int(p.letters.size()); ++z) {
                const auto& b = p.letters[z];
                if (!b.eligible || z == mark || (b.rank < N && b.kept.size() < a.kept.size()))
                    continue;
                b.restrict_to(a.kept, temp[1]);
                if (temp[1].size() < std::min(a.kept.size(), b.kept.size())
                    && p.enough(temp[1], Goal-2)) choices.push_back(z);
            }
            std::sort(choices.begin(), choices.end(), [&](int x, int y) {
                const auto u = p.letters[x].kept.size(), v = p.letters[y].kept.size();
                return u == v ? (p.reverse_order ? x > y : x < y) : u < v;
            });
            for (int i = 0; i+Goal-1 <= int(choices.size()); ++i) {
                path[1] = choices[i];
                const auto& b = p.letters[choices[i]];
                auto& w0 = private_graphs[2][0];
                auto& w1 = private_graphs[2][1];
                w0.clear();
                w1.clear();
                live[2].clear();
                for (Graph g : a.kept) (b.preserves(g) ? live[2] : w1).push_back(g);
                for (Graph g : b.kept) if (!a.preserves(g)) w0.push_back(g);
                available[2].assign(choices.begin()+i+1, choices.end());
                visit(2);
            }
        }
    };

    void run(int workers, Count expected) const {
        std::vector<Totals> results(marked.size());
        std::atomic<int> task{0};
        std::vector<std::thread> threads;
        for (int i = 0; i < workers; ++i) threads.emplace_back([&]() {
            for (;;) {
                int j = task.fetch_add(1);
                if (j >= int(marked.size())) break;
                Search(*this, results[j]).run(marked[j].first);
            }
        });
        for (auto& t : threads) t.join();
        std::cout << "n=" << N << " maps=" << letters.size() << " marks=" << marked.size();
        std::cout << " nodes=";
        for (int k = 2; k <= pairs; ++k) {
            Count nodes = 0;
            for (const auto& r : results) nodes += r.nodes[k];
            if (nodes) std::cout << k << "/" << nodes << " ";
        }
        Count found = 0, first = 0;
        for (int k = Goal; k <= pairs; ++k) {
            Count at_size = 0;
            for (int j = 1; j <= k; ++j) {
                Count subtotal = 0;
                for (int i = 0; i < int(marked.size()); ++i) {
                    int weight = marked[i].second;
                    Count count = results[i].by_ties[k][j];
                    assert(count <= (max_count-subtotal)/weight);
                    subtotal += weight * count;
                }
                assert(subtotal % j == 0 && at_size <= max_count - subtotal/j);
                at_size += subtotal/j;
            }
            assert(found <= max_count - at_size);
            found += at_size;
            if (k == Goal) first = at_size;
            if (k == Goal || at_size) std::cout << "size_" << k << "=" << at_size << " ";
        }
        std::cout << "larger=" << found-first << std::endl;
        assert(first == expected && found == first);
    }
};

int main(int argc, char** argv) {
    int workers = argc > 1 ? std::stoi(argv[1]) : 4;
    bool reverse = argc == 3 && std::string(argv[2]) == "reverse";
    if (workers < 1 || workers > 32 || argc > 3 || (argc == 3 && !reverse)) return 2;
    Problem<4, 4>(reverse).run(workers, 492);
    Problem<5, 5>(reverse).run(workers, 60980);
    Problem<6, 6>(reverse).run(workers, 293546700);
}
