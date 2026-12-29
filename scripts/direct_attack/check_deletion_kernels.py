"""Direct semigroup, pair-distance and subset controls for deletion kernels."""
from collections import Counter, deque
from fractions import Fraction
from itertools import combinations, product
from math import comb

from automata.engine import forward_distance


def distance(n, rows):
    if not rows:
        return None
    return forward_distance(dict(n=n, letters=list(map(str, range(len(rows)))),
                                 transitions=list(map(list, rows))))


def pairs(n):
    return list(combinations(range(n), 2))


def act(edge, a):
    i, j = edge
    return tuple(sorted((a[i], a[j])))


def merging(n, rows):
    """Multi-source reverse BFS. Missing keys are the deletion graph."""
    rev = {e: [] for e in pairs(n)}
    dist = {}
    for e in rev:
        for a in rows:
            f = act(e, a)
            if f in rev:
                rev[f].append(e)
            else:
                dist[e] = 1
    queue = deque(dist)
    while queue:
        e = queue.popleft()
        for g in rev[e]:
            if g not in dist:
                dist[g] = dist[e] + 1
                queue.append(g)
    return dist


def reach(vertices, steps):
    vertices = set(vertices)
    adj = {v: vertices.intersection(steps(v)) | {v} for v in vertices}
    for z in vertices:
        for v in vertices:
            if z in adj[v]:
                adj[v].update(adj[z])
    return adj


def parts(vertices, steps):
    adj = reach(vertices, steps)
    return {frozenset(w for w in adj[v] if v in adj[w]) for v in adj}


def sink(n, rows):
    return set.intersection(*reach(range(n), lambda p: (a[p] for a in rows)).values())


def stars(n, rows):
    return [parts(set(range(n)) - {p}, lambda x: (a[x] for a in rows if a[p] == p))
            for p in range(n)]


def pair_parts(n, rows):
    return parts(pairs(n), lambda e: (act(e, a) for a in rows))


def transitions(n, rows):
    words = [tuple(range(n))]
    known = set(words)
    for w in words:
        for a in rows:
            v = tuple(a[x] for x in w)
            if v not in known:
                words.append(v)
                known.add(v)
    return words


def dim(rows):
    """Exact integer elimination for short rows."""
    basis = {}
    for row in rows:
        for i, pivot in sorted(basis.items()):
            if row[i]:
                row = [pivot[i] * x - row[i] * y for x, y in zip(row, pivot)]
        i = next((j for j, x in enumerate(row) if x), None)
        if i is not None:
            basis[i] = row
    return len(basis)


def data(n, rows):
    words = transitions(n, rows)
    r = min(len(set(w)) for w in words)
    low = [w for w in words if len(set(w)) == r]
    images = {frozenset(w) for w in low}
    kernels = {frozenset(frozenset(i for i, y in enumerate(w) if y == x)
                         for x in set(w)) for w in low}
    graph = set(pairs(n)) - merging(n, rows).keys()
    assert graph == {e for e in pairs(n) if all(w[e[0]] != w[e[1]] for w in low)}
    assert all(act(e, a) in graph for a in rows for e in graph)
    assert all(set(combinations(sorted(I), 2)) <= graph for I in images)
    weights = [[int(i in I) for i in range(n)] for I in images]
    diffs = [[int(i in F) - int(i in H) for i in range(n)]
             for P in kernels for F, H in combinations(P, 2)]
    return r, images, kernels, graph, weights, diffs


def remove(rows, i):
    return rows[:i] + rows[i+1:]


def lift(rows):
    n = len(rows[0])
    return tuple(tuple(x+n for x in a) + tuple(range(n, 2*n)) for a in rows) + (
        tuple(range(n)) * 2,)


def lift_control(n, rows, rt, deletions):
    lifted = lift(rows)
    assert distance(2*n, lifted) == 2*rt
    assert all(len(set(w)) == n and all(w[x] == x for x in w) for w in lifted)
    if len(sink(n, rows)) == n:
        assert len(sink(2*n, lifted)) == 2*n
    for i, entry in enumerate(deletions):
        G = entry[3]
        B = remove(rows, i)
        cross = {(p, q+n) for p in range(n) for q in range(n)
                 if tuple(sorted((p, q))) in G
                 and all(tuple(sorted((a[p], q))) in G for a in B)}
        expected = G | {(p+n, q+n) for p, q in G} | cross
        assert set(pairs(2*n)) - merging(2*n, remove(lifted, i)).keys() == expected
    assert distance(2*n, lifted[:-1]) is None


