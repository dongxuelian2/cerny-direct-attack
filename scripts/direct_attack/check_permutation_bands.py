"""Check the two directed transports, distance bands and weighted intervals."""
from bisect import bisect_left, bisect_right
from fractions import Fraction
from itertools import product
from math import lcm

from direct_attack.check_deletion_kernels import merging
from direct_attack.check_permutation_cuts import compose


def inverse(g):
    row = [None]*len(g)
    for x, r in enumerate(g):
        row[r] = x
    return tuple(row)


def paths(n, letters):
    """First positive breadth-first path from each point, keeping its full map."""
    diameter = 0
    table = []
    for u in range(n):
        maps = {u: tuple(range(n))}
        length = {u: 0}
        queue = [u]
        for x in queue:
            for a in letters:
                z = a[x]
                if z not in maps:
                    maps[z] = compose(maps[x], a)
                    length[z] = length[x]+1
                    queue.append(z)
        assert len(queue) == n
        table.append([maps[z] for z in range(n)])
        diameter = max(diameter, max(length.values()))
    return diameter, table


def band_check(m):
    n = 2*m
    Q = range(n)
    a = tuple((x+2) % n for x in Q)
    b = tuple(x ^ 1 for x in Q)
    e = (1, 0)+tuple(range(2, n))
    c = tuple(0 if x == n-2 else x for x in Q)
    h, T = paths(n, (e, a, b))
    assert h == m
    assert T[n-2][3] == compose(compose(a, e), a)
    # Test the inverse of a e a against every length-h candidate with
    # the right rotation count. At most two stationary flips are available.
    target = inverse(T[n-2][3])
    rotations = [tuple((x+2*k) % n for x in Q) for k in range(m)]
    for i in range(m-1):
        for j in range(i, m-1):
            for f, g in product((rotations[0], e, b), repeat=2):
                w = compose(compose(rotations[i], f), rotations[j-i])
                assert compose(compose(w, g), rotations[m-2-j]) != target
    dist = merging(n, (e, a, b, c))
    D = max(dist.values())
    mu = [[0 if x == u else dist[min(x, u), max(x, u)] for u in Q] for x in Q]
    assert set(dist.values()) == set(range(1, D+1))
    assert all(max(row)-min(row) <= h for row in zip(*map(sorted, mu)))
    levels = tuple(range(8*h, D+1, 8*h))
    K = len(levels)
    assert K > 0
    sizes = [max(sum(abs(v-t) <= h for v in row) for row in mu) for t in levels]
    assert min(sizes) >= 1
    scale = lcm(*sizes)
    for row in mu:
        groups = [{u for u in Q if abs(row[u]-t) <= 2*h} for t in levels]
        assert all(len(G) >= s for G, s in zip(groups, sizes))
        assert sum(map(len, groups)) == len(set.union(*groups))

    # A test row has a plateau and a jump within just one column.
    y = tuple((x // 2) % 7 if x >= 2 else 3*x for x in Q)
    total = different = peak = 0
    weights = [0]*n
    motion = [0]*n
    for u in Q:
        for z in Q:
            P, N = T[u][z], inverse(T[z][u])
            assert P[u] == N[u] == z
            above = [0]*K
            below = [0]*K
            forward = backward = 0
            for x in Q:
                v, w = mu[z][P[x]], mu[z][N[x]]
                assert v >= mu[u][x]-h and w <= mu[u][x]+h
                forward += (y[x]-y[P[x]])**2
                backward += (y[x]-y[N[x]])**2
                motion[x] += (y[x]-y[P[x]])**2 + (y[x]-y[N[x]])**2
                different += P[x] != N[x]
                for j, t in enumerate(levels):
                    if v < t <= w:
                        assert abs(mu[u][x]-t) <= h
                        below[j] += 1
                    if w < t <= v:
                        above[j] += 1
                    if (v < t) != (w < t):
                        weights[x] += scale//sizes[j]
            assert above == below and all(v <= s for v, s in zip(above, sizes))
            total += sum(above)
            peak = max(peak, forward, backward)
    assert total > 0 and sum(weights) <= 2*n*n*K*scale
    assert sum(motion) <= 2*n*n*peak
    ball_sizes = [sum(n*K*(y[x]-v)**2 <= 32*motion[x] for v in y) for x in Q]
    assert all(4*s*K*n*scale + 64*s*weights[x] >= K*K*n*scale
               for x, s in enumerate(ball_sizes))
    assert sum(Fraction(1, s) for s in ball_sizes) <= Fraction(132*n, K)
    print(f"m={m} h={h} D={D} bands={sizes} distinct={different} one_way={total}")


def intervals(y, r):
    idx = sorted(range(len(y)), key=y.__getitem__)
    values = sorted(y)
    centres = []
    pending = Fraction(0)
    for i in idx:
        count = bisect_right(values, y[i]+r[i])-bisect_left(values, y[i]-r[i])
        pending += Fraction(1, count)
        if 66*pending >= 1:
            centres.append(y[i])
            pending = Fraction(0)
    d = [min(abs(v-z) for z in centres) for v in values]
    assert sum(t*t for t in d) <= 64*sum(t*t for t in r)
    # The two tails are constant between the indicated breakpoints.
    for t4 in set(d + [2*t for t in d] + [4*t for t in r] + [0]):
        assert 8*sum(v > t4 for v in d) <= (
            16*sum(4*v > t4 for v in r) + sum(2*v > t4 for v in d))
    return len(centres), max(d)


if __name__ == "__main__":
    for columns in (17, 33, 48, 70):
        band_check(columns)
    for row in product(range(3), repeat=5):
        for radii in product(range(3), repeat=5):
            intervals(row, radii)
    print("Five entries, ternary values and radii: 59049 cases.")
    for n in (1024, 8192):
        control = intervals([x**2 for x in range(n)], [2**(x % 20) for x in range(n)])
        print(f"n={n} centres={control[0]} max_error={control[1]}")
