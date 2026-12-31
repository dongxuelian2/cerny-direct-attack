"""Exact stationary facets, cube subgraphs and minimum-image leaf counts."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

from direct_attack.check_deletion_kernels import (
    act, data, dim, merging, pairs, parts, remove, sink,
)


def minimal_sets(n):
    """Intersect preserved-graph masks in increasing transformation order."""
    E = pairs(n)
    graphs = range(1, 1 << len(E))
    all_masks = (1 << len(graphs))-1
    letters = []
    edge_bit = {e: 1 << i for i, e in enumerate(E)}
    for a in product(range(n), repeat=n):
        dest = [edge_bit.get(act(e, a), 0) for e in E]
        kept = sum(1 << (g-1) for g in graphs if all(
            not (g >> j & 1) or g & y for j, y in enumerate(dest)))
        if kept and kept != all_masks:
            letters.append((a, kept))

    def visit(A, rest, common, witnesses):
        for i, (a, kept) in enumerate(rest):
            new = common & ~kept
            if not new or any(not k & kept for k in witnesses):
                continue
            left = common & kept
            if not left:
                yield A+(a,)
            elif len(A)+1 < n:
                later = [(b, r) for b, r in rest[i+1:] if r & new]
                tests = [k & kept for k in witnesses]+[new]
                yield from visit(A+(a,), later, left, tests)

    yield from visit((), letters, all_masks, [])


def independent_solution(columns, target):
    """Return the unique solution, or None for dependence or inconsistency."""
    m = len(columns)
    A = [list(map(F, row)) for row in zip(*columns, target)]
    for j in range(m):
        k = next((i for i in range(j, len(A)) if A[i][j]), None)
        if k is None:
            return None
        A[j], A[k] = A[k], A[j]
        A[j] = [v/A[j][j] for v in A[j]]
        for i, row in enumerate(A):
            if i != j and row[j]:
                A[i] = [v-row[j]*w for v, w in zip(row, A[j])]
    if any(row[-1] for row in A[m:]):
        return None
    return [row[-1] for row in A[:m]]


def stationary(A, weights):
    n = len(A[0])
    total = sum(weights)
    cols = [[sum(w for a, w in zip(A, weights) if a[i] == j)
             - total*(i == j) for j in range(n)]+[1] for i in range(n)]
    pi = independent_solution(cols, [0]*n+[1])
    assert pi and min(pi) > 0
    return pi


def push(pi, a):
    return [sum(pi[j] for j, y in enumerate(a) if y == i) for i in range(len(pi))]


def check_faces(names, supports, faces, dimension):
    # All supports are unions of vertex supports. Enumerate their zero sets.
    zeros = set(map(frozenset, (names-I for I in supports)))
    for Z in tuple(zeros):
        zeros |= {W & Z for W in zeros}
    s = len(faces)-dimension-1
    possible = {frozenset(i for i, J in enumerate(faces) if J <= Z) for Z in zeros}
    for a in names:
        where = [Z for Z in zeros if a in Z]
        if where:
            assert any(all(J <= Z for Z in where) for J in faces)
    all_ids = set(range(len(faces)))
    missing = [set(I) for size in range(len(faces)) for I in combinations(all_ids, size)
               if frozenset(I) not in possible]
    least = next(k for k in range(len(faces)+1) if any(
        all(I.intersection(H) for I in missing) for H in combinations(all_ids, k)))
    assert least <= 2*s
    return least


def product_controls():
    checked = 0
    # Products of simplices, with one redundant coordinate for each pair
    # of defining coordinates. Further pyramid vertices are optional.
    for factors in ((2, 2), (2, 3), (3, 4), (2, 2, 2), (2, 2, 2, 2)):
        for apex in range(3):
            f = sum(factors)+apex
            facets_of_factors = [range(sum(factors[:j]), sum(factors[:j+1]))
                                 for j in range(len(factors))]
            vertices = list(product(*facets_of_factors))+[(i,) for i in range(sum(factors), f)]
            extra = pairs(f)
            supports = [set(V) | {f+j for j, (x, y) in enumerate(extra) if x in V or y in V}
                        for V in vertices]
            cost = check_faces(set(range(f+len(extra))), supports, [{i} for i in range(f)],
                               f-len(factors))
            assert cost == len(factors)
            checked += 1
    print(f"products with redundant coordinates={checked}")


def facets(pi, V, r):
    # A vertex is characterized by independence of the positive columns.
    names = set(range(len(V)))
    supports = []
    for size in range(1, r+1):
        for I in combinations(range(len(V)), size):
            x = independent_solution([V[i] for i in I], pi)
            if x and min(x) > 0:
                assert sum(x) == 1
                supports.append(set(I))
    assert set.union(*supports) == names
    zeros = set()
    for i in names:
        choices = [I for I in supports if i not in I]
        if choices:
            zeros.add(frozenset(names-set.union(*choices)))
    faces = [J for J in zeros if not any(K < J for K in zeros)]
    assert len(faces) >= len(V)-r+1
    assert sum(map(len, faces)) == len(set().union(*faces))
    for J in faces:
        # Check codimension in the actual weight polytope.
        assert len(J)+dim([V[i] for i in names-J]) == r+1
    check_faces(names, supports, faces, len(V)-r)
    return faces


def connected(U, edges):
    if not U:
        return False
    seen = {next(iter(U))}
    while True:
        extra = {x for x, y in edges if x in U and y in seen}
        extra.update(y for x, y in edges if x in seen and y in U)
        if extra <= seen:
            return seen == U
        seen |= extra


def check_facet_spaces(A, weights, stats):
    m, n = len(A), len(A[0])
    Q = set(range(n))
    pi = stationary(A, weights)
    V = [push(pi, a) for a in A]
    r = dim(V)
    stats['rows'] += 1
    if r == m:
        return
    stats['positive_dimension'] += 1
    edges = {(i, a[i]) for a in A for i in Q}
    spaces = []
    cuts = []
    for J in facets(pi, V, r):
        B = tuple(a for i, a in enumerate(A) if i not in J)
        C = parts(Q, lambda i: (a[i] for a in B))
        assert all(a[x] in X for X in C for x in X for a in B)
        if len(C) == 1:
            stats['strong'] += 1
            # For each omitted letter use its own one-letter deletion.
            for i in J:
                _, _, _, _, W, D = data(n, remove(A, i))
                assert dim(W+V) == dim(W)
                assert D and all(sum(x*y for x, y in zip(v, d)) == 0
                                 for d in D for v in V)
            spaces.append(D)
            continue
        options = []
        for X in C:
            assert connected(X, edges)
            if not connected(Q-X, edges):
                continue
            mass = sum(pi[x] for x in X)
            changes = [sum(v[x] for x in X)-mass for v in V]
            assert all(not z for i, z in enumerate(changes) if i not in J)
            if any(changes):
                assert min(changes) < 0 < max(changes) and len(J) >= 2
                options.append(X)
            else:
                f = [int(i in X)-mass for i in range(n)]
                assert all(sum(x*y for x, y in zip(v, f)) == 0 for v in V)
                assert all(f[x] == f[a[x]] for x in Q for a in B)
                options.append(None)
        assert options
        # Take the invariant space whenever there is such a choice.
        if None in options:
            stats['balanced'] += 1
            spaces.append([f])
        else:
            stats['moving'] += 1
            cuts.append(options[0])
    for j in range(1, len(spaces)+1):
        for subset in combinations(spaces, j):
            assert dim([v for D in subset for v in D]) >= j
    assert len(spaces) <= n-r and len(cuts) >= m-n+1
    labels = [tuple(x in X for X in cuts) for x in range(n)]
    assert len(set(labels)) >= len(cuts)+1
    assert all(sum(u != v for u, v in zip(labels[x], labels[y])) <= 1
               for x, y in edges)


def real_alphabets():
    stats = Counter()
    for n in (3, 4):
        sizes = Counter()
        for A in minimal_sets(n):
            m = len(A)
            sizes[m] += 1
            if m != n or len(sink(n, A)) < n:
                continue
            assert len(merging(n, A)) == len(pairs(n))
            assert all(len(merging(n, remove(A, i))) < len(pairs(n)) for i in range(m))
            for w in [[1]*m, [2, 7, 11, 19][:m]]:
                check_facet_spaces(A, w, stats)
        assert sizes == ({2: 72, 3: 12} if n == 3 else {2: 11424, 3: 21024, 4: 492})
    assert stats == dict(balanced=732, moving=612, positive_dimension=600,
                         rows=720, strong=144)
    print("small alphabets", dict(sorted(stats.items())))
    for n in range(5, 10):
        star = [tuple(0 if j == i else i if j == 0 else j for j in range(n))
                for i in range(1, n)]
        star.append((0, 0)+tuple(range(2, n)))
        # Compute the stationary data without enumerating the symmetric group.
        for weights in [[1]*n, list(range(1, n+1))]:
            pi = stationary(star, weights)
            V = [push(pi, a) for a in star]
            assert dim(V) == 2
            faces = facets(pi, V, 2)
            assert len(faces) == n-1 and frozenset((0, n-1)) in faces
            assert pi[0] > pi[1] and pi[0] == min(pi[2:]) == max(pi[2:])
    print("star systems=10")


def cube_subgraphs():
    graphs = trees = tests = 0
    for p in range(1, 4):
        E = [(x, x ^ (1 << i)) for x in range(1 << p) for i in range(p)
             if not x >> i & 1]
        for mask in range(1, 1 << len(E)):
            G = [e for j, e in enumerate(E) if mask >> j & 1]
            V = {x for e in G for x in e}
            if not connected(V, G) or any(
                    not connected({x for x in V if x >> i & 1 == k}, G)
                    for i in range(p) for k in (0, 1)):
                continue
            graphs += 1
            q = len(V)-1-p
            assert q >= 0
            counts = Counter(x ^ y for x, y in G)
            for T in combinations(G, len(V)-1):
                if not connected(V, T):
                    continue
                trees += 1
                freq = Counter(x ^ y for x, y in T)
                marked = {z for x, y in T if freq[x ^ y] >= 2 for z in (x, y)}
                assert len(marked) <= 4*q
                assert all({x, y} <= marked for x, y in G if counts[x ^ y] > 1)
                groups = parts(marked, lambda v: (y if x == v else x
                               for x, y in T if x == v or y == v))
                assert len(groups) <= q
                assert all(len(X) >= 4 and sum(x in X and y in X for x, y in G) >= len(X)
                           for X in groups)
                assert all(any({x, y} <= X for X in groups) for x, y in G if (x, y) not in T)
                # Each additional marked cell creates at most one component.
                for v in V-marked:
                    assert all(counts[x ^ y] == 1 for x, y in G if v in (x, y))
                    tests += 1
    assert (graphs, trees, tests) == (173, 5781, 238)
    print(f"cube graphs={graphs} spanning trees={trees} unmarked vertices={tests}")


def minimum(A):
    n = len(A[0])
    queue = [frozenset(range(n))]
    seen = set(queue)
    for I in queue:
        for a in A:
            J = frozenset(a[i] for i in I)
            if len(J) == 1:
                return 1, []
            if J not in seen:
                seen.add(J)
                queue.append(J)
    r = min(map(len, queue))
    W = [[int(i in I) for i in range(n)] for I in queue if len(I) == r]
    return r, W


def leaf_checks():
    # The leaf X consists of 0,1. Its attachment endpoint is 0.
    # The single external cell can have arbitrary internal dynamics
    # on the swap, on the attachment and on the tested extension.
    stats = Counter()
    for n in (4, 5):
        Y = tuple(range(2, n))
        interior = list(product(Y, repeat=len(Y)))
        gates = [(x, 1)+v for x in (0,)+Y for v in product((0,)+Y, repeat=len(Y))]
        extensions = gates+[(x, x)+v for x in (0, 1) for v in interior]
        controls = [Y[1:]+Y[:1], (2,)*len(Y)]
        if n == 5:
            controls.append((3, 2, 2))
        for fix, v, g, h in product((0, 1), interior, gates, controls):
            if not g[0] or (n == 5 and 0 not in g[2:]):
                continue
            stats['base'] += 1
            swap = (1, 0)+v
            B = (swap, (0, fix)+h, g)
            r, W = minimum(B)
            if r == 1:
                continue
            counts = {u[0]+u[1] for u in W}
            assert counts in ({0}, {1}, {2})
            assert fix or counts != {2}
            assert counts != {1} or not fix
            stats['points_'+str(next(iter(counts)))] += 1
            rank = dim(W)
            for a in extensions:
                s, V = minimum(B+(a,))
                assert r % s == 0
                if s == 1:
                    stats['reset'] += 1
                    continue
                if s < r:
                    stats['drop'] += 1
                assert {c*r for c in {v[0]+v[1] for v in V}} == {c*s for c in counts}
                if a[0] == a[1] and len(sink(n, B+(a,))) == n:
                    assert counts == {1} and not fix and s == r
                for u in W:
                    w = push(u, a)
                    if dim(W+[w]) == rank:
                        continue
                    # In an internal step only an inseparable pair
                    # can leave an uncorrected displacement.
                    assert dim(V+[w]) == dim(V)
                    if w[:2] != u[:2]:
                        assert a[0] == a[1]
                        if counts == {2}:
                            assert s < r
                            stats['first_drop'] += 1
                            continue
                        u = push(u, swap)
                        stats['adjusted'] += 1
                    z = [x-y for x, y in zip(w, u)]
                    assert z[:2] == [0, 0] and sum(z[2:]) == 0
                    assert dim(W+[z]) == rank+1 and dim(V+[z]) == dim(V)
                    stats['strict'] += 1
    assert stats == dict(adjusted=24, base=18270, points_0=88, points_1=40,
                         points_2=835, reset=259075, strict=2068)
    print("leaf systems", dict(sorted(stats.items())))


if __name__ == "__main__":
    product_controls()
    real_alphabets()
    cube_subgraphs()
    leaf_checks()
