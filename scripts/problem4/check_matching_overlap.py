"""Independent controls for majority choices and the forced shift."""
from itertools import combinations, product
from random import Random

from check_arrival_formula import connectivity, pair_bfs
from check_fractional_occupancy import eliminate
from check_refill_recursion import image


def dimension(points):
    return eliminate([[1, *p] for p in points], 1+len(points[0]))[0]-1


def majority(rows, activated):
    m = len(rows[0])
    if dimension(rows) < m:
        return 0
    observed = set()
    for row in rows:
        observed.update(combinations([2*i+x for i, x in enumerate(row)], 2))
    free = set()
    for e in activated:
        observed.add((2*e, 2*e+1))
        for j in range(m):
            if j != e and all(tuple(sorted((2*e+a, 2*j+b))) in observed
                              for a, b in product(range(2), repeat=2)):
                free.add(j)
    larger = []
    for e in activated:
        for choices in product(range(2), repeat=m-1):
            values = list(choices)
            values.insert(e, 0)
            T = {2*j+x for j, x in enumerate(values)} | {2*e+1}
            if all(p in observed for p in combinations(sorted(T), 2)):
                larger.append([int(i in T) for i in range(2*m)])
    assert larger and dimension(larger) >= len(activated)-1+len(free)
    return 1


def shift(k, split):
    # Pair e has labels 0,1. Pair i consists of c_i=2i and d_i=2i+1.
    n = 2*k+2
    f = [1, 0]+list(range(4, n))+[3, 2]
    if split:
        f[1], f[2*k] = f[2*k], f[1]

    def reference(bit):
        return {bit} | {2*i+(i % 2 != bit) for i in range(1, k+1)}

    rows = [reference(0), reference(1)]
    cur = rows[0]-{3} | {2}
    for j in range(1, k+1):
        expected = reference(1-j % 2)-{2*j+1} | {2*j}
        assert cur == expected
        rows.append(cur)
        cur = image(cur, f)
    rows.append(cur)
    seen = set().union(*(set(combinations(sorted(S), 2)) for S in rows))
    seen.add((0, 1))  # The splitting letter supplies this pair in both cases.
    T = set(range(0, n, 2)) | {1}
    l = 2 if split else 1
    for U in (T, T-{2*l} | {2*l+1}):
        assert set(combinations(sorted(U), 2)) <= seen


def attempted_example(k):
    # A shift and a return via a singleton. Follow all pairs, including the
    # ones that arrive before an entire larger transversal could arrive.
    n = 2*k+2
    a = [1, 3]+list(range(4, n))+[0, 2, n]
    b = [1, 0]+list(range(4, n))+[n, n, 2]
    S = [0, n]+[2*i+i % 2 for i in range(1, k+1)]
    assert connectivity([a, b])
    c, times = pair_bfs([a, b], S)
    assert c == 2*k+4
    arrivals = sorted(times[i][i+1] for i in range(0, n, 2))
    assert arrivals[0] == k+2 and arrivals[1] <= 2*k+2


def main():
    rng = Random(75121)
    tested = 0
    cube = list(product(range(2), repeat=3))
    for mask in range(1, 1 << len(cube)):
        rows = [p for i, p in enumerate(cube) if mask >> i & 1]
        for bits in range(1, 8):
            tested += majority(rows, [i for i in range(3) if bits >> i & 1])
    for m in range(4, 7):
        cube = list(product(range(2), repeat=m))
        for _ in range(25):
            rows = rng.sample(cube, rng.randint(m+1, 2*m))
            tested += majority(rows, rng.sample(range(m), rng.randint(1, m)))
    for k in range(3, 52, 2):
        shift(k, False)
        shift(k, True)
        attempted_example(k)
    print(f"Majority tests {tested}, shift controls 50, attempted examples 25")


if __name__ == "__main__":
    main()
