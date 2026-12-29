"""Integer transfer tests, positive stabilizer generators and two families."""
from itertools import combinations, permutations, product
from math import comb, gcd

from direct_attack.check_deletion_kernels import merging, remove, sink, transitions


def subsets(V):
    for k in range(len(V)+1):
        yield from combinations(V, k)


def integer_transfer():
    m, r, H = 48, 3, 2
    assert m == 4*r*H**2
    P, O = range(m), range(m, m+r)
    # Each generator rotates P and sends just one outside point to 0.
    letters = {j: tuple((i+1) % m for i in P)+tuple(0 if i == j else i for i in O)
               for j in O}
    powers = {j: transitions(m+r, [a])[:m] for j, a in letters.items()}
    for j, words in powers.items():
        assert len(words) == m
        for x in P:
            assert {w[x] for w in words} == set(P)
        assert all(w[x] == x for w in words for x in O if x != j)

    # For each possible difference of outside totals, assign the mass
    # on P to a row of twos, then at most one one, then zeros.
    best = {}
    for diff in range(-r*H, r*H+1):
        z = [min(H, max(0, m+diff-H*i)) for i in P]
        for t in range(H+1):
            for T in combinations(P, t):
                values = [sum(z[(i-k) % m] for i in T) for k in P]
                assert sum(values) == (m+diff)*t and max(values) >= t
                best[diff, T] = values.index(max(values)), max(values)
    tests = transfers = nonempty = both = 0
    for alpha, beta in product(product(range(H+1), repeat=r), repeat=2):
        diff = sum(alpha)-sum(beta)
        for q in range(1, H+1):
            for t in range(q+1):
                for Y in subsets(O):
                    tests += comb(m, t)
                    if t+sum(beta[y-m] for y in Y) <= q:
                        continue
                    X = []
                    for y in Y:
                        if beta[y-m] and sum(beta[x-m] for x in X) < q+1-t:
                            X.append(y)
                    assert len(X) <= q+1-t
                    if not t:
                        assert sum(beta[x-m] for x in X) > q
                        transfers += 1
                        continue
                    j = next(j for j in O if j not in X)
                    assert len(X) <= H
                    for T in combinations(P, t):
                        k, value = best[diff, T]
                        g = powers[j][k]
                        assert value + sum(beta[x-m] for x in O if g[x] in Y) > q
                        transfers += 1
                        nonempty += bool(k)
                        both += len(X) == H
    assert (tests, transfers, nonempty, both) == (7150032, 4965084, 3579820, 36288)
    print(f"tests={tests} transfers={transfers} nonempty={nonempty} two_fixed={both}")


def path(n, A, start):
    # First positive word (as an index tuple) for each tuple image.
    paths = {start: ()}
    queue = [start]
    for x in queue:
        for i, a in enumerate(A):
            assert len(a) == n
            y = tuple(a[p] for p in x)
            if y not in paths:
                paths[y] = paths[x]+(i,)
                queue.append(y)
    return paths


def stabilizers():
    cases = failures = nontrivial = 0
    for m, r in product(range(2, 5), range(2, 4)):
        n = m+r
        P, O = range(m), range(m, n)
        cycle = tuple((i+1) % m for i in P)
        for u, v, w in product(permutations(O), permutations(P), permutations(O)):
            A = (cycle+u, v+w)
            G = transitions(n, A)
            for x in subsets(O):
                Z = path(n, A, x)
                d = len(Z)
                back = {z: path(n, A, z)[x] for z in Z}
                K = {g for g in G if all(g[i] == i for i in x)}
                loops = set()
                for z in Z:
                    for i in (-1, 0, 1):
                        dest = z if i < 0 else tuple(A[i][p] for p in z)
                        word = Z[z]+(() if i < 0 else (i,))+back[dest]
                        assert len(word) <= 2*d-1
                        g = tuple(range(n))
                        for a in word:
                            g = tuple(A[a][j] for j in g)
                        loops.add(g)
                assert set(transitions(n, loops)) == K
                cases += 1
                orb = {g[0] for g in K}
                if len(orb) < m:
                    W = [set() for _ in P]
                    for g in G:
                        W[g[0]].add(tuple(g[i] for i in x))
                    j = len(W[0])
                    assert m*j == d*len(orb) and gcd(m, d) > 1
                    e = len({frozenset(V) for V in W})
                    assert 2 <= e <= comb(d, d//2)
                    assert all((W[p] == W[q]) == (W[a[p]] == W[a[q]])
                               for a in A for p, q in combinations(P, 2))
                    failures += 1
                    nontrivial += e < m
    assert (cases, failures, nontrivial) == (9728, 618, 360)
    print(f"stabilizers={cases} intransitive={failures} proper_blocks={nontrivial}")


def examples():
    count = 0
    for k in range(2, 8):
        for m in (2*k+1, 2*k+2, 3*k+1):
            n = m+2*k
            P, O = range(m), range(m, n)
            A = [tuple((x+1) % m for x in P) +
                 tuple(j if (x-m)//2+1 == j else x for x in O)
                 for j in range(1, k+1)]
            f = tuple(m+x-1 if 1 <= x <= 2*k else x for x in range(n))
            B = A+[f]
            assert sink(n, B) == set(range(n))
            assert len(merging(n, B)) == comb(n, 2)
            assert all(len(merging(n, remove(B, i))) < comb(n, 2) for i in range(k+1))
            assert all(len(set(a)) < n for a in B)
            for X in subsets(O):
                action = any(all(a[x] == x for x in X) for a in A)
                if len(X) < k:
                    assert action
                if X == tuple(range(m, n, 2)):
                    assert not action
                    assert all(len({a[x] for x in (*P, *X)}) < m+k for a in B)
            row = list(f)
            for a in A+[A[0]]*(m-k):
                row = [a[i] for i in row]
            assert row[:m] == [0]*(2*k+1)+list(range(2*k+1, m))
            count += 1

    for m in range(32, 130, 2):
        u, v = m, m+1
        a = tuple((i+1) % m for i in range(m))+(v, u)
        f = [u, u]+[2*(i//2) for i in range(2, m)]
        Y = {1, u}
        values = [sum(g[j] in Y for j in f) for g in transitions(m+2, [a])]
        assert max(values) == 2
        assert len(set(range(m)) & Y) + sum(j in Y and j >= m for j in f) == 3
    assert count == 18
    print(f"minimal={count} parity_tests={len(range(32, 130, 2))} cap=2 replaced=3")


if __name__ == "__main__":
    integer_transfer()
    stabilizers()
    examples()
