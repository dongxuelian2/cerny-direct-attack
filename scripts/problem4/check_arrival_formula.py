"""Independent finite controls for the first-appearance size changes."""
from collections import deque
from functools import cache
from itertools import combinations, product, permutations
from math import comb

from arrival_formula import evaluate, image, reduced, tables, threshold
from defect_two import construct_one, construct as two
from two_block_family import construct


def pair_bfs(rows, S):
    """Exact first simultaneous arrivals and first collision."""
    n = len(rows[0])
    times = [[None]*n for _ in range(n)]
    queue = deque(combinations(sorted(S), 2))
    for x, y in queue:
        times[x][y] = times[y][x] = 0
    while queue:
        x, y = queue.popleft()
        d = times[x][y]+1
        for f in rows:
            a, b = f[x], f[y]
            if a == b:
                return d, times
            if times[a][b] is None:
                times[a][b] = times[b][a] = d
                queue.append((a, b))
    return None, times


def connectivity(rows):
    n = len(rows[0])
    Q = range(n)
    # Check all vertices and pair mergers by reverse exploration.
    for reverse in (False, True):
        reached = {0}
        while True:
            old = len(reached)
            for f in rows:
                if reverse:
                    reached.update(x for x in Q if f[x] in reached)
                else:
                    reached.update(image(reached, f))
            if len(reached) == old:
                break
        if old != n:
            return False
    todo = [(x, x) for x in Q]
    seen = set(todo)
    inverse = []
    for f in rows:
        inv = [[] for _ in Q]
        for x, y in enumerate(f):
            inv[y].append(x)
        inverse.append(inv)
    for x, y in todo:
        for inv in inverse:
            for u, v in product(inv[x], inv[y]):
                p = (min(u, v), max(u, v))
                if p not in seen:
                    seen.add(p)
                    todo.append(p)
    return len(seen) == n*(n+1)//2


def select(rows, S):
    n = len(rows[0])
    H = set(range(n)) - S
    # First paths by ordinary vertex BFS, carrying actual images.
    todo = [(x, S) for x in sorted(S)]
    seen = set(S)
    charged = set(H)
    covered = set(S)
    for x, D in todo:
        if x not in covered:
            charged.update(S-D)
            covered.update(D)
        for f in rows:
            y = f[x]
            if y not in seen:
                seen.add(y)
                todo.append((y, image(D, f)))
    assert len(seen) == n and len(charged) <= comb(len(H)+2, 2)-1
    return sorted(charged), sorted(set(range(n))-charged)


def schema(f, W, R):
    key = {x: i for i, x in enumerate(W)}
    ext = sorted(set(image(W, f))-set(W))
    key.update({x: len(W)+i for i, x in enumerate(ext)})
    Z = sorted(key[x] for x in image(R, f) if x in W)
    assert len(image(R, f)) == len(R) and not image(R, f) & image(W, f)
    assert len(ext) <= len(Z)
    return [key[f[x]] for x in W], Z


def layers(rows, L, m):
    # Exact minimum covers by splitting on the two endpoints of one edge.
    @cache
    def cover(E):
        if not E:
            return 0
        return 1+min(cover(frozenset(e for e in E if x not in e)) for x in min(E))
    pairs = list(combinations(range(len(rows[0])), 2))
    E = set()
    tau = [0]
    for i in range(1, L-1):
        E = {(x, y) for x, y in pairs if any(
            f[x] == f[y] or tuple(sorted((f[x], f[y]))) in E for f in rows)}
        if L-1-m <= i:
            tau.append(cover(frozenset(E)))
    return [m-x for x in reversed(tau[1:])]


