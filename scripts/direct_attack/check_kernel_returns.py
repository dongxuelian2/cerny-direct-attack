"""Return alphabets, equality of minimum-rank data and weighted lifts."""
from collections import Counter
from functools import lru_cache
from heapq import heappop, heappush
from itertools import combinations, product

from direct_attack.check_deletion_kernels import data, dim, merging, pairs, sink
from direct_attack.check_permutation_cuts import compose, group_words


def short(n, A, d):
    start = tuple(range(n))
    words = {start: ()}
    queue = [start]
    for u in queue:
        if len(words[u]) >= d:
            continue
        for i, a in enumerate(A):
            v = compose(u, a)
            if v not in words:
                words[v] = words[u]+(i,)
                queue.append(v)
    return words


def returns(I, w, words):
    label = {x: i for i, x in enumerate(I)}
    return {tuple(label[w[v[x]]] for x in I): z for v, z in words.items()}


def same_span(u, v):
    return dim(u) == dim(v) == dim(u+v)


def stable(P, x, y):
    return all(any(x in F and y in F for F in p) for p in P)


def clique(G, S):
    return all(e in G for e in combinations(S, 2))


@lru_cache(maxsize=4096)
def local(m, C):
    return data(m, C)


def compare(n, A, w, ambient, words):
    r, images, partitions, G, _, D = ambient
    I = tuple(sorted(set(w)))
    m = len(I)
    C = returns(I, w, words[n-m+1])
    s, _, P, H, W1, D1 = local(m, tuple(sorted(C)))
    assert s == r
    W2 = [[int(y in {w[x] for x in S}) for y in I] for S in images]
    D2 = [[z[x] for x in I] for z in D]
    assert same_span(W1, W2) and same_span(D1, D2)
    for i, j in pairs(m):
        assert stable(P, i, j) == stable(partitions, I[i], I[j])
    for S in combinations(range(m), r):
        assert clique(H, S) == clique(G, tuple(I[i] for i in S))
    return len(set(compose(w, w))) < m


def shortest_lift(m, macros):
    """Dijkstra on subsets, recording an original word attaining each transition."""
    initial = (1 << m)-1
    best = {initial: 0}
    heap = [(0, initial, ())]
    while heap:
        price, s, word = heappop(heap)
        if price != best[s]:
            continue
        if s.bit_count() == 1:
            assert len(word) <= price
            return word, price
        for a, z, cost in macros:
            t = 0
            for i in range(m):
                if s & (1 << i):
                    t |= 1 << a[i]
            if t not in best or best[t] > price+cost:
                best[t] = price+cost
                heappush(heap, (price+cost, t, word+z))
    raise AssertionError("no weighted reset")


def lifts(n, A, w, letter, words, counts):
    I = tuple(sorted(set(w)))
    m = len(I)
    if not 1 < m < n:
        return
    idx = {x: i for i, x in enumerate(I)}
    C = returns(I, w, words[n-1])
    for side in ("image", "kernel"):
        moves = {}
        for g, z in words[2].items():
            if side == "image":
                if {g[x] for x in I} != set(I):
                    continue
                a = tuple(idx[g[x]] for x in I)
            else:
                out = {idx[w[i]]: idx[w[g[i]]] for i in range(n)}
                if len(set(out.values())) < m or any(out[idx[w[i]]] != idx[w[g[i]]]
                                                      for i in range(n)):
                    continue
                a = tuple(out[i] for i in range(m))
            moves[a] = z
        if len(sink(m, list(moves))) < m:
            continue
        counts[side] += 1
        perms = group_words(m, list(moves))
        for mask in range(1, (1 << m)-1):
            def gain(t):
                return sum((mask >> j) & 1 for j in t) - mask.bit_count()
            assert any(gain(a) for a in C)
            assert any(gain(compose(a, p)) > 0 for a in C for p in perms)
        b = 2
        macros = [(a, z, b) for a, z in moves.items()]
        for a, z in C.items():
            path = z+(letter,) if side == "image" else (letter,)+z
            macros.append((a, path, n))
        word, price = shortest_lift(m, macros)
        full = (letter,)+word if side == "image" else word+(letter,)
        f = tuple(range(n))
        for i in full:
            f = compose(f, A[i])
        assert len(set(f)) == 1 and len(full) <= price+1


def small(n, sizes):
    counts = Counter()
    for k in sizes:
        for A in combinations(product(range(n), repeat=n), k):
            ambient = data(n, A)
            words = {d: short(n, A, d) for d in range(n+1)}
            counts["alphabets"] += 1
            # At order four test the actual letters. At smaller orders also
            # include every element of the transformation monoid.
            anchors = A if n == 4 else group_words(n, A)
            for w in anchors:
                counts["drops"] += compare(n, A, w, ambient, words)
                counts["anchors"] += 1
            if ambient[0] == 1:
                for i, w in enumerate(A):
                    lifts(n, A, w, i, words, counts)
    print("n", n, sorted(counts.items()))
    return counts


def sharp():
    for m in range(2, 9):
        for d in range(9):
            n = m+d
            w = tuple(range(m))+(0,)*d
            b = list(range(n))
            path = [0]+list(range(m, n))+[1]
            for x, y in zip(path, path[1:]):
                b[x] = y
            A = (w, tuple(b))
            I = tuple(range(m))
            assert set(returns(I, w, short(n, A, d))) == {I}
            assert (1,)+I[1:] in returns(I, w, short(n, A, d+1))
    for L in range(1, 21):
        n = L+6
        # Positions 0, 1, 2, p, x, q_0, ..., q_L.
        w = (0, 1, 2, 3, 1)+tuple(range(5, n))
        a = (0, 1, 2, 4, 1, 6)+(2,)*L
        b = (0, 1, 2, 1, 4, 2)+tuple(range(7, n))+(0,)
        c = (0, 1, 2, 1, 0)+(2,)*(L+1)
        A = (w, a, b, c)
        I = (0, 1, 2, 3)+tuple(range(5, n))
        for limit in (L+1, L+2):
            C = returns(I, w, short(n, A, limit))
            assert ((3, 4) in merging(n-1, C)) == (limit == L+2)
    print("63 sharp rank and 20 extra edge examples passed.")


if __name__ == "__main__":
    sharp()
    assert small(2, (1, 2)) == Counter(alphabets=10, anchors=24, drops=0)
    assert small(3, (1, 2, 3)) == Counter(alphabets=3303, anchors=41882, drops=9102,
                                          image=4044, kernel=3924)
    assert small(4, (1, 2)) == Counter(alphabets=32896, anchors=65536, drops=27648,
                                       image=15336, kernel=14808)
