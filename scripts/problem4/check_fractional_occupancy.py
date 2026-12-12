"""Exact small controls for the two clique polytopes and the dense odd argument."""
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from random import Random

from check_arrival_formula import connectivity


def eliminate(rows, size):
    a = [list(map(F, row)) for row in rows]
    r = 0
    for j in range(size):
        pivot = next((i for i in range(r, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[pivot], a[r] = a[r], a[pivot]
        a[r] = [v/a[r][j] for v in a[r]]
        for i in range(len(a)):
            if i != r and a[i][j]:
                a[i] = [x-a[i][j]*y for x, y in zip(a[i], a[r])]
        r += 1
    return r, a


@cache
def positive_vertices(U, edges):
    if not U:
        return ((),)
    cliques = []
    for size in range(len(U), 0, -1):
        for C in combinations(U, size):
            if all(xy in edges for xy in combinations(C, 2)):
                if not any(set(C) <= D for D in cliques):
                    cliques.append(set(C))
    result = set()
    for chosen in combinations(cliques, len(U)):
        system = [[int(x in C) for x in U]+[1] for C in chosen]
        r, a = eliminate(system, len(U))
        if r < len(U):
            continue
        y = tuple(row[-1] for row in a)
        if min(y) > 0 and all(sum(y[i] for i, x in enumerate(U) if x in C) <= 1
                              for C in cliques):
            result.add(y)
    return tuple(result)


@cache
def optimize(U, edges):
    points = set()
    for size in range(1, len(U)+1):
        for support in combinations(U, size):
            restricted = edges.intersection(combinations(support, 2))
            for y in positive_vertices(support, restricted):
                row = dict(zip(support, y))
                points.add(tuple(row.get(x, 0) for x in U))
    value = max(map(sum, points))
    optimal = [x for x in points if sum(x) == value]
    r, _ = eliminate(optimal, len(U))
    return value, r-1


def layers(rows, S):
    Q = tuple(range(len(rows[0])))
    pairs = frozenset(combinations(Q, 2))
    edges = frozenset()
    forward = frozenset(combinations(sorted(S), 2))
    suffix = []
    prefix = []
    while True:
        U = tuple(sorted(set().union(*forward)))
        missing = frozenset(combinations(U, 2))-forward
        prefix.append((forward, optimize(U, missing)))
        suffix.append((edges, optimize(Q, edges)))
        if any(f[x] == f[y] for x, y in forward for f in rows):
            break
        expanded = forward.union(tuple(sorted((f[x], f[y]))) for x, y in forward for f in rows)
        assert expanded != forward
        forward = expanded
        edges = edges.union((x, y) for x, y in pairs
                            if any(f[x] == f[y] or tuple(sorted((f[x], f[y]))) in edges
                                   for f in rows))
    L = len(prefix)
    equal = slack = fractional = 0
    for i in range(L):
        seen, (g, b) = prefix[i]
        if i:
            assert prefix[i-1][1] < prefix[i][1]
            assert suffix[i-1][1] > suffix[i][1]
        for h, (P, (v, d)) in enumerate(suffix):
            assert P.isdisjoint(seen) == (i+h < L)
            if i+h >= L:
                continue
            assert g <= v
            if g == v:
                assert L <= i+h+d-b+1
                equal += 1
            else:
                slack += 1
            fractional += (v.denominator > 1 or g.denominator > 1)
    return equal, slack, fractional


def check_gap():
    """All labeled graphs of order five, plus odd cycles and their complements."""
    count = fractional = sharp = 0
    for n in (5, 7):
        U = tuple(range(n))
        pairs = list(combinations(U, 2))
        if n == 5:
            graphs = (frozenset(xy for i, xy in enumerate(pairs) if mask >> i & 1)
                      for mask in range(1 << len(pairs)))
        else:
            cycle = frozenset((i, j) for i, j in pairs if j-i in (1, n-1))
            graphs = [cycle, frozenset(pairs)-cycle]
        for G in graphs:
            value, dim = optimize(U, G)
            assert dim+value <= n
            count += 1
            if value.denominator > 1:
                fractional += 1
                assert dim+value+F(5, 2) <= n
                if dim+value+F(5, 2) == n:
                    sharp += 1
                if value.denominator > 2:
                    assert dim+value+3 <= n
    assert sharp == 12 and fractional == 14
    return count, fractional, sharp


def odd_weights():
    count = 0
    for n in range(5, 16, 2):
        for sizes in range(1, (n-1)//4+1):
            for ds in combinations(range(1, (n+1)//2), sizes):
                holes = set(ds) | {n-b for b in ds}
                candidates = set(range(1, n))-holes
                for extra in combinations(candidates, 2*sizes-1):
                    heavy = {0, *extra}
                    w = [int(x not in holes)+int(x in heavy) for x in range(n)]
                    if any(sum(max(0, w[i]+w[(i+b) % n]-2) for i in range(n)) > 1
                           for b in ds):
                        continue
                    assert sizes == 1
                    assert extra[0] in {2*ds[0], n-2*ds[0]}
                    count += 1
    return count


def main():
    rng = Random(7021)
    checked = equal = slack = fractional = 0
    for n in range(3, 7):
        for _ in range(100):
            rows = [rng.sample(range(n), n), [rng.randrange(n) for _ in range(n)]]
            if not connectivity(rows):
                continue
            S = rng.sample(range(n), rng.randint(2, n-1))
            e, s, q = layers(rows, S)
            checked += 1
            equal += e
            slack += s
            fractional += q
    for n in range(4, 8):
        rows = [list(range(1, n))+[0], list(range(n-1))+[0]]
        e, s, q = layers(rows, [0, 2])
        checked += 1
        equal += e
        slack += s
        fractional += q
    assert equal and slack and fractional
    print('Graphs, nonintegral optima, sharp rank gaps', check_gap())
    print(f"Inputs {checked}, equal {equal}, strict {slack}, "
          f"fractional comparisons {fractional}, odd weight patterns {odd_weights()}")


if __name__ == "__main__":
    main()
