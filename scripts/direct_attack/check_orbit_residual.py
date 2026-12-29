"""Exact outside systems and literal growth from a fractional gain."""
from fractions import Fraction as F
from itertools import permutations, product
from math import lcm, prod


def solve(rows):
    # Gaussian elimination on individual outside points.
    n = len(rows)
    for j in range(n):
        k = next(i for i in range(j, n) if rows[i][j])
        rows[j], rows[k] = rows[k], rows[j]
        pivot = rows[j][j]
        rows[j] = [x/pivot for x in rows[j]]
        for i in range(n):
            c = rows[i][j]
            if i != j and c:
                rows[i] = [x-c*y for x, y in zip(rows[i], rows[j])]
    return [row[-1] for row in rows]


def stationary(cells, choices):
    # Each transition list gives the destinations of 0,...,3 in P,
    # followed by all the outside points. Index -1 means a point of P.
    r = sum(map(len, cells))
    rows = [[] for _ in range(r)]
    for C in cells:
        u = [sum(a*int(w[i] in C) for a, w in choices)/len(C)
             for i in range(4+r)]
        for j in C:
            rows[j] = [int(i == j)-x for i, x in enumerate(u[4:])] + [sum(u[:4])]
    return solve(rows)


def denominator(cells, words):
    # The determinant uses only the orbits with residual transitions.
    active = [C for C in cells if any(w[4+i] >= 0 for i in C for w in words)]
    r = len(active)
    mat = [[2*len(C)*int(C == B) -
            sum(w[4+j] in C for j in B for w in words)
            for B in active] for C in active]
    det = 0
    for p in permutations(range(r)):
        parity = sum(p[i] > p[j] for i in range(r) for j in range(i))
        det += (-1)**parity*prod(mat[i][j] for i, j in enumerate(p))
    assert det
    return 2*lcm(*map(len, cells))*abs(det)


def outside(row, w):
    return sum((x for x, y in zip([1]*4+row, w) if y >= 0), F(0))


def small_systems():
    m, r = 64, 3
    n = m+r
    half = F(1, 2)
    choices = [(-1, -1)] + [(j, -1) for j in range(r)] + [(-1, j) for j in range(r)]
    cases = negative = positive = fractional = 0
    # S={0}. All other points of P stay in P. A fold 5 -> 6 in
    # each averaging word makes it singular even if it permutes O.
    f = (0,)*4+(-1,)*r
    for cells in [((0,), (1,), (2,)), ((0,), (1, 2)), ((0, 1, 2),)]:
        for exits in product(range(-1, r), repeat=2):
            for maps in product(choices, repeat=r):
                W = [(x, -1, -1, -1)+w for x, w in zip(exits, zip(*maps))]
                e = sum(y >= 0 for w in W for y in w[4:])
                q = lcm(*map(len, cells))
                D = denominator(cells, W)
                assert 1 <= D <= 2*q*(4*n)**e
                pi = stationary(cells, [(half, w) for w in W])
                assert all(x >= 0 and (D*x).denominator == 1 for x in pi)
                d = sum(pi)
                assert d == sum(outside(pi, w) for w in W)/2 <= 2*m
                fractional += any(x.denominator > 1 for x in pi)
                # A word sending O into P and acting by a single fold
                # on P has negative outside change if d is positive.
                if d:
                    assert 1+d/m >= 1+F(1, m*D)
                    negative += 1
                # The fold 1 -> 0 fixing O gives surplus 1 after
                # rotating its output 0 to 1 when the target is {1}.
                fold = [0 if x == 1 else x for x in range(m)]
                assert sum(y == 1 for y in fold) == 0
                assert sum((y+1) % m == 1 for y in fold) == 2
                change = outside(pi, f)-d
                assert change >= F(1, D)
                delta = F(1, 128*n*D)
                rho = stationary(cells, [((1-delta)/2, w) for w in W]+[(delta, f)])
                assert sum(rho) <= 4*m and min(rho) >= 0
                assert sum(abs(a-b) for a, b in zip(rho, pi)) <= 24*n*delta
                vf = 1+(sum(rho)-outside(rho, f))/m
                vw = 1+(sum(rho)-sum(outside(rho, w) for w in W)/2)/m
                assert delta*vf+(1-delta)*vw == 1
                assert vf <= 1-F(1, 2*m*D)
                assert vw >= 1+delta/(2*m*D) > 1+F(1, (n*D)**6)
                positive += 1
                cases += 1
    assert cases == positive == 3*4**2*7**3
    print(f"systems={cases} positive={positive} negative={negative} fractional={fractional}")


def tiny_gains():
    smallest = None
    for r in range(1, 31):
        m = 16*r+1
        # Right action on actual states. The orbit rotation fixes O.
        u = list(range(m))+list(range(m+1, m+r))+[2]
        u[0] = m
        v = list(range(m))+[2]*r
        f = list(range(m+r))
        f[-1] = 1
        pi = [1]*m+[F(1, 2**j) for j in range(1, r+1)]
        image = [0]*(m+r)
        for w in (u, v):
            for x, y in enumerate(w):
                image[y] += F(pi[x], 2)
        assert image[m:] == pi[m:] and sum(image[:m]) == m
        Y = {x for x, y in enumerate(f) if y == 1}
        smallest = F(1, 2**r)
        for j in range(r+1):
            assert sum(pi[x] for x in Y) == 1+2**j*smallest
            if j < r:
                assert Y == {1, m+r-1-j}
                Y = {x for x, y in enumerate(u) if y in Y}
            else:
                assert Y == {0, 1}
    print(f"chains=30 smallest={smallest} final_P=2")


def reversal():
    m = 64
    # O has one point. Both words send 0 there and one keeps O there.
    W = [(0, -1, -1, -1, 0), (0, -1, -1, -1, -1)]
    f = (0, 0, 0, -1, -1)
    pi = stationary(((0,),), [(F(1, 2), w) for w in W])
    assert pi == [2]
    d = outside(pi, f)
    after = F(m+sum(pi)-d, m)+F(d, 2)
    assert after > d-1 == sum(pi)
    print(f"outside={sum(pi)} after_f={d} after_fJW={after}")


if __name__ == "__main__":
    small_systems()
    tiny_gains()
    reversal()