def overlap_levels(mu, endpoints, c):
    """Test every distinct relative multiplicity threshold, with L=1."""
    degrees = Counter(v for ends in endpoints.values() for v in ends)
    multi = Counter(endpoints.values())
    ratios = {e: Fraction(multi[uv], min(degrees[v] for v in uv))
              for e, uv in endpoints.items()}
    for alpha in set(ratios.values()):
        kept = [e for e in mu if ratios[e] <= alpha]
        S = sum(degrees[v] for v in {v for e in kept for v in endpoints[e]})
        levels = {mu[e] for e in kept}
        assert len(levels)**2 <= 4 * c * alpha * S**2


def filter_control(n, rows, mu, rt, covers):
    """Enumerate clique supports and one-point paths directly."""
    components = stars(n, rows)
    vertices = [(p, C) for p in range(n) for C in components[p]]
    index = {(p, x): (p, C) for p, C in vertices for x in C}
    overlap_levels(mu, {(p, q): (index[p, q], index[q, p]) for p, q in mu}, 3)
    for A, B in combinations(covers, 2):
        left = {e: (0, C) for C in A for e in C}
        right = {e: (1, C) for C in B for e in C}
        overlap_levels(mu, {e: (left[e], right[e]) for e in mu}, 2)
    R = [reach(range(n), lambda x: (a[x] for a in rows if a[p] == p)) for p in range(n)]
    stars_at = [{tuple(sorted((p, q))) for q in C} for p, C in vertices]
    paths = {(p, q): ({tuple(sorted((p, z))) for z in R[p][q]} |
                      {tuple(sorted((q, z))) for z in R[q][p]}) for p, q in mu}
    finite = [merging(n, B) for i in range(len(rows)+1) for B in combinations(rows, i)]
    connected = len(sink(n, rows)) == n
    total = 0
    for k in range(2, n+1):
        sets = [(S, set(combinations(S, 2))) for S in combinations(range(n), k)]
        slow = {S: min(mu[e] for e in E) for S, E in sets}
        t = max(slow.values())
        total += t
        assert {mu[e] for S, E in sets for e in E if mu[e] == slow[S]} == set(range(1, t+1))
        for h in {0, 1, n-1}:
            H = set(mu)
            for dist in finite:
                if max(dist.values(), default=0) <= h:
                    H.difference_update(dist)
            cliques = [(S, E) for S, E in sets if E <= H]
            if connected and t > h+n-1:
                assert dim([[int(i in S) for i in range(n)] for S, _ in cliques]) == n
            F = set().union(*(E for _, E in cliques))
            for d in range(3):
                A = h + d*(n-1)
                assert all(E <= F for S, E in sets if slow[S] > A)
                sizes = [len(U) for U in stars_at if U <= F]
                assert t <= A + 2*(n-2) + 3*len(sizes)
                for s in range(1, n+1):
                    small_sum = sum(x for x in sizes if x < s)
                    assert s*(t - A - 2*(n-2) - 2*small_sum) <= 18*len(F)
                F = {e for e in F if paths[e] <= F}
    assert rt <= total


def check_one(n, rows, cache):
    def get(sub):
        if sub not in cache:
            cache[sub] = data(n, sub)
        return cache[sub]

    r, images, kernels, graph, W, _ = get(rows)
    rt = distance(n, rows)
    assert (rt is None) == bool(graph) == (r > 1)
    deleted = [get(remove(rows, i)) for i in range(len(rows))]
    minimal = r == 1 and all(d[0] > 1 for d in deleted)
    h = len(sink(n, rows))
    for k in range(len(rows)):
        for ids in combinations(range(len(rows)), k):
            B = tuple(rows[j] for j in ids)
            if minimal:
                R, _, _, _, U, _ = get(B)
                tied = [d for j, d in enumerate(deleted) if j not in ids and d[0] == R]
                if tied:
                    assert len(tied)+R-2 <= n-dim(U)
                    if len(tied)+R-2 == n-dim(U):
                        assert any(len(d[2]) == 1 for d in tied)
            if not sink(n, B):
                continue
            R, old, _, _, U, _ = get(B)
            assert R % r == 0 and dim(U + W) == dim(W)
            assert all(len(F & I) * r == R for I in old for P in kernels for F in P)
            if minimal:
                spaces = [d[5] for j, d in enumerate(deleted) if j not in ids]
                d = dim([v for space in spaces for v in space])
                assert len(spaces) - 1 + min(map(dim, spaces)) <= d <= n - dim(U)
                assert len(spaces) <= h - dim(U)
    if rt is None:
        return False
    mu = merging(n, rows)
    D = max(mu.values())
    assert rt <= (n-1) * D
    if any(len(set(w)) == 2 for w in rows):
        assert rt <= n+1
    if all(len(set(w)) <= 3 for w in rows):
        assert rt <= n+3 and (not minimal or len(rows) <= n)
    assert D <= 3 * sum(map(len, stars(n, rows)))
    covers = [pair_parts(n, remove(rows, j)) for j in range(len(rows))]
    for A, B in combinations(covers, 2):
        capacity = sum(max(len(X & Y) for Y in B) for X in A)
        capacity += sum(max(len(X & Y) for X in A) for Y in B)
        assert D <= 2 * capacity
    if not minimal:
        return False
    filter_control(n, rows, mu, rt, covers)
    assert len(rows) <= n + h - 2
    lengths = [min(mu[e] for e in d[3]) for d in deleted]
    for i, d in enumerate(deleted):
        for e in d[3]:
            if mu[e] != lengths[i]:
                continue
            first = [j for j, a in enumerate(rows) if mu.get(act(e, a), 0) == mu[e]-1]
            assert first == [i]
            assert all(i == j or lengths[j] < mu[e] for j, f in enumerate(deleted) if e in f[3])
    mp = [i for i, d in enumerate(deleted) if len(d[2]) == 1]
    for k in range(len(mp)+1):
        for T in combinations(mp, k):
            B = tuple(a for i, a in enumerate(rows) if i not in T)
            labels = [next(iter(deleted[i][2])) for i in T]
            size = len({tuple(next(F for F in P if x in F) for P in labels) for x in range(n)})
            assert k+1 <= size <= get(B)[0]
            if sink(n, B):
                assert get(B)[0] % size == 0
    if n <= 3:
        lift_control(n, rows, rt, deleted)
    return True