def change(z, size):
    rows, S = z['rows'], frozenset(z['S'])
    m = len(rows[0])-len(S)
    L, times = pair_bfs(rows, S)
    W, R = select(rows, S)
    k, u = len(W), size-len(W)
    assert L >= m+2 and R and u >= max(m, 2)
    ds = layers(rows, L, m)
    assert len(ds) == m and min(ds) >= 0
    assert k <= 2*m + sum(min(i, d) for i, d in enumerate(ds))
    for y in W:
        if y not in S:
            a = min(t for t in times[y] if t is not None)
            assert all(times[x][y] == a for x in R)
    newS = frozenset([i for i, x in enumerate(W) if x in S]+list(range(k, size)))
    D = []
    for f in rows:
        internal, Z = schema(f, W, R)
        assert u >= len(Z)
        D.append(internal+Z+list(range(k+len(Z), size)))
    # A cycle and an adjacent swap generate both independent reorderings.
    D.append(list(range(k))+list(range(k+1, size))+[k])
    swap = list(range(size))
    swap[k], swap[k+1] = swap[k+1], swap[k]
    D.append(swap)
    assert connectivity(D)
    assert pair_bfs(D, newS)[0] == L
    old, new = frozenset(range(len(rows[0]))), frozenset(range(size))
    for ch in z['reaching']:
        i = 'ab'.index(ch)
        f = rows[i]
        missing = len(R)-len(old.intersection(R))
        used = [W.index(f[x]) for x in R if x in old and f[x] in W]
        # Permute the new inputs to occupy exactly the selected exits.
        keep = [x for x in range(k, size) if D[i][x] in used]
        stay = [x for x in range(k, size) if D[i][x] >= k]
        take = u-missing-len(keep)
        assert 0 <= take <= len(stay) and missing == u-len(new-set(range(k)))
        new = image((new & set(range(k))) | set(keep+stay[:take]), D[i])
        old = image(old, f)
        assert {W[x] for x in new if x < k} == old.intersection(W)
        assert len(old)-len(new) == len(R)-u
    assert old == S and new == newS
    # Use one extra protected point beyond the minimum path length.
    end = size+L
    chain = [k]+list(range(size, end))
    padded = [f+chain[1:] for f in D]
    for x, y in zip(chain, chain[1:]):
        g = list(range(end))
        g[x], g[y] = y, x
        padded.append(g)
    start = newS.union(chain)
    assert connectivity(padded) and pair_bfs(padded, start)[0] == L
    # Every suffix preimage of the last two points meets the starting set.
    layer = {frozenset([x]) for x in chain[-2:]}
    for _ in range(L-1):
        layer = {frozenset(i for i, y in enumerate(f) if y in X)
                 for X in layer for f in padded}
        assert all(start & X for X in layer)
    return k


def direct(rows, S, A):
    todo = [(S, 0)]
    seen = {S}
    for X, d in todo:
        if len(X) < len(S) or not X.issuperset(A):
            return d
        for f in rows:
            Y = image(X, f)
            if Y not in seen:
                todo.append((Y, d+1))
                seen.add(Y)
    return None


def bypass():
    # Explicitly materialize all partial matchings for j <= 4.
    # Compare abstract exit and slot demands to realized assignments.
    paths = pairs = 0
    for j in range(5):
        U = frozenset(range(j))
        subsets = [frozenset(X) for i in range(j+1) for X in combinations(U, i)]
        partial = []
        for left in subsets:
            for right in permutations(U, len(left)):
                partial.append((U-left, U-set(right), dict(zip(left, right))))
        for slots, targets in product(subsets, repeat=2):
            if len(slots)+len(targets) <= 2:
                for t in range(3-len(slots)-len(targets)):
                    assert any(slots <= X and targets <= Y and len(X)+t <= 2
                               for X, Y, M in partial)
                    pairs += 1
            for u in range(2, 8):
                for h in range(u+1):
                    hp = h+len(targets)-len(slots)
                    if not 0 <= hp <= u:
                        continue
                    # X,Y are slots and targets retained at the reservoir.
                    for X, Y, M in partial:
                        if len(X) > u or len(Y & targets) > u-h or len(Y-targets) > h:
                            continue
                        actual = (Y & targets) | {v for x,v in M.items() if x in slots}
                        after = h+len(Y & targets)-len(X & slots)
                        if actual == targets and after == hp:
                            break
                    else:
                        raise AssertionError((j,u,h,slots,targets))
                    paths += 1
    print('slot and exit checks', paths, 'pair demands', pairs)


def rank_family(family):
    # Eliminate the highest bit of each ordinary set row independently.
    pivots = {}
    for X in family:
        row = sum(1 << x for x in X)
        while row:
            pivot = row.bit_length()
            if pivot not in pivots:
                pivots[pivot] = row
                break
            row ^= pivots[pivot]
    return len(pivots)


