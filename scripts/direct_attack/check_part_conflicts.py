"""Exhaustive selection tests and common-layer block controls."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product

from direct_attack.check_deletion_kernels import merging, pairs, remove, sink
from direct_attack.check_rooted_double import action, image, sets


def forced(S, k):
    represented = Counter(x//k for x in S)
    return sorted(x for x in S if represented[x//k] == 1)


def first_words(K, B, k):
    paths = sets(K, B)
    single = {}
    joint = {}
    for S, w in paths.items():
        values = forced(S, k)
        for x in values:
            single.setdefault(x, w)
        for xy in combinations(values, 2):
            joint.setdefault(xy, len(w))
    return paths, single, joint


def conflicts(U, k, joint, L):
    banned = {frozenset((x, y)) for i, j in pairs(len(U))
              for x in U[i] for y in U[j] if joint.get((x, y), L+1) > L}
    closure = {x: {x} for V in U for x in V}
    for x, y in map(tuple, banned):
        for a, b in ((x, y), (y, x)):
            V = U[b//k]
            if len(V) == 2:
                closure[a].update(set(V)-{b})
    for z in closure:
        for X in closure.values():
            if z in X:
                X.update(closure[z])

    def consistent(S):
        return len({x//k for x in S}) == len(S) and all(
            frozenset(e) not in banned for e in combinations(S, 2))

    assert all(consistent(V) for V in closure.values())
    large = [i for i, V in enumerate(U) if len(V) >= 3]
    bad = {frozenset((x, y)) for i, j in combinations(large, 2)
           for x in U[i] for y in U[j] if not consistent(closure[x] | closure[y])}
    return large, banned, bad


def edges(bad, k):
    return {tuple(sorted((x//k, y//k))) for x, y in map(tuple, bad)}


def prune(U, large, bad):
    active = large[:]
    for _ in large:
        for i in active:
            cost = sum(max(sum(frozenset((x, y)) in bad for x in U[i]) for y in U[j])
                       for j in active if j != i)
            if cost < len(U[i]):
                active.remove(i)
                break
        else:
            break
    return active


def forest(V, E):
    """An optimal forest represented by (height, tuple of nested trees)."""
    @lru_cache(None)
    def solve(S):
        if not S:
            return 0, ()
        C = {min(S)}
        while True:
            D = C | {v for e in E if C.intersection(e) for v in e if v in S}
            if C == D:
                break
            C = D
        if C != S:
            d, t = solve(frozenset(C))
            e, u = solve(S-C)
            return max(d, e), t+u
        return min((d+1, ((x, t),)) for x in S for d, t in [solve(S-{x})])
    return solve(frozenset(V))


def choices(U, labels, bad):
    return {v for v in product(*(U[i] for i in labels))
            if all(frozenset(e) not in bad for e in combinations(v, 2))}


def test_branch(B, K, k, single, U, u, L, T, trees):
    n = len(B[0])
    selected = {}

    def visit(t, tree, ancestors):
        i, children = tree
        w = action(n, B, t)
        z = min(x for x in K if w[x]//k == i)
        v = single[z]+t
        assert len(v) <= L-T
        selected[i] = w[z]
        assert w[z] in U[i]
        points = forced(image(K, action(n, B, v)), k)
        assert set(ancestors+[w[z]]) <= set(points)
        for child in children:
            visit(v, child, ancestors+[w[z]])

    for tree in trees:
        visit(u, tree, [])
    return selected


def compare(B, K, k, single, joint, u, stats):
    n = len(B[0])
    m = n//k
    T = max(1, max(map(len, single.values())))
    S = image(K, action(n, B, u))
    U = [sorted(x for x in S if x//k == i) for i in range(m)]
    previous = None
    for q in range(2, m+2):
        L = len(u)+q*T
        available = {xy for xy, t in joint.items() if t <= L}
        if previous == available:
            continue
        previous = available
        large, banned, bad = conflicts(U, k, joint, L)
        stats['tests'] += 1
        stats['mixed'] += bool(large) and any(len(V) == 2 for V in U)
        stats['propagated'] += len(bad-banned)
        full = choices(U, range(m), banned)
        reduced = choices(U, large, bad)
        assert {tuple(x[i] for i in large) for x in full} == reduced
        active = prune(U, large, bad)
        stats['pruned'] += len(large)-len(active)
        assert choices(U, active, bad) == {tuple(x[i] for i in active) for x in full}
        E = edges(bad, k)
        for labels in (large, active) if large != active else (large,):
            d, trees = forest(labels, E)
            stats['height'] = max(stats['height'], d)
            if len(u)+(d+1)*T > L:
                continue
            values = test_branch(B, K, k, single, U, u, L, T, trees)
            assert any(all(x[i] == value for i, value in values.items()) for x in full)
            stats['forest'] += 1


def small(m, palette):
    k = 3
    n = m*k
    a = tuple((x+k) % n for x in range(n))
    stats = Counter()
    for maps in product(palette, repeat=m):
        b = tuple(k*i+x for i, row in enumerate(maps) for x in row)
        stats['sets'] += 1
        if len(set(b)) == n:
            continue
        B = (a, b)
        K = sink(n, B)
        if not K:
            continue
        paths, single, joint = first_words(K, B, k)
        if min(map(len, paths)) != m:
            continue
        assert set(single) == K
        stats['rooted'] += 1
        for u in ((), (1,)):
            compare(B, K, k, single, joint, u, stats)
    print("cycle", m, dict(sorted(stats.items())))
    return stats


def binary_chains():
    # Synthetic prohibitions exercise conflicts created strictly by
    # propagation. They need not be generated by a transformation monoid.
    cases = 0
    for b in range(1, 6):
        U = [tuple(range(3))]+[(3*i, 3*i+1) for i in range(1, b+1)]
        U.append(tuple(range(3*b+3, 3*b+6)))
        for bits, x, y in product(product((0, 1), repeat=b), U[0], U[-1]):
            first = [V[i] for i, V in zip(bits, U[1:])]
            other = [V[1-i] for i, V in zip(bits, U[1:])]
            skip = set(zip([x]+first, other+[y]))
            joint = {(z, w): 1 for i, j in pairs(b+2) for z in U[i] for w in U[j]
                     if (z, w) not in skip}
            large, banned, bad = conflicts(U, 3, joint, 1)
            assert bad == {frozenset((x, y))} and not bad & banned
            full = choices(U, range(b+2), banned)
            assert {tuple(v[i] for i in large) for v in full} == choices(U, large, bad)
            cases += 1
    print("synthetic binary chains", cases)
    assert cases == 558


def block_letters(h, r, k):
    m = 2*h*r
    n = m*k
    B = []
    for i in range(2*h):
        row = []
        eta = i if i < k else 1
        for j, p, z in product(range(2*h), range(r), range(k)):
            if i == 2*h-1:
                p = (p+int(j == 0)) % r
            else:
                j += int(j == i)-int(j == i+1)
            z = eta if j < h else (z+1) % k
            row.append((j*r+p)*k+z)
        B.append(tuple(row))
    a = (r*k,)+(1,)*(k-1)+tuple(range(k, n))
    return tuple(B), a


def reset_path(h, r, k, B, a, low):
    A = B+(a,)
    S = image(range(len(a)), action(len(a), A, low))
    word = list(low)

    def step(i):
        nonlocal S
        S = image(S, A[i])
        word.append(i)
        assert len({x//k for x in S}) == len(S)

    def move(x):
        j, p = divmod(x//k, r)
        for i in reversed(range(j)):
            step(i)
        for _ in range((-p) % r):
            step(2*h-1)

    m = 2*h*r
    for _ in range(m-1):
        if len({x//(k*r) for x in S}) == 1:
            move(min(S))
            step(0)
            step(0)
            step(2*h)
        move(min(S))
        y = min(x for x in S if x//(k*r) > 0)
        move(y)
        step(0)
        step(2*h)
    assert len(S) == 1 and len(set(action(len(a), A, word))) == 1
    return len(word)


def direct_images(k, A, C):
    n = len(A[0])
    paths = sets(range(n), A)
    cost = min(len(w) for S, w in paths.items() if len(S) == 1)
    for S, w in paths.items():
        if not w or len(w) > C:
            continue
        counts = Counter(x//k for x in S)
        assert max(counts.values()) == k and min(counts.values()) < k
    assert cost > C
    return cost, len(paths)


def blocks(h, r, k):
    m = 2*h*r
    n = m*k
    B, a = block_letters(h, r, k)
    A = B+(a,)
    K = set(range(n))
    assert all(len(set(b)) == n-h*r*(k-1) for b in B)
    assert sink(n, B) == K
    assert all(not sink(n, remove(A, i)) for i in range(len(B)))
    assert set(merging(n, B)) == {(x, y) for x, y in pairs(n) if x//k == y//k}
    C = h*(h+1)//2
    low = [0]+[i for j in range(h, 2*h) for i in reversed(range(h-1, j))]
    assert len(low) == C+1 and len(set(action(n, B, low))) == m
    paths, single, joint = first_words(K, B, k)
    assert min(len(w) for S, w in paths.items() if len(S) == m) == C+1
    assert set(single) == K
    for S, w in paths.items():
        if w:
            assert len({x % k for x in S if x < h*r*k}) == 1
            assert len([x for x in S if x < h*r*k]) == h*r
    U = [sorted(x for x in set(B[0]) if x//k == i) for i in range(m)]
    large, banned, bad = conflicts(U, k, joint, 2*n+1)
    assert large == list(range(h*r, m)) and bad == banned
    assert edges(bad, k) == {(i, j) for i, j in combinations(large, 2) if i//r == j//r}
    assert len(bad) == h*r*(r-1)//2*k*(k-1)
    depth, trees = forest(large, edges(bad, k))
    assert depth == r
    selection = test_branch(B, K, k, single, U, (0,), 1+(r+1)*n, n, trees)
    assert all(x % k == y % k for x, y in combinations(selection.values(), 2)
               if x//(k*r) == y//(k*r))
    reset = reset_path(h, r, k, B, a, low)
    exact = direct_images(k, A, C) if n <= 36 else None
    if exact:
        assert exact[0] <= reset
    print("blocks", (h, r, k), n, C+1, len(paths), len(bad), reset, exact)
    return len(paths), len(bad), reset, exact


if __name__ == "__main__":
    binary_chains()
    assert small(3, list(product(range(3), repeat=3))) == dict(
        forest=48570, height=3, mixed=7074, propagated=0, pruned=42570,
        rooted=18375, sets=19683, tests=37488)
    palette = [(0, 1, 2), (1, 2, 0), (0, 0, 0), (0, 0, 1), (0, 1, 1),
               (1, 2, 1), (2, 1, 0), (2, 0, 2)]
    assert small(4, palette) == dict(
        forest=10716, height=4, mixed=2750, propagated=0, pruned=14796,
        rooted=3935, sets=4096, tests=7922)
    for size, expected in [
            ((2, 2, 3), (49, 12, 38, (23, 6411))),
            ((2, 3, 3), (49, 36, 62, (35, 116907))),
            ((3, 2, 3), (178, 18, 64, (42, 282773))),
            ((3, 2, 5), (1046, 60, 64, None)),
            ((3, 4, 4), (477, 216, 148, None)),
            ((4, 2, 5), (6266, 80, 95, None)),
            ((4, 3, 3), (769, 72, 143, None))]:
        assert blocks(*size) == expected
