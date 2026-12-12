"""Small reference evaluator for (FA1)-(FA5). Use tiny inputs for enumeration."""
from argparse import ArgumentParser
from itertools import combinations, product
from math import comb


def reduced(m, q, r, mode):
    """Return (n, m, r, mode, upper limit) after the size changes."""
    assert m >= 0 and q > m and r >= 1
    B = comb(m + 2, 2)
    K = B - 1
    N = K + {'general': 1, 'arbitrary': 2, 'reachable': max(m, 2)}[mode]
    if m == 0:
        return 2, 0, 1, mode, 1
    if m == 6 and mode != 'general':
        # (FA8) uses the earlier computer-assisted bounds.
        N = 21 if mode == 'reachable' else 17
        B = 24
    if q >= N + B - 2:
        return N, m, 0, mode, B
    b = min(r, q + m)
    return q + b, m, b, mode, min(q, B)


def image(S, f):
    return frozenset(f[x] for x in S)


def path(start, letters, target):
    todo = [start]
    seen = {start}
    for S in todo:
        if target(S):
            return True
        for f in letters:
            U = image(S, f)
            if U not in seen:
                seen.add(U)
                todo.append(U)
    return False


def graphs(n, S, A, mode, letters):
    Q = frozenset(range(n))
    if mode == 'general':
        return path(Q, letters, lambda U: not A <= U)
    # Reachability from and to a root.
    for backward in (False, True):
        seen = {0}
        while True:
            old = len(seen)
            for f in letters:
                if backward:
                    seen.update(x for x in Q if f[x] in seen)
                else:
                    seen.update(image(seen, f))
            if old == len(seen):
                break
        if len(seen) != n:
            return False
    if not all(path(frozenset(p), letters, lambda U: len(U) == 1)
               for p in combinations(Q, 2)):
        return False
    return mode == 'arbitrary' or path(Q, letters, S.__eq__)


def bitrow(S):
    return sum(1 << x for x in S)


def insert(row, pivots):
    while row:
        i = row.bit_length() - 1
        if i not in pivots:
            return {**pivots, i: row}
        row ^= pivots[i]
    return None


def push(row, f):
    result = 0
    for x, y in enumerate(f):
        if row >> x & 1:
            result ^= 1 << y
    return result


def flags(pool, L, rows, dim, d, basis, pivots, twins):
    # Each pair in twins is interchangeable in the time table.
    # Keep the occupied positions first until a basis row splits them.
    # All basis rows contain the same marked point. Linear membership
    # of an output with that coordinate one gives affine membership.
    if d == L:
        yield pool
        return
    def grow(start, selected, P, twins):
        for i in range(start, len(rows)):
            if any(not (rows[i] & x) and rows[i] & y for x, y in twins):
                continue
            split = [(x,y) for x,y in twins if bool(rows[i] & x) == bool(rows[i] & y)]
            new = insert(rows[i], P)
            if new is None:
                continue
            ext = selected + [rows[i]]
            keep = [f for f in pool if all(
                (v := push(b, f)) & 1 and insert(v, new) is None for b in basis)]
            if len(new) <= dim - (L - 1 - d):
                if keep:
                    yield from flags(keep, L, rows, dim, d+1, basis+ext, new, split)
                # Adding further directions enlarges the current target.
                yield from grow(i+1, ext, new, split)
    yield from grow(0, [], pivots, twins)


def tables(n, s, L, boundary, symmetry):
    # Order the cross matrix lexicographically in both directions.
    # The boundary separates marks from unmarked members of S.
    m = n-s
    def cross():
        for base in range(1, L+1):
            for count in range(min(m, s)+1):
                for X in combinations(range(s), count):
                    for vals in product(range(base+1, L+1), repeat=count):
                        row = [base]*s
                        for i, v in zip(X, vals):
                            row[i] = v
                        yield row
    P = [[L if i == j else 0 for i in range(n)] for j in range(n)]
    def assign(y):
        if y == n:
            yield P
            return
        for row in cross():
            if symmetry:
                if y > s and row < P[y-1][:s]:
                    continue
                if any(x != boundary and row[x-1] > row[x] and
                       P[x-1][s:y] == P[x][s:y] for x in range(1, s)):
                    continue
            for x, v in enumerate(row):
                P[x][y] = P[y][x] = v
            for tail in product(range(1, L+1), repeat=y-s):
                for x, v in enumerate(tail, s):
                    P[x][y] = P[y][x] = v
                yield from assign(y+1)
    yield from assign(s)


def maps(P, L):
    n = len(P)
    f = []
    def assign(x):
        if x == n:
            yield tuple(f)
            return
        for y in range(n):
            if all(P[y][z] <= P[x][i]+1 for i, z in enumerate(f)):
                f.append(y)
                yield from assign(x+1)
                f.pop()
    yield from assign(0)


def threshold(n, m, r, mode, L, symmetry=True):
    s = n - m
    S, A = frozenset(range(s)), frozenset(range(r))
    tail = mode == "general" and r == 0
    if tail:
        A = frozenset({0})
    b = bitrow(S)
    if r and L > n-r:
        return None
    if r:
        rows = [bitrow(A) | bitrow(X) for X in combinations(range(r, n), s-r)]
    for P in tables(n, s, L, len(A), symmetry):
        pool = list(maps(P, L))
        if tail:
            a = [0] + P[0][1:]
            pool = [f for f in pool if all(a[y] <= a[x]+1 for x, y in enumerate(f))]
        if not graphs(n, S, A, mode, pool):
            continue
        if not r:
            return pool
        twins = []
        if symmetry:
            for i in range(r, n-1):
                if i+1 != s and all(P[i][x] == P[i+1][x]
                                    for x in range(n) if x not in (i, i+1)):
                    twins.append((1 << i, 1 << (i+1)))
        for D in flags(pool, L, rows, n-r, 1, [b], insert(b, {}), twins):
            if graphs(n, S, A, mode, D):
                return D
    return None


def evaluate(n, m, r, mode, upper):
    for L in range(upper, 0, -1):
        D = threshold(n, m, r, mode, L)
        if D:
            return L, D
    raise AssertionError("Empty extremal domain")


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('m', type=int)
    parser.add_argument('q', type=int)
    parser.add_argument('r', type=int)
    parser.add_argument('--mode', choices=['reachable', 'arbitrary', 'general'],
                        default='reachable')
    parser.add_argument('--evaluate', action='store_true',
                        help='Enumerate the reduced formula, practical at tiny sizes')
    args = parser.parse_args()
    case = reduced(args.m, args.q, args.r, args.mode)
    print('n, m, r, mode, upper =', case)
    if args.evaluate:
        import sys
        sys.setrecursionlimit(max(sys.getrecursionlimit(), 10*case[0]+100))
        L, D = evaluate(*case)
        print('value =', L, 'reduced alphabet =', D)