def protected_strip():
    trials = 0
    for q in (16, 17, 18):
        base = construct(q-10, 5, 1)
        for r in range(1, 7):
            example = construct(q+r-11, 5, r)
            A = frozenset(range(r))
            S = frozenset(example['S'])
            def project(X):
                return frozenset(0 if x < r else x-r+1 for x in X)
            rows = example['rows']
            collapsed = []
            for f in rows:
                exits = image(A, f)-A
                assert len(exits) <= 1
                z = next(iter(exits)) if exits else 0
                collapsed.append([max(0,x-r+1) for x in [z]+f[r:]])
            assert collapsed == base['rows']
            old, new = {S}, {project(S)}
            L = min(q, 17)
            for d in range(L):
                assert all(A <= X and len(X) == len(S) for X in old)
                assert new == {project(X) for X in old}
                assert rank_family(old) == rank_family(new)
                if q == L:
                    assert rank_family(old) == d+1
                old |= {image(X, f) for X in old for f in rows}
                new |= {image(X, f) for X in new for f in collapsed}
            assert any(not A <= X or len(X) < len(S) for X in old)
            assert any(0 not in X or len(X) < q-5 for X in new)
            trials += 1
    print('binary protected projections', trials)


def main():
    bypass()
    if not __debug__:
        raise RuntimeError('Enable assertions for the controls')
    protected_strip()
    count = 0
    for m in range(1, 8):
        N = comb(m+2, 2)-1+max(2, m)
        for n in [N+3, N+9]:
            if m == 1:
                z = construct_one(n, 1)
            elif m == 2:
                z = two(n, 1)
            else:
                z = construct(n-2*m+1, m-1, 1)
            k = change(z, N)
            count += 1
        if m == 6:
            assert reduced(6, 43, 1, 'reachable') == (21, 6, 0, 'reachable', 24)
            assert reduced(6, 39, 1, 'arbitrary') == (17, 6, 0, 'arbitrary', 24)
            for size in [17, 21]:
                assert change(z, size) <= 15
                count += 1
            print('defect 6 targets 17 and 21, support', k)
            continue
        assert reduced(m, N+comb(m+2, 2)-2, 3, 'reachable')[:3] == (N, m, 0)
        print('defect', m, 'target', N, 'support', k)
    print('size changes', count)
    # An independent tiny-domain audit of the full-set avoidance argument.
    # In the incompressible case, all marks retained through m steps
    # must survive every word from Q.
    count = 0
    Q = frozenset(range(3))
    for f, g in combinations(product(range(3), repeat=3), 2):
        rows = [f, g]
        S = frozenset([0, 1])
        if direct(rows, S, set()) is not None:
            continue
        mandatory = S & image(S, f) & image(S, g)
        todo = [Q]
        for X in todo:
            assert mandatory <= X
            for a in rows:
                Y = image(X, a)
                if Y not in todo:
                    todo.append(Y)
        count += 1
    print('incompressible cases', count)
    L, D = evaluate(*reduced(1, 6, 2, 'general'))
    assert L == 3 and direct(D, frozenset(range(2)), set()) == L
    todo = [frozenset(range(3))]
    for X in todo:
        if 0 not in X:
            break
        for f in D:
            Y = image(X, f)
            if Y not in todo:
                todo.append(Y)
    else:
        raise AssertionError("The distinguished point is unavoidable")
    for n, m, r, answer in [(3,1,1,2),(4,1,1,3),(4,1,2,2),(4,2,1,3)]:
        for mode in ['general', 'reachable', 'arbitrary']:
            L, D = evaluate(n, m, r, mode, answer)
            assert L == answer and direct(D, frozenset(range(n-m)), set(range(r))) == L
    assert threshold(4,1,0,'arbitrary',4) is None
    assert threshold(4,1,1,'reachable',4) is None
    print('12 formula witnesses and 2 negative controls passed')
    # Complete permutation orbits of the cross matrix with two outside
    # points and one protected point. Keep the last edge in the key.
    def orbit_keys(symmetry):
        result = set()
        count = 0
        for P in tables(5, 3, 3, 1, symmetry):
            key = min(tuple(P[y][x] for y in H for x in (0, *pair)) + (P[3][4],)
                      for H in ((3, 4), (4, 3)) for pair in ((1, 2), (2, 1)))
            result.add(key)
            count += 1
        return result, count
    full, total = orbit_keys(False)
    pruned, left = orbit_keys(True)
    assert full == pruned and left < total
    print('pair tables', total, 'retained', left, 'orbits', len(full))
    trials = 0
    for n in range(2, 5):
        for m in range(n-1):
            for r in range(n-m):
                for mode in ['reachable','arbitrary','general']:
                    for L in range(1, min(4, n-r+1)+1):
                        case = n, m, r, mode, L
                        value = threshold(*case)
                        assert bool(value) == bool(threshold(*case, symmetry=False)), case
                        trials += 1
    print('symmetric versus labeled threshold tests', trials)


if __name__ == '__main__':
    main()
