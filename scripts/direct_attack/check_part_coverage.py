"""Fibre row comparisons, forced images and adjacent rotating layers."""
from collections import Counter, deque
from fractions import Fraction
from itertools import combinations, product
from math import comb

from direct_attack.check_deletion_kernels import merging, remove, sink
from direct_attack.check_kernel_returns import short
from direct_attack.check_rooted_double import action, image


def fibre_data(K, label):
    return tuple(tuple(x for x in sorted(K) if label[x] == j)
                 for j in range(max(label)+1))


def force_lists(K, parts, words):
    # Each transformation is represented by a shortest word.
    # Start with the first one found. Then maximize new coverage.
    options = {(i, y): [] for i in range(len(parts)) for y in K}
    for t, word in words.items():
        for i, part in enumerate(parts):
            out = image(part, t)
            if len(out) == 1:
                y, = out
                options[i, y].append((t, len(word)))
    if not all(options.values()):
        return None
    lists = {}
    for index, choices in options.items():
        first = choices[0]
        covered = image(K, first[0])
        second = max(choices, key=lambda v: len(image(K, v[0])-covered))
        lists[index] = first, second
    return lists


def check_rows(K, label, parts, lists, mu, counts):
    m, R = len(parts), len(K)
    U = {x: [max(mu[x][z] for z in part) for part in parts] for x in K}
    H = [[max(U[x][j] for x in part) for j in range(m)] for part in parts]
    S = list(map(sum, H))
    assert max(S)-min(S) <= m*(m-1)
    E = {x: [H[label[x]][j]-v for j, v in enumerate(U[x])] for x in K}
    gaps = {(x, y): H[label[x]][label[y]]-mu[x][y] for x in K for y in K}
    assert min(gaps.values()) >= 0
    counts["positive"] += sum(v > 0 for v in gaps.values())
    counts["unequal"] += len(set(S)) > 1
    counts["arrays"] += 1
    widths = sorted(map(len, parts), reverse=True)

    def phi(arg):
        j = int(arg)
        return sum(widths[:j])+(widths[j]*(arg-j) if j < m else 0)

    column = [sum(E[x][k] for x in K) for k in range(m)]
    lengths = missing = old = 0
    misses = []
    for (k, y), options in lists.items():
        covered = set()
        for index, (t, cost) in enumerate(options):
            lengths += cost
            assert image(parts[k], t) == {y}
            assert sum(E[y]) <= m*(m+cost)
            covered.update(image(K, t))
            if index == 0:
                old += R-len(covered)
            total = 0
            for part in parts:
                assert len({label[t[x]] for x in part}) == 1
                for x in part:
                    assert mu[t[x]][y]+cost >= U[x][k]
                total += max(gaps[t[x], y] for x in part)
            assert total <= m*(m+cost)+column[k]
            counts["listed"] += 1
        missing += R-len(covered)
        misses.append((y, covered))
    q = len(next(iter(lists.values())))
    assert len(lists) == m*R
    L = Fraction(lengths, m*R*q)
    d = Fraction(missing, m*R)
    assert sum(column) <= m*R*(m+L)
    counts["improved"] += q == 2 and missing < old

    # Check the stronger closed threshold at every positive jump.
    for a in set(gaps.values())-{0}:
        how_many = sum(len({label[x] for x in covered if gaps[x, y] >= a})
                       for y, covered in misses)
        scale = 2*q*R*(m+L)/a
        assert how_many <= m*R*scale
        assert sum(v >= a for v in gaps.values()) <= R*(d+phi(scale))
        counts["thresholds"] += 1


def distances(n, A):
    dist = merging(n, A)
    if len(dist) != comb(n, 2):
        return None
    return tuple(tuple(0 if x == y else dist[min(x, y), max(x, y)]
                       for y in range(n)) for x in range(n))


def small():
    n = 4
    labels = (0, 0, 1, 1)
    rows = list(product(range(n), repeat=n))
    preserving = [a for a in rows
                  if all((labels[x] == labels[y]) == (labels[a[x]] == labels[a[y]])
                         for x, y in combinations(range(n), 2))]
    assert len(preserving) == 32
    counts = Counter()
    for B in combinations(preserving, 2):
        K = sink(n, B)
        if not K:
            continue
        parts = fibre_data(K, labels)
        if not all(parts):
            continue
        # At most 4^4 transformations including the identity.
        lists = force_lists(K, parts, short(n, B, n**n-1))
        if lists is None:
            continue
        counts["restrictions"] += 1
        counts["proper sink"] += len(K) < n
        choices = [{key: pair[:q] for key, pair in lists.items()} for q in (1, 2)]
        seen = set()
        for a in rows:
            mu = distances(n, B+(a,))
            if mu is None:
                continue
            counts["extensions"] += 1
            if mu in seen:
                continue
            seen.add(mu)
            for choice in choices:
                check_rows(K, labels, parts, choice, mu, counts)
    print("small", sorted(counts.items()), flush=True)
    return counts


