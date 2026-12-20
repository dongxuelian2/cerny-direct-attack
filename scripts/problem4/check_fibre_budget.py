"""Small direct controls for simultaneous restoration and the critical cut."""
from itertools import combinations, product
from random import Random

from check_arrival_formula import connectivity
from two_block_family import construct


def pairs(A):
    return {frozenset(p) for p in combinations(A, 2)}


def image(A, f):
    return frozenset(f[x] for x in A)


def restoration(rows, S):
    Q = set(range(len(rows[0])))
    layers = []
    seen = pairs(S)
    while True:
        layers.append(seen)
        nxt = seen | {image(p, f) for p in seen for f in rows}
        if any(len(p) == 1 for p in nxt):
            break
        assert nxt != seen
        seen = nxt
    tests = gains = doubles = 0
    for t, seen in enumerate(layers):
        if set().union(*seen) != Q:
            continue
        missing = pairs(Q) - seen
        X = set().union(*missing)
        J = Q - X
        # Each test vector is a sum of two compatible indicators divided by two.
        sets = [frozenset(A) for k in range(len(S), len(Q)+1)
                for A in combinations(Q, k) if pairs(A) <= seen]
        samples = [(A, A) for A in sets] + list(zip(sets, sets[1:]))
        words = {tuple(range(len(Q)))}
        for end in range(t+1, min(t+4, len(layers))):
            words = {tuple(f[x] for x in w) for w in words for f in rows}
            later = pairs(Q) - layers[end]
            cliques = [C for k in range(1, len(Q)+1)
                       for C in combinations(Q, k) if pairs(C) <= later]
            for w in words:
                F = {y: {x for x in Q if w[x] == y} for y in Q}
                assert all(pairs(A).isdisjoint(seen) for A in F.values())
                maximal = {y for y, A in F.items() if A and
                           all(pairs(A | {u}) & seen for u in Q-A)}
                I = X & maximal
                Z = Q - image(Q, w)
                N = {v for u in I for v in Q if frozenset((u, v)) in later}
                assert N <= Z & X
                b = sum(len(F[y]) > 1 for y in maximal)
                assert len(I) >= max(len(image(J, w) & X), b + len(Z & J))
                assert len(N)-len(I) <= len(Z)-b-2*len(Z & J)
                doubles += b
                for A, B in samples:
                    z = [len(F[y] & A) + len(F[y] & B) for y in range(len(Q))]
                    cost = sum(2-z[y] for y in I | J)
                    for y in I | J:
                        z[y] = 2
                    assert sum(z) == len(A)+len(B)+cost
                    assert all(sum(z[y] for y in C) <= 2 for C in cliques)
                    gains += cost > 0
                    tests += 1
    return tests, gains, doubles


def critical(k):
    """Generate both path orientations before imposing any distance table."""
    N = 2*k+1
    # One isolate represents the common block on windows and cycle edges.
    Q = set(range(N+1))
    X = Q - {N}
    E = frozenset((1, 2))
    cycle = {frozenset((i, (i+1) % N)) for i in X}
    windows = {frozenset({N} | {(i+2*j) % N for j in range(k)}) for i in X}
    reached = {A for A in windows if 0 not in A}
    assert len(reached) == k+1
    permutations = [tuple((s*i+b) % N for i in range(N)) + (N,)
                    for s in (-1, 1) for b in X]
    singular = []
    for x in X:
        for step, sign, entry in product((-1, 1), (-1, 1), (False, True)):
            z = (x+step) % N
            src = [(3+i) % N for i in range(N-2)]
            dst = [(z+step*(1+i)) % N for i in range(N-2)]
            f = dict(zip(src, dst[::sign]))
            f[1] = f[2] = N if entry else x
            f[N] = x if entry else N
            singular.append(tuple(f[i] for i in range(N+1)))

    good = [f for f in permutations + singular
            if all(image(A, f) in windows for A in reached)]
    wrong_last = incomplete = 0
    for omitted in reached:
        earlier = reached - {omitted}
        if len(set().union(*earlier)) != N-1:
            continue
        local = [f for f in good if all(image(A, f) in reached for A in earlier)]
        for last in cycle - {E}:
            path = cycle - {last}
            maps = [f for f in local if all(image(p, f) not in path
                                             for p in pairs(Q)-cycle)]
            for second in path - {E}:
                family = [f for f in maps if all(image(p, f) != E
                                                  for p in pairs(Q)-{E, second})]
                # All compatible maps together maximize the available paths.
                if not any(f[N] != N for f in family):
                    continue
                if 0 not in set().union(*(image(Q-{0}, f) for f in family)):
                    continue
                P = set()
                for _ in range(N):
                    previous = P.copy()
                    P |= {p for p in pairs(Q) if any(
                        len(image(p, f)) == 1 or image(p, f) in P for f in family)}
                if cycle <= P:
                    assert previous != path
                    wrong_last += 1
                else:
                    incomplete += 1
    assert wrong_last and incomplete
    return wrong_last, incomplete


if __name__ == "__main__":
    rng = Random(415)
    cases = []
    for n in range(3, 7):
        for _ in range(80):
            rows = [rng.sample(range(n), n), [rng.randrange(n) for _ in range(n)]]
            if connectivity(rows):
                cases.append(restoration(rows, rng.sample(range(n), 2)))
    for k in (2, 3):
        a = construct(4, k, 1)
        cases.append(restoration(a["rows"], a["S"]))
    totals = tuple(map(sum, zip(*cases)))
    assert min(totals) > 0
    print("Machines, rows, gains, maximal multiple fibres", len(cases), *totals)
    print("Critical cut families", [critical(k) for k in range(5, 9)])