def small():
    for n, limit, expected in [(2, 2, [2, 0]), (3, 3, [9, 72, 12]), (4, 2, [64, 11424])]:
        maps = list(product(range(n), repeat=n))
        counts = Counter()
        cache = {}
        for k in range(1, limit+1):
            for A in combinations(maps, k):
                if check_one(n, A, cache):
                    counts[k] += 1
                # Proper subsets are small and frequently reused.
                if k == limit:
                    del cache[A]
        assert [counts[i] for i in range(1, limit+1)] == expected
        print(f"n={n} tested={sum(comb(len(maps), i) for i in range(1, limit+1))} minimal={expected}")


def block_rows(k, b):
    rows = []
    for i in range(k):
        for t in (0, 1):
            a = list(range(k*b))
            active = [q for q in range(i*b, (i+1)*b) if q % b // 2 != 1-t]
            for x, y in zip(active, active[1:]+active[:1]):
                a[x] = y
            for step in range(1, k//2+1):
                j = (i + (1-2*t)*step) % k
                for x in range(4, b):
                    a[j*b+x] = j*b+5
            rows.append(tuple(a))
    d = tuple(q if q % b < 4 else (q+b) % (k*b) if q % b == 4 else q//b*b+5
              for q in range(k*b))
    return tuple(rows) + (d,)


def slopes(k, p):
    directions = [(1, 0), (0, 1)] + [(1, j) for j in range(1, k-1)]
    d = tuple((q+p) % (k*p) if q % p == 0 else q//p*p+min(q % p, 3)
              for q in range(k*p))
    return tuple(tuple(i*p+(j+v[t]) % p for i, v in enumerate(directions) for j in range(p))
                 for t in (0, 1)) + (d,)


def directed_control(k, b):
    n = k*b
    rows = []
    for i in range(k):
        for t in range(2):
            a = list(range(n))
            for z in range(b):
                if z % 2 == t:
                    a[i*b+z] = ((i+1) % k)*b + (z+1) % b
                elif z >= 4:
                    a[i*b+z] = ((i+1) % k)*b + 4
            assert n - len(set(a)) == b-2
            rows.append(tuple(a))
    assert len(sink(n, rows)) == n
    mu = merging(n, rows)
    assert len(mu) == comb(n, 2) and max(mu.values()) <= k+b+2
    for j in range(len(rows)):
        assert sum(all(a[p] == p for a in remove(rows, j)) for p in range(n)) >= 2
    # Reverse search to p, using only letters fixing p.
    to_anchor = []
    for p in range(n):
        rev = [set() for _ in range(n)]
        for a in rows:
            if a[p] == p:
                for x, y in enumerate(a):
                    if x != y:
                        rev[y].add(x)
        if p % b >= 4:
            # A strict topological order witnesses the singleton components.
            order = lambda z: (z//b - p//b - 1) % k
            assert all(order(x) < order(y) for y in range(n) for x in rev[y])
        dist = {p: 0}
        queue = deque([p])
        while queue:
            y = queue.popleft()
            for x in rev[y]:
                if x not in dist:
                    dist[x] = dist[y]+1
                    queue.append(x)
        to_anchor.append(dist)
    assert all(min(to_anchor[p].get(q, n), to_anchor[q].get(p, n)) < k
               for p, q in mu if p//b != q//b)


def family(A):
    n = len(A[0])
    assert len(sink(n, A)) == n
    mu = merging(n, A)
    assert len(mu) == comb(n, 2)
    assert all(len(merging(n, remove(A, j))) < len(mu) for j in range(len(A)))
    return max(mu.values())


def rank_four_control(n):
    # Coordinates p, q, x_0, ..., x_{n-3}.
    a = (1, 0) + (2,)*(n-2)
    b = (0, 2) + (1,)*(n-2)
    C = tuple((0, 1) + tuple((j+1 if j < n-1 else 1) if i == j else 2
                              for j in range(2, n)) for i in range(2, n))
    rows = (a, b) + C
    assert len(set(rows)) == n and {len(set(w)) for w in rows} == {3, 4}
    assert family(rows) <= 2*n-1 and distance(n, rows) == 2*n-1
    image = set(range(n))
    for w in (a,) + C + (b, a) + C:
        image = {w[x] for x in image}
    assert image == {1}
    graph = {(0, 1)}
    for j in [1, 0, *range(2, n)]:
        if j == 0:
            graph.update((0, t) for t in range(2, n))
        elif j >= 2:
            graph.add((1, j))
        r, _, _, G, _, _ = data(n, remove(rows, j))
        assert r == (2 if j < 2 else 3) and G == graph


def controls():
    example = tuple(tuple(map(int, s)) for s in ("2103", "2310", "0101"))
    assert check_one(4, example, {})
    assert data(4, example[1:])[3] == {(0, 1), (2, 3)}
    assert data(3, ())[0] % data(3, ((0, 1, 1),))[0] != 0
    small_tree = ((2, 2, 1), (2, 0, 0))
    assert check_one(3, small_tree, {}) and len(sink(3, small_tree)) == 3
    assert distance(3, small_tree) == 2
    translations = tuple(tuple(x ^ t for x in range(8)) for t in (1, 2, 4))
    extra = tuple(tuple(map(int, s)) for s in ("01161667", "07434567", "07343407", "04734037"))
    assert len(merging(8, translations + extra)) == 28
    for i, expected in enumerate(({1, 2, 3, 4, 7}, {7}, {1, 2, 4, 7}, {1, 7})):
        graph = set(pairs(8)) - merging(8, translations + remove(extra, i)).keys()
        assert graph == {(x, y) for x, y in pairs(8) if (x ^ y) in expected}
    for n in range(3, 10):
        # Labels x_0,...,x_{n-2},y.
        chain = tuple(tuple(j+1 if j == i else j for j in range(n)) for i in range(n-2))
        chain += ((n-1,)*(n-2) + (0, 0),)
        assert distance(n, chain) == n-1 and family(chain) <= n-1
        star = tuple(tuple(i if x == 0 else 0 if x == i else x for x in range(n))
                     for i in range(1, n)) + ((0, 0) + tuple(range(2, n)),)
        family(star)
        cycle = (tuple(range(1, n))+(0,), tuple(range(n-1))+(0,))
        assert sorted(merging(n, cycle).values()) == list(range(1, comb(n, 2)+1))
        assert distance(n, cycle) == (n-1)**2
        if n >= 4:
            rows = ((0, 0) + tuple(range(2, n)),) + tuple(
                (1, i) + tuple(1 if j == i else j for j in range(2, n))
                for i in range(2, n))
            assert family(rows) <= 2*n-4 and distance(n, rows) == 2*n-4
            assert all(len(set(a)) == n-1 for a in rows)
            X = set(pairs(n))
            assert X - merging(n, rows[1:]).keys() == {e for e in X if 0 not in e or e == (0, 1)}
            for i in range(1, len(rows)):
                assert X - merging(n, remove(rows, i)).keys() == {e for e in X if i+1 in e}
    for k, b in ((3, 8), (5, 9), (7, 10)):
        A = block_rows(k, b)
        D = family(A)
        assert all(8*(k*b-len(set(a))) >= k*b for a in A)
        cs = list(map(len, stars(k*b, A)))
        assert max(cs) <= b-1+3*(k-1) and D <= 3*sum(cs)
    for k, p in ((2, 7), (5, 7), (8, 7), (6, 11)):
        D = family(slopes(k, p))
        assert D <= (2*p-1)*comb(k, 2)+k*comb(p, 2)
    for k, b in ((24, 6), (33, 8)):
        directed_control(k, b)
    for n in range(5, 13):
        rank_four_control(n)
    print("Graph, lift, chain, star, cycle, block, translation, directed and rank-four controls passed.")


if __name__ == "__main__":
    small()
    controls()