def layer_actions(m, k):
    n = m*k
    labels = [x//k for x in range(n)]
    B = []
    for i in range(m-1):
        p = list(range(m))
        p[i], p[i+1] = p[i+1], p[i]
        B.append(tuple(k*p[j]+((x+1) % k if j else 0) for x, j in enumerate(labels)))
    a = tuple(k if 0 < x < k else x for x in range(n))
    return labels, tuple(B)+(a,)


def shortest(n, A, rank):
    root = frozenset(range(n))
    queue = deque([(root, 0)])
    seen = {root}
    while queue:
        S, cost = queue.popleft()
        if len(S) <= rank:
            return cost
        for a in A:
            T = image(S, a)
            if T not in seen:
                seen.add(T)
                queue.append((T, cost+1))
    return None


def layer_test(m, k, counts):
    n = m*k
    labels, A = layer_actions(m, k)
    B = A[:-1]
    K = set(range(n))
    assert all(len(set(a)) == n-k+1 for a in A)
    assert sink(n, B) == K
    assert all(not sink(n, remove(A, i)) for i in range(m-1))
    assert all(distances(n, remove(A, i)) is None for i in range(m))
    parts = fibre_data(K, labels)
    lists = {}
    for j, y in product(range(m), range(n)):
        p, r = divmod(y, k)
        path = tuple(range(j-1, -1, -1))+(0,)
        tail = (0,) if p == 0 else tuple(range(1, p))
        path += (2,)*((r-len(tail)) % k)+tail
        t = action(n, B, path)
        assert len(path) <= 2*m+k and n-len(set(t)) <= 4*(k-1)
        lists[j, y] = ((t, len(path)),)
    check_rows(K, labels, parts, lists, distances(n, A), counts)

    visits = tuple(i for j in range(1, m) for i in range(j-1, -1, -1))+(0,)
    pair = (0, 0, m-1)
    word = pair
    for j in range(2, m):
        word += (0,)+tuple(range(j-1, 0, -1))+pair
    assert len(set(action(n, B, visits))) == m and len(set(action(n, A, word))) == 1
    low = shortest(n, B, m)
    rt = shortest(n, A, 1)
    assert low == len(visits) == comb(m, 2)+1
    assert rt == len(word) == comb(m, 2)+3*m-4
    print("layers", m, k, low, rt, flush=True)


def invariants():
    m, k = 4, 3
    labels, A = layer_actions(m, k)
    n = m*k
    parts = fibre_data(range(n), labels)
    words = short(n, A, comb(m, 2)-1)
    image_tests = kernel_tests = 0
    for w in words:
        I = set(w)
        full = {x for part in parts if set(part) <= I for x in part}
        intact = {w[x] for part in parts if len(image(part, w)) == k for x in part}
        if len(I) == n:
            assert w == tuple(range(n))
            continue
        assert set() < full < I and set() < intact < I
        for v in words:
            if image(I, v) == I:
                assert image(full, v) == full
                image_tests += 1
            induced = {(w[x], w[v[x]]) for x in range(n)}
            if len(induced) == len(I) == len({z for _, z in induced}):
                assert {z for y, z in induced if y in intact} == intact
                kernel_tests += 1
    counts = len(words), image_tests, kernel_tests
    print("invariants", *counts, flush=True)
    return counts


if __name__ == "__main__":
    first = small()
    assert first == Counter({
        "arrays": 27408, "extensions": 75680, "improved": 8224,
        "listed": 266664, "positive": 137584, "proper sink": 164,
        "restrictions": 354, "thresholds": 30672, "unequal": 11864,
    })
    totals = Counter()
    for order, layers in ((4, 3), (4, 4), (4, 5), (4, 6), (5, 3), (5, 4),
                          (6, 3), (7, 3), (8, 3)):
        layer_test(order, layers, totals)
    print("layer totals", sorted(totals.items()), flush=True)
    assert totals == Counter({
        "arrays": 9, "improved": 0, "listed": 910, "positive": 2114,
        "thresholds": 47, "unequal": 9,
    })
    tested = invariants()
    assert tested == (363, 4311, 8868)
