"""Exhaustive small controls for splitting, terminal components and equality."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb

from direct_attack.check_deletion_kernels import merging, pairs, parts, reach, sink


def moved(a):
    return tuple(i for i, x in enumerate(a) if x != i)


def perm(a):
    return len(set(a)) == len(a)


def semi(a):
    return len({a[i] for i in moved(a)}) == 1


def transposition(a):
    return perm(a) and len(moved(a)) == 2


def unit(n, x, y):
    return tuple(y if i == x else i for i in range(n))


def images(a):
    """All direct subset images of a single map, indexed by bit masks."""
    out = [0]
    for y in a:
        out += [s | (1 << y) for s in out]
    return tuple(out)


def distances(start, actions):
    dist = {start: 0}
    queue = [start]
    for s in queue:
        for a in actions:
            t = a[s]
            if t not in dist:
                queue.append(t)
                dist[t] = dist[s]+1
    return dist


def reset(n, actions):
    dist = distances((1 << n)-1, actions)
    return min((dist[s] for s in dist if s.bit_count() == 1), default=None)


def splitting(n):
    letters = list(product(range(n), repeat=n))
    action = {a: images(a) for a in letters}
    split = {a: [unit(n, x, a[x]) for x in moved(a)] if semi(a) else [a]
             for a in letters}
    tests = 0
    for k in range(4):
        for A in combinations(letters, k):
            old = [action[a] for a in A]
            new = [action[b] for a in A for b in split[a]]
            for s in range(1, 1 << n):
                d = distances(s, old)
                e = distances(s, new)
                for t in range(1, 1 << n):
                    x = min((v for u, v in d.items() if u & ~t == 0), default=None)
                    y = min((v for u, v in e.items() if u & ~t == 0), default=None)
                    assert (x is None) == (y is None) and (x is None or x <= y)
                    tests += 1
    print(f"n={n} split source-target comparisons={tests}")


def graph_check(n, A):
    P = [a for a in A if perm(a)]
    arcs = {(i, a[i]) for a in A if semi(a) for i in moved(a)}
    queue = list(arcs)
    for x, y in queue:
        for a in P:
            arc = a[x], a[y]
            if arc not in arcs:
                arcs.add(arc)
                queue.append(arc)

    def steps(x):
        return [j for i, j in arcs if i == x]

    R = reach(range(n), steps)
    terminal = {f for f in parts(range(n), steps) if R[next(iter(f))] == f}
    support = [{f for f in terminal if f <= R[i]} for i in range(n)]
    G = {(i, j) for i, j in pairs(n) if support[i].isdisjoint(support[j])}
    assert G == set(pairs(n)) - merging(n, A).keys()
    d = distances((1 << n)-1, [images(a) for a in A])
    assert min(s.bit_count() for s in d) == len(terminal)
    if len(sink(n, A)) == n:
        assert sum(map(len, terminal)) == n


def tree_cycle(n, A):
    """Recognize the stated construction directly on rows, allowing k=1."""
    P = [a for a in A if perm(a)]
    U = [a for a in A if not perm(a)]
    if not all(transposition(a) for a in P) or not all(len(moved(a)) == 1 for a in U):
        return None
    orbits = list(parts(range(n), lambda x: (a[x] for a in P)))
    k = len(orbits)
    if len(P) != n-k or len(U) != k or min(map(len, orbits)) < 2:
        return None
    block = {x: i for i, O in enumerate(orbits) for x in O}
    incoming = {}
    outgoing = {}
    for a in U:
        x, = moved(a)
        y = a[x]
        incoming[block[y]] = y
        outgoing[block[x]] = x, block[y]
    if len(incoming) != k or len(outgoing) != k:
        return None
    i = 0
    seen = set()
    while i not in seen:
        seen.add(i)
        x, j = outgoing[i]
        y = incoming[i]
        if x != y and sum(a[y] != y for a in P) == 1:
            return None
        i = j
    if len(seen) != k:
        return None
    return tuple(sorted(map(len, orbits)))


def canonical(A):
    """Minimum tuple of sorted rows under all simultaneous relabellings."""
    def relabel(p):
        inv = [p.index(x) for x in range(len(p))]
        return tuple(sorted(''.join(str(p[a[i]]) for i in inv) for a in A))
    return min(relabel(p) for p in permutations(range(len(A[0]))))


def extremal(n, only_swaps=False):
    letters = [a for a in product(range(n), repeat=n)
               if moved(a) and (perm(a) or semi(a))]
    if only_swaps:
        letters = [a for a in letters if len(moved(a)) == 1 or transposition(a)]
    action = {a: images(a) for a in letters}
    graphs = 0
    if not only_swaps:
        for k in range(4):
            for A in combinations(letters, k):
                graph_check(n, A)
                graphs += 1
    total = strong = ordinary = 0
    exceptions = Counter()
    by_orbits = Counter()
    for A in combinations(letters, n):
        actions = [action[a] for a in A]
        t = reset(n, actions)
        minimal = t is not None and all(reset(n, actions[:i]+actions[i+1:]) is None
                                        for i in range(n))
        shape = tree_cycle(n, A)
        assert not shape or minimal
        if not minimal:
            continue
        total += 1
        if len(sink(n, A)) < n:
            assert not shape
            continue
        strong += 1
        assert all(perm(a) or len(moved(a)) == 1 for a in A)
        assert t <= (n-1)**2
        graph_check(n, A)
        if not shape:
            assert n == 4
            exceptions[canonical(A), t] += 1
            continue
        ordinary += 1
        by_orbits[shape] += 1
        if len(shape) > 1:
            assert t <= n-1 + sum(comb(m, 2) for m in shape)
    print(f"n={n} graphs={graphs} choices={comb(len(letters), n)} minimal={total} "
          f"strong={strong} tree_cycle={ordinary} shapes={sorted(by_orbits.items())}")
    for (rows, t), count in sorted(exceptions.items()):
        print("exception", *rows, f"rt={t} count={count}")
    return total, strong, ordinary, len(exceptions)


def two_targets():
    a = (0, 1, 0, 1)
    b = (2, 3, 1, 0)
    u, v = unit(4, 2, 0), unit(4, 3, 1)
    assert reset(4, [images(a), images(b)]) is None
    image = set(range(4))
    for c in (u, v, b, u, b, u):
        image = {c[x] for x in image}
    assert image == {0}


if __name__ == "__main__":
    two_targets()
    for n in (2, 3):
        splitting(n)
    expected = {2: (0, 0, 0, 0), 3: (6, 6, 6, 0),
                4: (300, 228, 96, 6), 5: (4700, 1520, 1520, 0)}
    for n, counts in expected.items():
        assert extremal(n, only_swaps=(n == 5)) == counts
