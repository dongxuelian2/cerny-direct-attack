"""Small exact controls for the two shortest-word cut inequalities."""
from itertools import combinations
from math import comb, prod
from random import Random

from check_arrival_formula import connectivity
from check_refill_recursion import image, insert, reservoir
from two_block_family import construct


def rank(rows, p=101):
    basis = {}
    for row in rows:
        row = [v % p for v in row]
        for j in range(len(row)):
            value = row[j]
            if value == 0:
                continue
            if j not in basis:
                inv = pow(value, -1, p)
                basis[j] = [a*inv % p for a in row]
                break
            row = [(a-value*b) % p for a, b in zip(row, basis[j])]
    return len(basis)


def check(rows, S, R):
    Q = frozenset(range(len(rows[0])))
    m, k = len(Q-S), len(Q-R)
    layers = [{S}]
    while True:
        U = {image(T, f) for T in layers[-1] for f in rows}
        if any(len(T) < len(S) for T in U):
            break
        assert not U.issubset(set().union(*layers))
        layers.append(U)
    L = len(layers)
    e = next((i for i, layer in enumerate(layers)
              if any(not R <= T for T in layer)), None)
    if e is not None:
        backward = {frozenset([r]) for r in R}
        total = 0
        for i in reversed(range(e)):
            backward = {frozenset(x for x in Q if f[x] in T)
                        for T in backward for f in rows}
            basis = {}
            for T in layers[i]:
                vec = sum(1 << j for j, F in enumerate(backward) if T.isdisjoint(F))
                insert(basis, vec)
            assert basis
            total += len(basis)
        assert total <= k

    def det(indices):
        return prod(y-x for x, y in combinations(indices, 2)) % 101

    seen = set()
    ranks = []
    for layer in layers:
        pairs = {xy for T in layer for xy in combinations(sorted(T), 2)}
        new = sorted(pairs-seen)
        size = rank([[det(sorted(Q-T)+list(xy)) for xy in new] for T in layer])
        assert size
        ranks.append(size)
        seen.update(pairs)
    powers = list(combinations(range(m+2), 2))
    edges = set()
    for h in range(L+1):
        dim = rank([[x**i*y**j-x**j*y**i for i, j in powers] for x, y in edges])
        assert dim+sum(ranks[:L-h]) <= comb(m+2, 2)
        edges.update({(x, y) for x, y in combinations(sorted(Q), 2)
                      if any(f[x] == f[y] or tuple(sorted((f[x], f[y]))) in edges
                             for f in rows)})
    return (e is not None, e == k, max(ranks) > 1)


def main():
    rng = Random(737711)
    tests = gains = sharp = branching = 0
    for n in range(3, 9):
        for _ in range(100):
            rows = [[rng.randrange(n) for _ in range(n)] for _ in range(3)]
            if not connectivity(rows):
                continue
            S = frozenset(rng.sample(range(n), rng.randint(2, n-1)))
            g, s, b = check(rows, S, reservoir(rows, S))
            tests += 1
            gains += g
            sharp += s
            branching += b
    assert gains and branching
    for t in range(3, 7):
        p = t+4
        obj = construct(p, t, 1)
        g, s, b = check(obj['rows'], frozenset(obj['S']), frozenset(range(p)))
        assert g and s
    print(f"Random inputs {tests}, gains {gains}, tight gains {sharp}, "
          f"multidimensional cuts {branching}, sharp families 4")


if __name__ == "__main__":
    main()
