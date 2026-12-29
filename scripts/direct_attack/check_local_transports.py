"""Local cycle transports, integrated thresholds and unequal multiplicities."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product

from direct_attack.check_deletion_kernels import sink
from direct_attack.check_permutation_bands import inverse
from direct_attack.check_permutation_cuts import compose


def cycles(A):
    for a in A:
        unseen = set(a)
        while unseen:
            start = min(unseen)
            C = []
            x = start
            while x in unseen:
                C.append(x)
                unseen.remove(x)
                x = a[x]
            assert x == start
            if len(C) > 1:
                yield a, frozenset(C)


@lru_cache(maxsize=4096)
def travel(A, S, u):
    path = {u: (tuple(range(len(A[0]))), 0)}
    queue = [u]
    for x in queue:
        for a in A:
            z = a[x]
            if z in S and z not in path:
                path[z] = compose(path[x][0], a), path[x][1]+1
                queue.append(z)
    assert set(path) == S
    return path


def transports(A, sets, u, L):
    # Return the first-factor permutations and the two full permutations.
    S = frozenset([u])
    short = None
    while len(S) < L:
        a, C = next((b, W) for b, W in sets if S & W and W-S)
        if len(C) >= L:
            v = min(S & C)
            f, i = travel(A, S, u)[v]
            r, j = travel(A, S, v)[u]
            short = f, inverse(r), i, j
            break
        S = S | C
    if short is None:
        T = sorted(S)[:L]
        for z in T:
            f, i = travel(A, S, u)[z]
            r, j = travel(A, S, z)[u]
            assert max(i, j) <= 4*L
            yield z, f, inverse(r), f, inverse(r)
        return
    f, b, i, j = short
    assert max(i, j) <= 4*L
    forward, back = [], []
    p = tuple(range(len(a)))
    for _ in C:
        forward.append(p)
        back.append(inverse(p))
        p = compose(p, a)
    for k in range(len(C)):
        z = forward[k][v]
        t = (-k) % len(C)
        assert max(i+k, j+t) <= 4*len(C)
        yield z, f, b, compose(f, forward[k]), compose(b, back[t])


def displacement(y, a):
    return sum((y[v]-y[x])**2 for x, v in enumerate(a))


def example(m):
    d, n = 5, 5*m
    Q = range(n)
    # Three signs lie on one long cycle, two on shorter cycles.
    a = tuple((x+d) % n if x < n-d or x % d >= 3 else (x % d+1) % 3 for x in Q)
    b = tuple((x+1) % d if x < d else x for x in Q)
    c = tuple(d+1 if x == d else d if x == d+1 else x for x in Q)
    A = (c, b, a)
    assert len(sink(n, A)) == n
    def mu_entry(x, u):
        i, j = divmod(x, d)
        k, t = divmod(u, d)
        return 128*n*min((i-k) % m, (k-i) % m) + ((j+t) % 2)
    mu = tuple(tuple(mu_entry(x, u) for x in Q) for u in Q)
    assert all(mu[x][u] == mu[u][x] <= 1+mu[g[x]][g[u]] for x in Q for u in Q for g in A)
    levels = [128*n*i for i in range(m//2+1)]
    mass = [max(sum(abs(v-t) <= 5*n for v in row) for row in mu) for t in levels]
    assert all(sum(abs(v-t) <= 6*n for v in row) >= s
               for row in mu for t, s in zip(levels, mass))
    sets = tuple(cycles(A))
    y = tuple((x*x+3*x+7) % 17 for x in Q)
    powers = []
    for g in A:
        p = tuple(Q)
        for k in range(1, n+1):
            p = compose(p, g)
            powers.append(Fraction(displacement(y, p), k))
    # A lower bound sufficient for the final power in these tests.
    rate = max(powers)
    total = changed = unequal = integrated = 0
    for L in range(1, n+1):
        counts = set()
        charge = Fraction(0)
        for u in Q:
            moves = list(transports(A, sets, u, L))
            l = len(moves)
            counts.add(l)
            assert L <= l == len({row[0] for row in moves})
            for z, F, G, P, N in moves:
                total += 1
                assert P[u] == N[u] == z
                changed += P != N
                assert all((y[x]-y[v])**2 <= (n.bit_length()+2)**2 * rate
                           for v0, v1 in ((F, P), (G, N)) for x, v in zip(v0, v1))
                v = mu[z]
                bounds = [(v[P[x]], v[N[x]]) for x in Q]
                assert all(j >= mu[u][x]-4*l and k <= mu[u][x]+4*l
                           for x, (j, k) in enumerate(bounds))
                if P == N:
                    continue
                for t, s in zip(levels, mass):
                    left = sum(max(0, min(k, t+n)-max(j, t-n)) for j, k in bounds)
                    right = sum(max(0, min(j, t+n)-max(k, t-n)) for j, k in bounds)
                    assert left == right and left+right <= 16*s*l
                    integrated += left
                    charge += Fraction(left+right, 2*n*s*l*l)
        unequal += len(counts) > 1
        assert charge <= 8*len(levels)
    assert integrated > 0 and unequal > 0
    travel.cache_clear()
    return total, changed, unequal, integrated


def weighted_gaps():
    total = strict = 0
    for M in product(range(1, 4), repeat=3):
        masses = [s for s in M for _ in range(s)]
        W = sum(Fraction(1, s) for s in M)
        for labels in product((0, 1, 2, 4), repeat=len(masses)):
            # Zero discards one occurrence. Other values are target counts.
            left = sum(16//(l*l) for l in labels if l)*W
            right = sum(12//(l*m) for l, m in zip(labels, masses) if l)**2
            assert 9*left >= right
            strict += 9*left > right
            total += 1
    return total, strict


def density():
    total = 0
    for k in range(1, 9):
        for cuts in combinations(range(1, 17), k-1):
            boundaries = (0,)+cuts+(17,)
            c = [0]+[b-a for a, b in zip(boundaries, boundaries[1:])]+[0]
            peaks = [i for i in range(1, k+1) if max(c[i-1], c[i+1]) <= 2*c[i]]
            assert all(min(abs(i-p) for p in peaks) <= (17).bit_length() for i in range(1, k+1))
            assert 5*sum(Fraction(c[i], sum(c[i-1:i+2])) for i in range(1, k+1)) >= len(peaks)
            total += 1
    return total


if __name__ == "__main__":
    for size, expected in [(4, (4864, 2803, 7, 11095)), (6, (16758, 10231, 9, 60670)),
                           (8, (40172, 25129, 11, 198936))]:
        result = example(size)
        print("columns", size, result)
        assert result == expected
    counts = weighted_gaps()
    print("weighted gaps", counts)
    assert counts == (592704, 592663)
    total = density()
    print("density", total)
    assert total == 26333
