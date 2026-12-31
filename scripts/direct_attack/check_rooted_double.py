"""Pairwise representatives, weighted pair paths and erasing permutations."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb

from direct_attack.check_deletion_kernels import distance, family, merging, pairs, sink
from direct_attack.check_permutation_cuts import compose, dot, group_words, norm2, push


def image(S, a):
    return frozenset(a[x] for x in S)


def sets(K, B):
    """Record shortest words for every reachable image of K."""
    start = frozenset(K)
    words = {start: ()}
    queue = [start]
    for S in queue:
        for i, a in enumerate(B):
            V = image(S, a)
            if V not in words:
                words[V] = words[S]+(i,)
                queue.append(V)
    return words


def sections(m, d, B, u=()):
    """Use the true maximum single forcing length, with the suffix u charged once."""
    K = sink(m*d, B)
    U = K
    for i in u:
        U = image(U, B[i])
    labels = range(m)
    domain = [tuple(x for x in sorted(U) if x//d == i) for i in labels]
    assert all(1 <= len(C) <= 2 for C in domain)
    words = sets(K, B)
    single = {}
    joint = {}
    for S, path in words.items():
        counts = Counter(x//d for x in S)
        fixed = [x for x in sorted(S) if counts[x//d] == 1]
        for x in fixed:
            single.setdefault(x, path)
        for xy in combinations(fixed, 2):
            joint.setdefault(xy, path)
    assert set(single) == K
    T = max(map(len, single.values()))
    assert T <= m*d
    limit = 2*T+len(u)
    good = {xy: w for xy, w in joint.items() if len(w) <= limit}
    forbidden = [(x, y) for i, j in pairs(m) for x in domain[i] for y in domain[j]
                 if (x, y) not in good]
    solutions = [s for s in product(*domain)
                 if all(pair in good for pair in combinations(s, 2))]
    assert solutions and set().union(*map(set, solutions)) == U
    return K, solutions[0], good, len(forbidden), min(len(w) for S, w in words.items()
                                                    if len(S) == m), limit


def circles(m):
    # Fix the first letter. Exhaust all label permutations and both outputs
    # for each point of the second letter, excluding bijections on the states.
    a = tuple((x+2) % (2*m) for x in range(2*m))
    totals = Counter()
    for p in permutations(range(m)):
        for signs in product(range(2), repeat=2*m):
            b = tuple(2*p[x//2]+t for x, t in enumerate(signs))
            if len(set(b)) == 2*m:
                continue
            K, _, _, count, low, limit = sections(m, 2, (a, b))
            totals["tested"] += 1
            totals["proper sink"] += len(K) < 2*m
            totals["with prohibitions"] += count > 0
            totals["forbidden"] += count
            totals["longer simultaneous"] += low > limit
    print("sections", m, sorted(totals.items()))
    return totals


def action(n, A, path):
    out = tuple(range(n))
    for i in path:
        out = compose(out, A[i])
    return out


def routes(n, A, S, K, limit):
    """Shortest words from S in the subset graph, including collisions."""
    start = frozenset(S)
    paths = {start: ()}
    queue = [start]
    for W in queue:
        if K is not None and W <= K:
            return paths[W]
        if len(paths[W]) == limit:
            continue
        for i, a in enumerate(A):
            V = image(W, a)
            if V not in paths:
                paths[V] = paths[W]+(i,)
                queue.append(V)
        assert len(queue) <= n*(n+1)//2
    assert K is None
    return paths


def lifts(m, d, B, u, extras):
    """Construct just the edges from the proof, with original word witnesses."""
    n = m*d
    E = pairs(m)
    K, S, good, _, _, _ = sections(m, d, B, u)
    parts = [frozenset(x for x in K if x//d == i) for i in range(m)]
    price = 5*n+2+len(u)
    to_sink = {}
    tested = syn = lifted = shifts = 0
    longest = 0
    for f in extras:
        tested += 1
        A = B+(f,)
        if len(merging(n, A)) != comb(n, 2):
            continue
        syn += 1
        steps = {}
        for i, j in E:
            for r, b in enumerate(B):
                to = tuple(sorted((b[d*i]//d, b[d*j]//d)))
                steps[i, j, to] = (1, (r,))
            t = good[S[i], S[j]]
            b = action(n, B, t)
            p, q = sorted(r for r in range(m) if b[d*r]//d in (i, j))
            assert image(parts[p] | parts[q], b) == {S[i], S[j]}
            shifts += (i, j) != (p, q)
            for W, v in routes(n, A, (S[i], S[j]), None, n-1).items():
                if W not in to_sink:
                    to_sink[W] = routes(n, B, W, K, 2*n-2)
                path = t+v+to_sink[W]
                assert len(path) <= price
                a = action(n, A, path)
                outputs = [image(parts[z], a) for z in (p, q)]
                assert all(len(U) == 1 and U <= K for U in outputs)
                to = tuple(sorted(next(iter(U))//d for U in outputs))
                key = p, q, to
                if key not in steps or (price, len(path)) < (steps[key][0], len(steps[key][1])):
                    steps[key] = (price, path)
        best = {(i, i): (0, ()) for i in range(m)}
        for _ in E:
            for (i, j, to), (cost, word) in steps.items():
                if to in best and ((i, j) not in best or best[i, j][0] > cost+best[to][0]):
                    best[i, j] = (cost+best[to][0], word+best[to][1])
        for i, j in E:
            cost, word = best[i, j]
            out = image(parts[i] | parts[j], action(n, A, word))
            assert len(word) <= cost and out <= K and len({x//d for x in out}) == 1
            assert all(best[i, j][0] <= 1+best[tuple(sorted((b[d*i]//d, b[d*j]//d)))][0]
                       for b in B)
            lifted += 1
            longest = max(longest, len(word))
    print("lifts", (m, d, len(K)), tested, syn, lifted, shifts, longest)
    return tested, syn, lifted, shifts, longest


def probes():
    # One fold, with and without transients. Two orbits on unordered pairs.
    m, d = 4, 2
    n = m*d
    a = tuple((x+d) % n for x in range(n))
    for toggle in (False, True):
        b = (0, 0)+tuple(x ^ int(toggle) for x in range(2, n))
        extras = (w for i, j in pairs(n) for w in product((i, j), repeat=n)
                  if len(set(w)) == 2)
        expected = (7112, 7048, 42288, 35240, 11) if toggle else (7112, 6808, 40848, 0, 11)
        assert lifts(m, d, (a, b), (), extras) == expected
    # A nonempty suffix on three-point parts. The first fibre collapses,
    # every other fibre has two outputs, and a cyclic sign change restores K.
    m, d = 4, 3
    n = m*d
    a = tuple((x+d) % n for x in range(n))
    b = (0,)*d+tuple(x//d*d+min(1, x % d) for x in range(d, n))
    c = tuple(x//d*d+(x+1) % d for x in range(n))
    extras = (tuple(j if z == i else z for z in range(n))
              for i in range(n) for j in range(n) if i != j)
    assert lifts(m, d, (a, b, c), (1,), extras) == (132, 72, 432, 360, 15)


def sweep(m, short, gate, erase_then_move):
    """Use exact dyadic numerators, then select one actual emptying product."""
    y = (1,)*m
    scale = 1
    steps = []
    while m*norm2(y) >= scale**2:
        E = norm2(y)
        if 4*m*y[gate]**2 >= E:
            p = erase_then_move
            steps.append((y, p, True))
            y = push(tuple(z if i != gate else 0 for i, z in enumerate(y)), p)
            assert 4*m*norm2(y) <= (4*m-1)*E
        else:
            p = min(short, key=lambda v: dot(y, push(y, v)))
            z = push(y, p)
            steps.append((y, p, False))
            y = tuple(x+t for x, t in zip(y, z))
            assert norm2(y) < 4*E
            scale *= 2
        assert len(steps) < 1000
    assert sum(y) < scale
    # At each average choose a branch with no larger remaining mass.
    suffix = (1,)*m
    chosen = []
    for row, p, erase in reversed(steps):
        moved = compose(p, suffix)
        if erase:
            suffix = tuple(t if i != gate else 0 for i, t in enumerate(moved))
        elif dot(row, moved) <= dot(row, suffix):
            suffix = moved
        else:
            continue
        chosen.append((p, erase))
    assert not any(suffix)
    alive = set(range(m))
    for p, erase in reversed(chosen):
        if erase:
            alive.discard(gate)
        alive = {p[x] for x in alive}
    assert not alive
    return len(steps)


def sweeps(m):
    perms = list(permutations(range(m)))
    total = depth = 0
    for k in (1, 2):
        for B in combinations(perms, k):
            if len(sink(m, B)) < m:
                continue
            words = group_words(m, B)
            h = max(min(len(w) for p, w in words.items() if p[x] == y)
                    for x in range(m) for y in range(m))
            short = [p for p in words if len(words[p]) <= h]
            for gate in range(m):
                for p in perms:
                    depth = max(depth, sweep(m, short, gate, p))
                    total += 1
    print("sweeps", m, total, depth)
    return total, depth


def adjacent(m):
    n = 2*m
    swaps = tuple(tuple(x+2 if x//2 == i else x-2 if x//2 == i+1 else x
                        for x in range(n)) for i in range(m-1))
    b = (0, 0)+tuple(x ^ 1 for x in range(2, n))
    f = (2,)+tuple(range(1, n))
    B = swaps+(b,)
    A = B+(f,)
    assert len(sink(n, B)) == n
    assert set(merging(n, B)) == {(i, i+1) for i in range(0, n, 2)}
    if n <= 16:
        family(A)
        assert distance(n, A) == comb(m, 2)+2*m-1
        words = sets(set(range(n)), B)
        assert min(len(w) for S, w in words.items() if len(S) == m) == comb(m, 2)+m
    reset = (m-1, m)
    low = (m-1,)
    for j in range(2, m+1):
        low += tuple(reversed(range(j-1)))+(m-1,)
        if j >= 3:
            reset += (0,)+tuple(reversed(range(1, j-1)))+(m-1, m)
    reset += (0, m-1)
    assert len(set(action(n, A, reset))) == 1 and len(reset) == comb(m, 2)+2*m-1
    assert len(set(action(n, B, low))) == m and len(low) == comb(m, 2)+m
    if m == 8:
        _, _, _, _, simultaneous, pair_limit = sections(m, 2, B)
        assert (simultaneous, pair_limit) == (36, 18)
        print("adjacent", m, simultaneous, pair_limit)


if __name__ == "__main__":
    for size, counts in [(3, (336, 84, 78, 222, 0)), (4, (5760, 720, 2792, 9328, 16))]:
        keys = ("tested", "proper sink", "with prohibitions", "forbidden", "longer simultaneous")
        assert circles(size) == Counter(dict(zip(keys, counts)))
    probes()
    for size, counts in [(2, (8, 3)), (3, (252, 9)), (4, (20736, 15))]:
        assert sweeps(size) == counts
    for size in range(3, 25):
        adjacent(size)
    print("Adjacent examples through 24 parts passed.")
