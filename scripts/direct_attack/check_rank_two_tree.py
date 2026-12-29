"""Endpoint bases and simultaneous cuts in the sharp rank-two test."""
from itertools import combinations, combinations_with_replacement, product

from direct_attack.check_deletion_kernels import act, dim, pairs


def trees(n):
    # Assign consecutive names to new points, retaining both orders
    # when two points introduced together occur in later edges.
    def visit(m, parts, tree):
        if len(tree) == n-1:
            assert m == n
            yield tree
            return
        for x in range(min(n, m+1)):
            for y in range(x+1, min(n, max(x+1, m)+1)):
                if parts[x] != parts[y]:
                    joined = [parts[x] if z == parts[y] else z for z in parts]
                    yield from visit(max(m, y+1), joined, tree+[(x, y)])
    yield from visit(0, list(range(n)), [])


def forests(tree):
    n = len(tree)+1
    signs = [0]+[None]*(n-1)
    for _ in tree:
        for x, y in tree:
            if signs[x] is not None:
                signs[y] = 1-signs[x]
            elif signs[y] is not None:
                signs[x] = 1-signs[y]
    assert all(signs[x] != signs[y] for x, y in tree)
    parts = list(range(n))
    graphs = []
    labels = []
    for x, y in tree:
        parts = [parts[x] if z == parts[y] else z for z in parts]
        labels.append(parts)
        graphs.append({(u, v) for u, v in pairs(n)
                       if parts[u] == parts[v] and signs[u] != signs[v]})
    return signs, labels, graphs


def maps_at(tree, H, index):
    # Index zero preserves every graph. A positive index prescribes
    # the one step from the preceding edge to the next.
    k = len(tree)
    n = k+1
    a = [None]*n
    targets = list(H)
    if 0 < index < k:
        targets[index-1] = [tree[index]]
    if index == k:
        targets[-1] = [p for p in combinations_with_replacement(range(n), 2)
                       if p not in H[-1]]

    def visit(j):
        if j == k:
            yield tuple(a)
            return
        x, y = tree[j]
        u, v = a[x], a[y]
        for s, t in targets[j]:
            for z, w in {(s, t), (t, s)}:
                if u not in (None, z) or v not in (None, w):
                    continue
                a[x], a[y] = z, w
                yield from visit(j+1)
        a[x], a[y] = u, v

    return list(visit(0))


def check_steps(tree, signs, labels, H, maps):
    # Check each preserved graph on all its edges, including those
    # added by completing the bipartite components.
    for i, A in enumerate(maps):
        for a in A:
            for j, G in enumerate(H):
                if i != j+1:
                    assert all(act(p, a) in G for p in G)
            if 0 < i < len(tree):
                assert act(tree[i-1], a) == tree[i]
    roots = labels[-2]
    assert len(set(roots)) == 2
    if set(tree[0]).isdisjoint(tree[1]):
        assert roots[tree[0][0]] != roots[tree[1][0]]
    else:
        assert all(len(set(tree[0]) & set(e)) == 1 for e in tree[1:])
    for a in maps[-1]:
        flipped = {roots[x] for x, y in enumerate(a) if signs[x] != signs[y]}
        kept = {roots[x] for x, y in enumerate(a) if signs[x] == signs[y]}
        assert len(kept) == len(flipped) == 1 and not flipped & kept


def cut_positions(n, edges):
    # One representative per cut, normalized to endpoint counts 0,1.
    cuts = {}
    for bits in product((0, 1), repeat=n-1):
        C = (0,)+bits
        counts = [C[x]+C[y] for x, y in edges]
        changes = [i for i in range(1, n) if counts[i] != counts[i-1]]
        if len(changes) == 1 and changes[0] < n-1:
            t = changes[0]
            assert t not in cuts and max(counts)-min(counts) == 1
            cuts[t] = C if min(counts) == 0 else tuple(1-y for y in C)
    return cuts


def keeps(a, C):
    return all(C[x] == C[y] for x, y in enumerate(a))


def check_cuts(n, edges, maps):
    cuts = cut_positions(n, edges)
    possible = both = 0
    for d, e in combinations(sorted(cuts), 2):
        C, D = cuts[d], cuts[e]
        steps = [[a for a in A if (i == d or keeps(a, C)) and
                  (i == e or keeps(a, D))]
                 for i, A in enumerate(maps[1:], 1)]
        if not all(steps):
            continue
        possible += 1
        assert sum(D[x] for x in edges[0]) == 1
        assert not set(edges[0]).isdisjoint(edges[1])
        B = [b for b in maps[0] if keeps(b, D) and not keeps(b, C)]
        R = [c for c in maps[0] if keeps(c, C) and not keeps(c, D)]
        if not B or not R:
            continue
        both += 1
        assert sum(C[x] for x in edges[0]) == 1
        center, = set(edges[0]) & set(edges[1])
        assert all(center in edge for edge in edges[:-1])
        assert all(a[center] == center for A in steps for a in A)
        assert all(a[center] == center for a in maps[0] if keeps(a, C) or keeps(a, D))
    return possible, both


def check(n):
    ordered = supported = sequences = actions = possible = both = 0
    for tree in trees(n):
        ordered += 1
        signs, labels, H = forests(tree)
        maps = []
        # A single empty letter domain rules out the order.
        for i in range(n):
            rows = maps_at(tree, H, i)
            if not rows:
                break
            maps.append(rows)
        if len(maps) != n:
            continue
        supported += 1
        check_steps(tree, signs, labels, H, maps)
        actions += sum(map(len, maps))
        last = {act(tree[-1], a) for a in maps[-1]}
        for p in last:
            edges = tree+[p]
            sequences += 1
            assert dim([[edge.count(x) for x in range(n)] for edge in edges]) == n
            rows = [a for a in maps[-1] if act(tree[-1], a) == p]
            u, v = check_cuts(n, edges, maps[:-1]+[rows])
            possible += u
            both += v
    result = ordered, supported, actions, sequences, possible, both
    print(n, *result, flush=True)
    return result


if __name__ == "__main__":
    expected = {
        3: (2, 2, 18, 6, 0, 0),
        4: (10, 8, 140, 32, 4, 2),
        5: (76, 28, 898, 124, 10, 6),
        6: (808, 136, 7386, 640, 18, 12),
        7: (11048, 504, 55656, 2456, 28, 20),
    }
    for size, counts in expected.items():
        assert check(size) == counts
