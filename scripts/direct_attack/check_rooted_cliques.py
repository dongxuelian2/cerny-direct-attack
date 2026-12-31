"""Integer controls for changing minimum images, level counts and row energies."""
from itertools import combinations, product
from math import comb

from direct_attack.check_deletion_kernels import merging, sink
from direct_attack.check_permutation_cuts import compose, norm2


def push(y, a):
    v = [0]*len(y)
    for i, j in enumerate(a):
        v[j] += y[i]
    return tuple(v)


def mean_row(rows):
    # All lists here have equal weights.
    totals = tuple(map(sum, zip(*rows)))
    assert all(x % len(rows) == 0 for x in totals)
    return tuple(x//len(rows) for x in totals)


def energy_step(rows, supports, C, a):
    """Perform one redistribution and compare to the actual matrix product."""
    y = mean_row(rows)
    assert all(all(row[x] == y[x] for x in C) for row in rows)
    moved = [push(row, a) for row in rows]
    images = [frozenset(a[x] for x in I) for I in supports]
    assert all(C <= J and len(I) == len(J) for I, J in zip(supports, images))
    old = sum(map(norm2, rows))
    assert sum(map(norm2, moved)) == old
    both = rows+moved
    centre = mean_row(both)
    new = [tuple(centre[x] if x in C else v for x, v in enumerate(row)) for row in both]
    new_supports = supports+images
    assert all(all(x in I or v == 0 for x, v in enumerate(row))
               for I, row in zip(new_supports, new))
    assert mean_row(new) == centre and sum(centre) == 0
    assert tuple(2*x for x in centre) == tuple(x+z for x, z in zip(y, push(y, a)))
    loss = 2*old-sum(map(norm2, new))
    within = sum((row[x]-y[x])**2 for x in C for row in moved)
    assert 2*loss >= within
    return new, new_supports, 2*loss > within


def orbit(n, B):
    initial = frozenset(range(n))
    distances = {initial: 0}
    queue = [initial]
    for S in queue:
        for b in B:
            T = frozenset(b[x] for x in S)
            if T not in distances:
                distances[T] = distances[S]+1
                queue.append(T)
    m = min(map(len, queue))
    images = [S for S in queue if len(S) == m]
    return m, images, min(distances[I] for I in images)


def small(n):
    maps = list(product(range(n), repeat=n))
    rooted = high = common = multiple = tests = strict = 0
    for k in (1, 2):
        for B in combinations(maps, k):
            K = sink(n, B)
            if not K:
                continue
            rooted += 1
            m, images, length = orbit(n, B)
            if m < 2:
                continue
            high += 1
            C = frozenset.intersection(*images)
            assert len(C) >= 2*m-n and all(I <= K for I in images)
            if not C:
                continue
            common += 1
            multiple += len(images) > 1
            assert length <= (n-m)*(n-len(C))
            for I in images:
                for p, q in combinations(sorted(I), 2):
                    y = tuple(8*((x == p)-(x == q)) for x in range(n))
                    for a in B:
                        rows, sets, _ = energy_step([y], [I], C, a)
                        for b in B:
                            _, _, extra = energy_step(rows, sets, C, b)
                            tests += 1
                            strict += extra
    print(f"n={n} rooted={rooted} high={high} common={common} "
          f"multiple={multiple} two_steps={tests} extra={strict}")


def copies(m, d):
    assert m >= 60 and m % 30 == 0 and 4 <= d <= m
    n = m+d
    Q = range(n)
    a = tuple((x+5) % m for x in Q)

    def lift(i):
        return i+m if i < d else i

    def input_label(x):
        return {m: 3, m+3: 0}.get(x, x % m)

    b = tuple(lift((input_label(x)+6) % m) for x in Q)
    c = tuple(0 if x % m == m-1 else x % m for x in Q)
    B = (a, b)
    assert [len(set(x)) for x in (a, b, c)] == [m, m, m-1]
    r, images, length = orbit(n, B)
    C = frozenset.intersection(*images)
    assert len(images) == 2 and r == m and length == 1 and C == frozenset(range(d, m))
    excluded = merging(n, B)
    assert set(excluded) == {(i, j) for i, j in combinations(Q, 2)
                             if a[i] == a[j] or b[i] == b[j]}
    assert (0, 3) not in excluded and (0, m) in excluded and (3, m) in excluded
    for f in B:
        assert (0, 1) not in merging(n, (f, c))
    dist = merging(n, (a, b, c))
    assert len(dist) == comb(n, 2)
    L = dist[0, m//2]
    assert m*m <= 28*(2*m+9*L)
    v = tuple(Q)
    for f in (b, a)*4 + (a,)*(m//5-9):
        v = compose(v, f)
    assert v[:m] == (m-1,)+tuple(range(m-1))
    word = c
    for _ in range(m-2):
        word = compose(compose(word, v), c)
    assert set(word) == {0}
    # The same energy calculation on an all-singular example with a
    # nonempty common set and two different minimum kernel partitions.
    extra = 0
    for I in images:
        for p, q in product(I-C, sorted(C)[:3]):
            y = tuple(8*((x == p)-(x == q)) for x in Q)
            for f, g in product(B, repeat=2):
                rows, sets, _ = energy_step([y], [I], C, f)
                _, _, more = energy_step(rows, sets, C, g)
                extra += more
    print(f"m={m} d={d} D={max(dist.values())} opposite={L} "
          f"reset={1+(m-2)*(m//5)} extra={extra}")
    return B, images, C, dist


def transport(B, images, C, dist):
    n = len(B[0])
    Q = range(n)
    mu = [[0 if x == u else dist[min(x, u), max(x, u)] for u in Q] for x in Q]
    paths = {}
    h = 0
    for u in C:
        table = {u: tuple(Q)}
        depth = {u: 0}
        queue = [u]
        for x in queue:
            for f in B:
                y = f[x]
                if y not in table:
                    table[y] = compose(table[x], f)
                    depth[y] = depth[x]+1
                    queue.append(y)
        assert set(queue) == set(Q)
        h = max(h, max(depth.values()))
        paths[u] = table
    # Sorted upper envelopes verify (1) simultaneously for every threshold.
    H = {u: [max(col) for col in zip(*(sorted(mu[u][x] for x in I)
                                      for I in images))] for u in C}
    assert all(max(col)-min(col) <= h for col in zip(*H.values()))
    D = max(mu[x][y] for x in C for y in C)
    levels = (1, D//3, 2*D//3, D)
    caps = [max(sum(abs(v-t) <= h for v in H[u]) for u in C) for t in levels]
    for x in C:
        for t, cap in zip(levels, caps):
            assert sum(abs(v-t) <= 2*h for v in H[x]) >= cap
            assert sum(abs(mu[x][y]-t) <= h for y in C) <= cap
    omitted = direct = reverse = 0
    for u, z in product(C, repeat=2):
        P = paths[u][z]
        N = {paths[z][u][v]: v for v in C}
        domain = [x for x in C if P[x] in C and x in N]
        omitted += len(C)-len(domain)
        assert len(C)-len(domain) <= 2*(n-len(C))
        counts = [0]*len(caps)
        for x in domain:
            v, w = mu[z][P[x]], mu[z][N[x]]
            assert v >= mu[u][x]-h and w <= mu[u][x]+h
            for i, t in enumerate(levels):
                if (v < t) != (w < t):
                    counts[i] += 1
                    direct += v >= t
                    reverse += v < t
        assert all(k <= 3*s for k, s in zip(counts, caps))
    print(f"h={h} caps={caps} omitted={omitted} disagreements={direct},{reverse}")


def controls():
    a, b, f = (tuple(map(int, row)) for row in ("01320", "23142", "21234"))
    matrix = ("05121", "50436", "14073", "23702", "16320")
    mu = merging(5, (a, b, f))
    assert all(mu.get((x, y), 0) == int(matrix[x][y]) for x in range(5)
               for y in range(x, 5))
    assert all(len(merging(5, B)) < 10 for B in combinations((a, b, f), 2))
    C = {1, 2, 3}
    N = {a[b[x]]: x for x in C}
    domain = {x for x in C if b[x] in C and x in N}
    assert domain == {1, 2}
    assert [sum(int(matrix[1][g[x]]) >= 4 for x in domain) for g in (b, N)] == [0, 1]

    # Use twice the orbit weights throughout the fractional example.
    m = 300
    P = set(range(m))
    w = (m,)+tuple(range(1, m))+(1, 1)
    f = tuple(range(m))+(1, 2)
    pi = (2,)*m+(1, 1)
    out = push(pi, w)
    assert sum(out[:m]) == 2*m and sum(out[m:]) == 2
    T = {x for x, y in enumerate(f) if y == 1}
    assert sum(pi[x] for x in T) == 3 and len(P & T) == 1
    assert {x for x in P if f[w[x]] == 1} == {0, 1}
    print("Partial transport and fractional growth examples passed.")


if __name__ == "__main__":
    controls()
    for order in (2, 3, 4):
        small(order)
    for columns, duplicates in ((60, 4), (90, 12), (120, 17)):
        transport(*copies(columns, duplicates))
