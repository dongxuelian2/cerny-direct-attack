"""Reproducible verification for Open Problem 8.1 and reducible E2 theorems.

Runs all exact family audits, finite SAT/action certificates, annular head
checks, order-6 circular polynomial bounds, radical-quotient transversal and
projection barriers, head-dimension exclusion tables, and Hong--Borisov
rational transfer certificates. Prints concise pass summaries to stdout and
writes zero intermediate files.
"""
from collections import Counter, deque
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations, product
from math import comb, gcd, lcm
from pathlib import Path
import sys

from direct_attack.rv26_invariants import (
    IntBasis,
    audit,
    compose,
    image,
    monoid,
    nullspace,
    orbit,
    principals,
    reset,
)


def push(vector, word):
    out = [0] * len(word)
    for q, val in enumerate(vector):
        out[word[q]] += val
    return tuple(out)


def restriction(word, basis):
    return tuple(push(t, word) for t in basis)


def basis_rank(rows):
    b = IntBasis()
    for row in rows:
        b.add(row)
    return len(b), tuple(tuple(v) for v in b.rows.values())


def cut_basis(data):
    n = data["n"]
    vectors = {
        tuple(int(x == y) for x in kernel)
        for kernel in data["core_kernels"]
        for y in set(kernel)
    }
    return tuple(nullspace(sorted(vectors)))


def indicator(points, n):
    return tuple(int(q in points) for q in range(n))


def fibres(row):
    return [tuple(i for i, x in enumerate(row) if x == y) for y in sorted(set(row))]


def ternary_family(n):
    a = tuple(3 if q == 1 else 1 if q == 3 else q for q in range(n))
    b = (0, 1, 1, 0, *range(4, n))
    cycle = (0, *range(4, n), 2)
    c = list(range(n))
    for i, q in enumerate(cycle):
        c[q] = cycle[(i + 1) % len(cycle)]
    c[1], c[3] = 0, c[0]
    return a, b, tuple(c)


def binary_family(n):
    m = n - 2
    k_row = tuple((i + 1) % m for i in range(m)) + (1, 0)
    p_row = list(range(n))
    p_row[m - 1], p_row[m] = m, m - 1
    p_row[m - 2] = m + 1
    return k_row, tuple(p_row)


def count_shortest_resets(rows, t_vec):
    n = len(rows[0])
    assert all(push(t_vec, r) in (t_vec, tuple(-x for x in t_vec), (0,) * n) for r in rows)
    seed = frozenset(range(n))
    depths = {seed: 0}
    ways = {seed: 1}
    first_kill = {seed: None}
    queue = deque([seed])
    total = 0
    rt = None
    kill_steps = set()
    while queue:
        state = queue.popleft()
        d = depths[state]
        if rt is not None and d > rt:
            break
        if len(state) == 1:
            if rt is None:
                rt = d
            if d == rt:
                total += ways[state]
                kill_steps.add(first_kill[state])
            continue
        for row in rows:
            nxt = image(state, row)
            if first_kill[state] is not None:
                fk = first_kill[state]
            else:
                fk = d + 1 if not any(push(t_vec, row)) else None
            if nxt not in depths:
                depths[nxt] = d + 1
                ways[nxt] = ways[state]
                first_kill[nxt] = fk
                queue.append(nxt)
            elif depths[nxt] == d + 1:
                ways[nxt] += ways[state]
                assert first_kill[nxt] == fk
    return rt, total, kill_steps


@cache
def _partitions(n):
    def grow(labels, count):
        if len(labels) == n:
            if count not in (1, n):
                yield labels
        else:
            for p in range(count + 1):
                yield from grow(labels + (p,), max(count, p + 1))

    return tuple(grow((0,), 1))


def _sat_reset_bound(n, rows, bound, mode="sat"):
    import z3

    subsets = range(1, 1 << n)
    full = (1 << n) - 1
    letters = [z3.Bool(f"a{i}") for i in range(len(rows))]
    if mode == "distance":
        solver = z3.SolverFor("QF_BV")
    else:
        solver = z3.Tactic("sat").solver()
    edges = {}
    for s in subsets:
        options = {}
        points = [q for q in range(n) if (s >> q) & 1]
        for a, enabled in zip(rows, letters):
            y = sum(1 << q for q in {a[q] for q in points})
            options.setdefault(y, []).append(enabled)
        edges[s] = {y: z3.Or(xs) for y, xs in options.items()}
        if s != full:
            solver.add(z3.Or([e for y, e in edges[s].items() if y & ~s]))

    pair_states = {((1 << i) | (1 << j)): (i, j) for i, j in combinations(range(n), 2)}
    for p in _partitions(n):
        same = {s for s, (i, j) in pair_states.items() if p[i] == p[j]}
        different = pair_states.keys() - same
        solver.add(z3.Or([edge for s in same for y, edge in edges[s].items() if y in different]))

    pairs = list(pair_states)
    if mode == "distance":
        cap = max(bound + 1, len(pairs))
        width = (cap + 2).bit_length()
        dist = {
            s: z3.BitVec(f"d{s}", width) if s.bit_count() > 1 else z3.BitVecVal(0, width)
            for s in subsets
        }
        solver.add(z3.UGE(dist[full], bound + 1))
        for s in subsets:
            solver.add(z3.ULE(dist[s], cap))
            if s.bit_count() == 1:
                continue
            solver.add(z3.UGT(dist[s], 0))
            for q in range(n):
                if (s >> q) & 1 and (s ^ (1 << q)).bit_count() > 1:
                    solver.add(z3.ULE(dist[s ^ (1 << q)], dist[s]))
            for y, e in edges[s].items():
                if s != y:
                    solver.add(z3.Implies(e, z3.ULE(dist[s], dist[y] + 1)))
            if s in pairs:
                solver.add(z3.Or([z3.And(e, z3.ULT(dist[y], dist[s]))
                                  for y, e in edges[s].items() if s != y]))
    else:
        reach = {s: z3.BoolVal(s.bit_count() == 1) for s in subsets}
        for depth in range(1, max(bound, len(pairs)) + 1):
            prev = reach.copy()
            for s in subsets if depth <= bound else pairs:
                if s.bit_count() == 1:
                    continue
                reach[s] = z3.Bool(f"r{s}_{depth}")
                solver.add(reach[s] == z3.Or(prev[s], *[
                    z3.And(e, prev[y]) for y, e in edges[s].items() if y != s
                ]))
            if depth == bound:
                solver.add(z3.Not(reach[full]))
            if depth == len(pairs):
                solver.add(z3.And([reach[s] for s in pairs]))
    return solver.check() == z3.sat


def _cube_cut_basis(points, dim):
    b = IntBasis()
    b.add([1] * len(points))
    for bit in range(dim):
        b.add((x >> bit) & 1 for x in points)
    return b


def _cube_affine_maps(points, dim):
    b = _cube_cut_basis(points, dim)
    if len(b) != dim + 1:
        return []
    n = len(points)
    fs = []
    for mask in range(1 << n):
        vec = [(mask >> q) & 1 for q in range(n)]
        for i, v in sorted(b.rows.items()):
            if vec[i]:
                g = gcd(v[i], vec[i])
                left, right = v[i] // g, vec[i] // g
                vec = [left * x - right * y for x, y in zip(vec, v)]
        if not any(vec):
            fs.append(mask)
    index = {x: i for i, x in enumerate(points)}
    prefixes = [{x & ((1 << j) - 1) for x in points} for j in range(dim + 1)]
    identity = tuple(range(n))
    out = []

    def gen(j, row):
        if j == dim:
            a = tuple(index[q] for q in row)
            if a != identity and len(set(a)) > 1:
                out.append(a)
            return
        for f in fs:
            nxt = tuple(q | (((f >> i) & 1) << j) for i, q in enumerate(row))
            if all(q in prefixes[j + 1] for q in nxt):
                gen(j + 1, nxt)

    gen(0, (0,) * n)
    return out


def verify_extremal_families_and_d3():
    # Ternary family n = 4..10.
    for n in range(4, 11):
        rows = ternary_family(n)
        t_tern = (1, -1, 1, -1) + (0,) * (n - 4)
        info = audit(rows, verify_trace=(n <= 7))
        rt, count, kills = count_shortest_resets(rows, t_tern)
        assert info["sc"] and info["E2"] and info["h"] == 1 and info["d"] == n - 2
        assert info["Lambda"] == comb(n, 2) - 3
        assert info["k_min"] == (2 if n == 4 else 1)
        assert info["rt"] == rt == n * n - 5 * n + 7 == (n - 2) * (n - 3) + 1
        assert count == 2 and kills == {1}

    # Binary family n = 6..12 (shortest-word & trace up to 12; full audit up to 10).
    for n in range(6, 13):
        rows = binary_family(n)
        t_bin = [0] * n
        t_bin[0], t_bin[n - 1], t_bin[n - 3], t_bin[n - 2] = 1, 1, -1, -1
        rt, total, kills = count_shortest_resets(rows, tuple(t_bin))
        assert rt == (n - 3) ** 2 + 2 == n * n - 6 * n + 11
        assert total == 2 ** (n - 4) and kills == {2}
        if n <= 10:
            info = audit(rows, verify_trace=(n <= 7))
            assert info["sc"] and info["E2"] and info["h"] == 1 and info["d"] == n - 2
            assert info["Lambda"] == comb(n, 2) - 3 and info["k_min"] == 1 and info["rt"] == rt

    # Audited maximal finite witnesses across h=1..4.
    c3 = tuple(product((0, 1), repeat=3))
    cube8 = (
        tuple(c3.index((v[1], v[0], v[2])) for v in c3),
        tuple(c3.index((v[0], v[2], v[1])) for v in c3),
        tuple(c3.index((1 - v[0], v[1], v[2])) for v in c3),
        tuple(c3.index((0, v[1], v[2])) for v in c3),
    )
    witnesses = [
        (4, 1, 3, ((0, 0, 3, 3), (1, 2, 3, 0))),
        (5, 1, 8, ((0, 0, 3, 3, 4), (0, 0, 4, 4, 2), (3, 0, 1, 2, 4))),
        (5, 1, 8, ((1, 2, 3, 0, 4), (3, 2, 2, 3, 4), (4, 1, 1, 4, 3), (4, 2, 2, 4, 0))),
        (5, 1, 4, ((0, 2, 3, 1, 4), (0, 4, 0, 0, 4), (4, 2, 4, 4, 2))),
        (6, 1, 15, ((0, 0, 2, 2, 4, 5), (4, 4, 3, 3, 1, 5), (0, 0, 3, 3, 4, 5), (0, 3, 2, 1, 5, 4))),
        (7, 1, 22, ((0, 0, 6, 6, 5, 4, 2), (1, 1, 3, 3, 4, 5, 6), (0, 0, 3, 3, 4, 5, 6), (2, 1, 0, 3, 4, 6, 5))),
        (6, 2, 7, ((1, 2, 0, 4, 5, 3), (1, 1, 2, 4, 4, 5), (1, 1, 4, 2, 2, 5))),
        (7, 2, 12, ((0, 6, 6, 0, 6, 0, 2), (0, 0, 4, 4, 2, 2, 6), (5, 4, 1, 0, 2, 3, 6))),
        (8, 2, 20, ((4, 4, 1, 1, 3, 3, 7, 6), (5, 6, 6, 5, 6, 5, 7, 1), (3, 2, 1, 0, 4, 5, 6, 7))),
        (9, 2, 29, ((0, 1, 4, 5, 2, 3, 8, 7, 6), (4, 4, 0, 0, 3, 3, 8, 7, 6), (0, 1, 2, 3, 4, 5, 7, 6, 8), (6, 1, 1, 6, 1, 6, 7, 8, 3), (0, 1, 2, 3, 4, 5, 8, 6, 7))),
        (10, 2, 30, ((3, 3, 5, 5, 6, 6, 7, 8, 9, 1), (4, 3, 3, 4, 3, 4, 6, 7, 8, 9), (1, 0, 3, 2, 5, 4, 6, 7, 8, 9))),
        (7, 3, 6, ((5, 3, 0, 6, 4, 2, 1), (1, 4, 4, 0, 3, 0, 3))),
        (8, 3, 11, ((5, 1, 7, 3, 7, 0, 3, 2), (2, 0, 3, 1, 7, 4, 5, 6))),
        (9, 3, 16, ((2, 1, 7, 5, 8, 4, 0, 6, 3), (1, 0, 8, 1, 8, 7, 1, 8, 7))),
        (8, 4, 6, cube8),
    ]
    for n, h, exp_rt, rows in witnesses:
        info = audit(rows, verify_trace=(n <= 7))
        assert info["sc"] and info["E2"] and info["h"] == h and info["rt"] == exp_rt
        assert info["rt"] < info["d"] ** 2
        if (n, h, exp_rt) in ((5, 1, 8), (5, 1, 4)):
            t_b = cut_basis(info)
            supp = sum(any(v[q] for v in t_b) for q in range(info["n"]))
            assert supp == (4 if exp_rt == 8 else 5)

    # Exact arbitrary-alphabet SAT bounds at n=5 (h=1) and n=6 (h=2).
    def t_maps(t):
        n = len(t)
        out = []
        for a in product(range(n), repeat=n):
            if a != tuple(range(n)) and len(set(a)) > 1:
                v = push(t, a)
                if v in (t, tuple(-x for x in t), (0,) * n):
                    out.append(a)
        return out

    pool4 = t_maps((1, -1, 1, -1, 0))
    pool5 = t_maps((-2, 1, 1, 1, -1))
    assert (len(pool4), len(pool5)) == (259, 65)
    assert not _sat_reset_bound(5, pool4, 8, "sat")
    assert not _sat_reset_bound(5, pool4, 8, "distance")
    assert _sat_reset_bound(5, pool4, 7, "sat")
    assert not _sat_reset_bound(5, pool5, 4, "sat")
    assert not _sat_reset_bound(5, pool5, 4, "distance")
    assert _sat_reset_bound(5, pool5, 3, "sat")

    perms3 = [[sum(((x >> j) & 1) << p[j] for j in range(3)) for x in range(8)]
              for p in permutations(range(3))]
    seen, reps = set(), []
    for tail in combinations(range(1, 8), 5):
        pts = (0,) + tail
        if pts in seen:
            continue
        for tr in pts:
            for perm in perms3:
                seen.add(tuple(sorted(perm[x ^ tr] for x in pts)))
        if len(_cube_cut_basis(pts, 3)) == 4:
            reps.append(pts)
    assert len(reps) == 3
    cube_pool_sizes = []
    for pts in reps:
        pool = _cube_affine_maps(pts, 3)
        cube_pool_sizes.append(len(pool))
        assert not _sat_reset_bound(6, pool, 7, "sat")
    assert sorted(cube_pool_sizes) == [141, 311, 323]

    print(
        "[PASS] Extremal families & d<=3 maxima: ternary n=4..10, binary n=6..12, "
        "15 audited witnesses/leaders, SAT n=5 (8,4) and n=6 h=2 (7)"
    )


def _square_path(h):
    n = 4 * h
    rows = []
    for i in range(h - 1):
        p = list(range(n))
        for j in range(4):
            p[4 * i + j], p[4 * (i + 1) + j] = p[4 * (i + 1) + j], p[4 * i + j]
        rows.append(tuple(p))
    rows.append((1, 2, 3, 0) + tuple(range(4, n)))
    rows.append((1, 0, 3, 2) + tuple(range(4, n)))
    rows.append((0, 0, 4, 4) + tuple(range(4, n)))
    return tuple(rows)


def _triple_support8_certificate(diagonal):
    zero_mat = ((0, 0, 0),) * 3

    def times(x, y):
        return tuple(tuple(sum(a * y[i][j] for i, a in enumerate(row)) for j in range(3)) for row in x)

    def mv(v, a):
        return times((v,), a)[0]

    def normal(v):
        return v if next((x for x in v if x), 0) >= 0 else tuple(-x for x in v)

    unit = tuple(tuple(int(i == j) for i in range(5)) for j in range(5))
    p0 = (0,) * 5
    p1, p2, p4, p6, outside = unit
    p3 = tuple(a + b for a, b in zip(p1, p2))
    p5 = tuple(a + b for a, b in zip(p1, p4))
    p7 = (tuple(a + b - c for a, b, c in zip(p1, p2, p6)) if diagonal
          else tuple(a + b for a, b in zip(p2, p6)))
    points = (p0, p1, p2, p3, p4, p5, p6, p7, outside)
    lookup = {x: i for i, x in enumerate(points)}
    l1 = (1, -1, -1, 1, 0, 0, 0, 0, 0)
    l2 = (1, -1, 0, 0, -1, 1, 0, 0, 0)
    r = (1, 0, 0, 1, 0, 0, -1, -1, 0) if diagonal else (1, 0, -1, 0, 0, 0, -1, 1, 0)
    t_basis = (l1, l2, r)
    actions = {}
    for x0, x1, x2, x4, x6 in product(points, repeat=5):
        x3 = tuple(a + b - c for a, b, c in zip(x1, x2, x0))
        x5 = tuple(a + b - c for a, b, c in zip(x1, x4, x0))
        x7 = (tuple(a + b - c for a, b, c in zip(x1, x2, x6)) if diagonal
              else tuple(a + b - c for a, b, c in zip(x2, x6, x0)))
        images = (x0, x1, x2, x3, x4, x5, x6, x7)
        if all(x in lookup for x in images):
            row = tuple(lookup[x] for x in images) + (8,)
            vectors = tuple(push(v, row) for v in t_basis)
            if diagonal:
                act = tuple((v[3] + v[6], v[5], -v[6]) for v in vectors)
            else:
                act = tuple((v[3], v[5], -v[6]) for v in vectors)
            actions.setdefault(act, set()).add(row)

    b_mat = ((0, 0, 0), (0, 0, 0), (0, 0, 1))
    r_vec, r2_vec = (0, 0, 1), (-1, 0, 1)
    assert b_mat in actions
    from_r = [a for a in actions if normal(mv(r_vec, a)) == normal(r2_vec)]
    to_kernel = [a for a in actions if mv(r2_vec, a) != (0, 0, 0) and mv(r2_vec, a)[2] == 0 and mv(r_vec, a)[2]]
    seed_count = 0
    survives = 0
    for a, c in product(from_r, to_kernel):
        seed = (a, b_mat, c)
        if any(times(times(x, y), z) == zero_mat for x, y, z in product(seed, repeat=3)):
            continue
        seed_count += 1
        compatible = [
            g for g in actions
            if not any(times(times(x, y), z) == zero_mat
                       for x, y, z in product((*seed, g), repeat=3) if g in (x, y, z))
        ]
        union = [set() for _ in range(9)]
        for g in compatible:
            for row in actions[g]:
                for q, target in enumerate(row):
                    union[q].add(target)
        if all(8 in orbit(q, lambda p: union[p]) for q in range(8)):
            survives += 1
    assert survives == 0
    return len(actions), seed_count


def _rank2_gen_from_t(t, extra=()):
    n = len(t)
    rows = list(extra)
    for mask in range(1, 1 << (n - 1)):
        if sum(t[i] for i in range(n) if (mask >> i) & 1) == 0:
            for i in range(n - 1):
                for x, y in ((i, i + 1), (i + 1, i)):
                    rows.append(tuple(x if (mask >> j) & 1 else y for j in range(n)))
    return tuple(rows)


def verify_mortality_support_escape_and_rigidity():
    # Exact h=2 mortality witness (ell_T = 4).
    planar = ((1, 2, 0, 4, 5, 3), (1, 1, 2, 4, 4, 5), (1, 1, 4, 2, 2, 5))
    info = audit(planar, verify_trace=True)
    basis = cut_basis(info)
    assert info["E2"] and info["sc"] and info["h"] == 2 and info["d"] == 3
    assert info["algebra_dim"] == 19 and info["rt"] == 7 and info["Lambda"] == 9
    zero2 = ((0,) * 6,) * 2
    kill_paths2 = orbit(basis, lambda ts: (restriction(a, ts) for a in planar))
    assert len(kill_paths2[zero2]) == 4
    assert kill_paths2[zero2] == (1, 0, 0, 1)

    # Full-support checkerboard family ell_T = h(h+1)/2 for h = 2, 3.
    for h in (2, 3):
        rows = _square_path(h)
        d = audit(rows, verify_trace=(h == 2))
        t_b = cut_basis(d)
        assert d["E2"] and d["sc"] and d["h"] == h
        assert all(any(t[q] for t in t_b) for q in range(d["n"]))
        zero_h = ((0,) * d["n"],) * h
        ell = len(orbit(t_b, lambda ts: (restriction(a, ts) for a in rows))[zero_h])
        assert ell == h * (h + 1) // 2

    # Sharp proper-support mortality s = 4,5,6,7,8 -> 1,1,1,3,3.
    def cut_action_control(s):
        d = s - 2
        basis_d = [tuple(int(i == j) for i in range(d + 1)) for j in range(d + 1)]
        pts = [tuple(0 for _ in range(d + 1)), *basis_d[:d], (*([1] * d), 0), basis_d[-1]]
        n = len(pts)
        letters = [tuple(d + 2 if x[k] else 0 for x in pts) for k in range(d + 1)]
        letters.append(tuple(0 if x[-1] else d + 2 for x in pts))
        letters.extend(tuple(p if x[-1] else q for x in pts) for p, q in combinations(range(n), 2))
        return tuple(letters)

    s7 = ((0, 4, 5, 6, 1, 2, 3, 7), (4, 4, 7, 7, 0, 6, 5, 1), (0, 1, 2, 3, 5, 4, 6, 7))
    s8 = ((4, 5, 6, 7, 0, 1, 2, 3, 8), (8, 8, 0, 0, 4, 5, 6, 7, 1),
          (1, 2, 3, 0, 4, 5, 6, 7, 8), (0, 1, 2, 3, 5, 6, 7, 4, 8))
    for s, rows, exp_ell in (
        (4, cut_action_control(4), 1),
        (5, cut_action_control(5), 1),
        (6, cut_action_control(6), 1),
        (7, s7, 3),
        (8, s8, 3),
    ):
        d = audit(rows, verify_trace=True)
        t_b = cut_basis(d)
        supp = sum(any(v[q] for v in t_b) for q in range(d["n"]))
        assert d["E2"] and d["sc"] and supp == s
        zero_s = ((0,) * d["n"],) * len(t_b)
        ell = len(orbit(t_b, lambda ts: (restriction(a, ts) for a in rows))[zero_s])
        assert ell == exp_ell

    assert _triple_support8_certificate(False) == (165, 80)
    assert _triple_support8_certificate(True) == (101, 24)

    # Fibre-excess witnesses (zero excess for balanced nonuniform; >= 1 for odd).
    pairs = (0, 1, 0, 1, 2, 2)
    nonunif = _rank2_gen_from_t((1, 1, -1, -1, 2, -2), (pairs,))
    dn = audit(nonunif, verify_trace=True)
    tn = cut_basis(dn)
    assert dn["E2"] and dn["h"] == 1 and not any(restriction(pairs, tn)[0])
    assert all(len(f) == 2 for f in fibres(pairs))

    odd_rows = _rank2_gen_from_t((1, 1, 1, -1, -2))
    do = audit(odd_rows, verify_trace=True)
    to = cut_basis(do)
    assert do["E2"] and do["h"] == 1
    for w in monoid(odd_rows):
        if not any(restriction(w, to)[0]):
            delta = sum(max(0, len(f) - 2) for f in fibres(w))
            assert delta >= 1

    # Sharp 3/4 Boolean-cube rigidity: prism rt=7 > 6 and exhaustive slope check d=2..5.
    assert info["rt"] == 7 > 3 * 4 // 2
    for dim in range(2, 6):
        verts = tuple(product((0, 1), repeat=dim))
        for a in product((-1, 0, 1), repeat=dim):
            k = sum(x != 0 for x in a)
            if k < 2:
                continue
            for b in range(-dim, dim + 2):
                cnt = sum(b + sum(u * v for u, v in zip(a, x)) in (0, 1) for x in verts)
                assert 4 * cnt <= 3 * (2 ** dim)
                if 4 * cnt == 3 * (2 ** dim):
                    assert k in (2, 3)

    print(
        "[PASS] Mortality, escape & rigidity: h=2 max 4, checkerboard h=2..3, "
        "proper s=4..8 (1,1,1,3,3) + s=8 certificate (165/80, 101/24), fibre excess, 3/4 cube"
    )


def _poly_divmod(num, den):
    """Exact polynomial division in Q[x] with Fraction coefficients (low degree first)."""
    num = list(map(Fraction, num))
    den = list(map(Fraction, den))
    while den and den[-1] == 0:
        den.pop()
    assert den
    rem = list(num)
    if len(rem) < len(den):
        return [Fraction(0)], rem
    quot = [Fraction(0)] * (len(rem) - len(den) + 1)
    lead = den[-1]
    for i in range(len(rem) - len(den), -1, -1):
        coeff = rem[i + len(den) - 1] / lead
        quot[i] = coeff
        if coeff:
            for j, d_c in enumerate(den):
                rem[i + j] -= coeff * d_c
    while len(rem) > 1 and rem[-1] == 0:
        rem.pop()
    return quot, rem


def _cyclotomic_poly(n):
    """Exact integer coefficients (low degree first) of Phi_n(x)."""
    # Compute via x^n - 1 = prod_{d|n} Phi_d(x).
    cache_phi = {}
    for d in range(1, n + 1):
        if n % d == 0:
            poly = [-1] + [0] * (d - 1) + [1]
            for e in range(1, d):
                if d % e == 0:
                    poly, rem = _poly_divmod(poly, cache_phi[e])
                    assert all(c == 0 for c in rem)
            cache_phi[d] = [int(c) for c in poly]
    return cache_phi[n]


def _reduce_mod(t_basis):
    """RREF reduction modulo rows of t_basis."""
    m = [list(map(Fraction, row)) for row in t_basis]
    cols = len(m[0])
    pivots = []
    for j in range(cols):
        r = len(pivots)
        p = next((k for k in range(r, len(m)) if m[k][j]), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        div_val = m[r][j]
        m[r] = [x / div_val for x in m[r]]
        for k, row in enumerate(m):
            if k != r and row[j]:
                m[k] = [x - row[j] * y for x, y in zip(row, m[r])]
        pivots.append(j)
    echelon = [tuple(row) for row in m[:len(pivots)]]

    def reduce_row(row):
        out = list(map(Fraction, row))
        for i, piv in enumerate(pivots):
            c = out[piv]
            if c:
                out = [x - c * y for x, y in zip(out, echelon[i])]
        scale = lcm(*(x.denominator for x in out)) if any(out) else 1
        return tuple(int(scale * x) for x in out)

    return reduce_row


def _cluster_shape(a):
    n = len(a)
    power = tuple(range(n))
    for level in range(n):
        img = frozenset(power)
        nxt = compose(power, a)
        if len(set(nxt)) == len(img):
            if len(orbit(min(img), lambda q: (a[q],))) == len(img):
                return img, level, power
            return None
        power = nxt
    raise AssertionError(a)


def _verify_annular_fixture(name, rows, a, exp_h, exp_g, exp_rt=None):
    data = audit(rows, verify_trace=True)
    t_basis = cut_basis(data)
    shape = _cluster_shape(a)
    assert shape is not None
    cycle_set, level, terminal = shape
    cycle = [min(cycle_set)]
    while a[cycle[-1]] != cycle[0]:
        cycle.append(a[cycle[-1]])
    m = len(cycle)
    n, h, d = data["n"], data["h"], data["d"]
    t_c = [push(t, terminal) for t in t_basis]
    g, _ = basis_rank(t_c)
    assert data["E2"] and data["sc"] and h == exp_h and g == exp_g
    if exp_rt is not None:
        assert data["rt"] == exp_rt
    e = n - m - h + g

    # Verify characteristic polynomial of a|_{T_C} and cyclotomic divisibility.
    poly_f = [Fraction(1)]
    order_prod = 1
    for k in range(2, m + 1):
        if m % k == 0:
            phi_k = _cyclotomic_poly(k)
            ta = []
            for t in t_c:
                acc = (0,) * n
                cur = t
                for coeff in phi_k:
                    if coeff:
                        acc = tuple(x + coeff * y for x, y in zip(acc, cur))
                    cur = push(cur, a)
                ta.append(acc)
            if basis_rank(ta)[0] < g:
                # Multiply poly_f by phi_k.
                nxt_p = [Fraction(0)] * (len(poly_f) + len(phi_k) - 1)
                for i, c1 in enumerate(poly_f):
                    for j, c2 in enumerate(phi_k):
                        nxt_p[i + j] += c1 * c2
                poly_f = nxt_p
                order_prod *= sum(phi_k)
    assert len(poly_f) - 1 == g

    cuts = []
    for bits in product((0, 1), repeat=m):
        sub = frozenset(q for q, bit in zip(cycle, bits) if bit)
        if not sub or sub == cycle_set:
            continue
        ann = all(sum(t[q] for q in sub) == 0 for t in t_c)
        _, rem = _poly_divmod(bits, poly_f)
        assert ann == (not any(rem))
        if ann:
            assert len(sub) % order_prod == 0
            cuts.append(sub)

    quotient = _reduce_mod(t_basis)
    a_pows = [tuple(range(n))]
    for _ in range(2 * m + d + level + e + 2):
        a_pows.append(compose(a_pows[-1], a))
    assert a_pows[e + m] == a_pows[e] and level <= e

    shape_c = tuple(int(i in cycle_set) for i in range(n))
    controls = tuple(x for x in rows if x != a)
    seeds = [tuple(x - y for x, y in zip(push(shape_c, f), shape_c)) for f in rows]

    # Minimum controls BFS.
    ident = tuple(range(n))
    layer_of = {ident: 0}
    dq = deque([ident])
    while dq:
        x = dq.popleft()
        for letter in rows:
            y = compose(x, letter)
            delta = int(letter != a)
            nd = layer_of[x] + delta
            if nd < layer_of.get(y, 10 ** 9):
                layer_of[y] = nd
                if delta:
                    dq.append(y)
                else:
                    dq.appendleft(y)

    ext_cols = {s: tuple(int(a_pows[level + (-level) % m][i] in s) for i in range(n)) for s in cuts}
    assert all(sum(t[i] * col[i] for i in range(n)) == 0 for col in ext_cols.values() for t in t_basis)

    def compositions(total, places):
        if places == 1:
            yield (total,)
        else:
            for x in range(total + 1):
                for tail in compositions(total - x, places - 1):
                    yield (x,) + tail

    all_m = []
    for seed in seeds:
        m_list = []
        for r in range(d + 1):
            l_vecs = [quotient(push(seed, x)) for x, j in layer_of.items() if j <= r]
            _, l_b = basis_rank(l_vecs)
            _, m_b = basis_rank(quotient(push(v, terminal)) for v in l_b)
            assert len(l_b) - len(m_b) <= e
            m_list.append(m_b)
        all_m.append(m_list)
    for seed, sp_list in zip(seeds, all_m):
        full_m, _ = basis_rank(quotient(push(push(seed, x), terminal)) for x in layer_of)
        assert len(sp_list[d - 1]) == full_m
    counts = Counter()
    for r in range(1, d + 1):
        old_ortho = {
            s: all(sum(v[i] * ext_cols[s][i] for i in range(n)) == 0
                   for sp_list in all_m for v in sp_list[r - 1])
            for s in cuts
        }
        kappa = min(e, level * r)
        lo, hi = max(0, kappa - r), m + kappa - r - 1
        for letters in product(controls, repeat=r):
            terms = []
            for total in range(lo, hi + 1):
                for exps in compositions(total, r + 1):
                    w = a_pows[exps[0]]
                    for letter, j in zip(letters, exps[1:]):
                        w = compose(compose(w, letter), a_pows[j])
                    w = compose(w, terminal)
                    assert 1 + r + total <= m + e
                    terms.append(w)
            for f, seed, sp_list in zip(rows, seeds, all_m):
                raw = [0] * n
                for w in terms:
                    v = push(seed, w)
                    for i in range(n):
                        raw[i] += v[i]
                omega = quotient(raw)
                old_rank = len(sp_list[r - 1])
                assert basis_rank(sp_list[r - 1] + (omega,))[0] == old_rank, (name, r)
                counts["annuli"] += 1
                counts["terms"] += len(terms)
                for s in cuts:
                    if old_ortho[s]:
                        assert sum(omega[i] * ext_cols[s][i] for i in range(n)) == 0
                    counts["pairings"] += len(terms)
    if g == 0 and level > 0:
        assert data["rt"] <= (m - 1) * d + m * level <= d * d
    return counts


def verify_classical_classes_and_annular():
    total = Counter()
    for n in range(4, 9):
        rows = ternary_family(n)
        total.update(_verify_annular_fixture(f"ternary-{n}", rows, rows[2], 1, 0, n * n - 5 * n + 7))

    outside_cluster = ((1, 2, 3, 0, 4, 5), (0, 1, 2, 3, 5, 4), (4, 4, 0, 0, 0, 0), (2, 2, 3, 3, 1, 5))
    cluster_on_supp = ((1, 2, 3, 0, 0), (4, 4, 0, 0, 1), (2, 2, 3, 3, 1))
    total.update(_verify_annular_fixture("outside-cluster", outside_cluster, outside_cluster[2], 1, 0))
    total.update(_verify_annular_fixture("cluster-support", cluster_on_supp, cluster_on_supp[0], 1, 1))

    # Order-6 polynomial P(x) = (1+...+x^{n-1})/Phi_6(x) nonnegativity and max degree <= 9.
    phi6 = _cyclotomic_poly(6)
    for n in (6, 12, 18, 24):
        quot, rem = _poly_divmod([1] * n, phi6)
        assert not any(rem) and all(c >= 0 and c.denominator == 1 for c in quot)
        assert len(quot) - 1 == n - 3

    def phi(k):
        return sum(1 for i in range(1, k + 1) if gcd(i, k) == 1)

    def min_prime_deg(k):
        p = next(pr for pr in range(2, k + 1) if k % pr == 0)
        return (p - 1) * (k // p)

    cands = [(k, phi(k), min_prime_deg(k)) for k in range(2, 50) if phi(k) <= 6]
    max_deg = 0
    for r in range(1, len(cands) + 1):
        for sub in combinations(cands, r):
            if sum(x[1] for x in sub) <= 6:
                max_deg = max(max_deg, sum(x[2] for x in sub))
    assert max_deg == 9

    # 18-state order-6 even-fibre witness (510 proper Y-subsets, 504 high Fourier dim).
    n18 = 18
    a18 = tuple((i + 1) % n18 for i in range(n18))
    b18 = tuple(i - i % 6 + i % 3 for i in range(n18))
    c18 = tuple(0 if i in {0, 3} else 1 for i in range(n18))
    d18 = tuple(0 if i in {0, 2, 4} else 1 for i in range(n18))
    rows18 = (a18, b18, c18, d18)
    d18_info = audit(rows18, verify_trace=False)
    t18 = cut_basis(d18_info)
    assert d18_info["E2"] and d18_info["sc"] and d18_info["h"] == 2
    assert not any(any(v) for v in restriction(b18, t18))
    y_vals = sorted(set(b18))
    assert len(y_vals) == 9 and all(b18.count(y) == 2 for y in y_vals)
    a18_pows = [tuple(range(n18))]
    for _ in range(n18):
        a18_pows.append(compose(a18_pows[-1], a18))
    phase_supp = tuple(j for j in range(n18 - 2) if j % 6 in (0, 1, 2, 3))
    coeff = (1, 2, 2, 1)
    high_dim = 0
    for mask in range(1, (1 << len(y_vals)) - 1):
        s_set = {y for j, y in enumerate(y_vals) if (mask >> j) & 1}
        f_vec = tuple(n18 * int(b18[i] in s_set) - 2 * len(s_set) for i in range(n18))
        rotated = tuple(tuple(f_vec[w[i]] for i in range(n18)) for w in a18_pows[:n18])
        assert all(sum(coeff[j % 6] * rotated[j][i] for j in phase_supp) == 0 for i in range(n18))
        if basis_rank(rotated)[0] >= 7:
            assert basis_rank(rotated[j] for j in (0, 1, 2, 3, 6))[0] == 5
            high_dim += 1
    assert high_dim == 504

    # 4-state non-Eulerian cut-stationary witness and 7-state Eulerian h=2, o=1, d2=3 witness.
    uniform_head = ((1, 2, 3, 0), (0, 0, 3, 3), (1, 1, 2, 2), (0, 0, 2, 2))
    du = audit(uniform_head, verify_trace=True)
    tu = cut_basis(du)
    excess = tuple(sum(a.count(q) for a in uniform_head) - len(uniform_head) for q in range(4))
    assert du["E2"] and du["h"] == 1 and any(excess) and basis_rank(tu + (excess,))[0] == 1

    a7 = (4, 5, 3, 1, 2, 0, 6)
    b7 = (6, 0, 1, 6, 0, 1, 2)
    c7 = (3, 4, 5, 3, 4, 5, 2)
    planar_c = (1, 1, 4, 2, 2, 5, 6)
    a7_pows = [tuple(range(7))]
    for _ in range(5):
        a7_pows.append(compose(a7_pows[-1], a7))
    eul7 = (a7, b7, c7) + tuple(compose(planar_c, p) for p in a7_pows)
    de7 = audit(eul7, verify_trace=True)
    te7 = cut_basis(de7)
    assert de7["E2"] and de7["sc"] and de7["h"] == 2
    assert all(sum(p.count(i) for p in eul7) == len(eul7) for i in range(7))
    pair_cuts = [(i, j) for i, j in combinations(range(7), 2) if all(t[i] + t[j] == 0 for t in te7)]
    d2 = basis_rank(tuple(7 * int(k in pair) - 2 for k in range(7)) for pair in pair_cuts)[0]
    assert d2 == 3 and de7["rt"] <= 1 + 4 * de7["d"] + 1 - 2 * (de7["d"] - d2) == de7["d"] ** 2

    print(
        f"[PASS] Classical classes & annular head: {total['annuli']} annuli ({total['terms']} terms), "
        f"order-6 max deg={max_deg} (504/510), Eulerian h=2 (d2=3)"
    )


def verify_quotient_transversals_and_frankl_controls():
    fixtures = [
        ("Rystsov-6", ((1, 2, 3, 0, 4, 5), (1, 0, 3, 2, 4, 5), (0, 0, 4, 4, 1, 5), (0, 1, 2, 3, 5, 4))),
        ("cube-2", ((0, 2, 1, 3), (2, 3, 0, 1), (0, 1, 0, 1))),
        ("Rystsov-dep", ((1, 2, 3, 0, 4, 5), (1, 0, 3, 2, 4, 5), (0, 0, 4, 4, 1, 5),
                         (0, 1, 2, 3, 5, 4), (0, 0, 1, 1, 2, 3))),
    ]
    checked_windows = 0
    for name, rows in fixtures:
        n = len(rows[0])
        q_set = frozenset(range(n))
        info = audit(rows, verify_trace=True)
        rad = cut_basis(info)
        h = len(rad)
        trans = orbit(tuple(range(n)), lambda w: (compose(w, a) for a in rows))

        @cache
        def sub_paths(s):
            return orbit(s, lambda y: (image(y, a) for a in rows))

        for w in trans:
            s_set = frozenset(w)
            c = n - len(s_set)
            if not (1 <= c <= n - 2):
                continue
            tw = restriction(w, rad)
            k_t = h - basis_rank(tw)[0]
            assert k_t <= c
            win = min(len(p) for y, p in sub_paths(s_set).items() if len(image(y, w)) < len(s_set))
            assert win <= c - k_t + 1
            checked_windows += 1

    # Pooled unequal-rank witness (Cerny-6, dropping window from 5 to 4).
    cerny6 = ((1, 2, 3, 4, 5, 0), (0, 1, 2, 3, 4, 0))
    m6 = monoid(cerny6)
    target = (0, 0, 0, 0, 1, 0)
    rot3 = (3, 4, 5, 0, 1, 2)
    assert target in m6 and compose(rot3, target) in m6
    pooled = (target, compose(rot3, target))
    y_set = frozenset({0, 1, 4})
    paths = orbit(y_set, lambda z: (image(z, a) for a in cerny6))
    assert min(len(p) for z, p in paths.items() if len(z) < len(y_set)) == 6
    assert min(len(p) for z, p in paths.items() if any(len(image(z, w)) < 2 for w in pooled)) == 1

    # Two exact metric counterexamples to unconditional quotient Frankl.
    t6 = ternary_family(6)
    y6 = image(range(6), t6[2])
    assert y6 == frozenset({0, 2, 4, 5})
    assert min(len(p) for z, p in orbit(y6, lambda z: (image(z, a) for a in t6)).items() if len(z) < 4) == 3
    assert comb(4 - 4 + 2, 2) == 1

    cube4 = tuple(product((0, 1), repeat=4))
    rot4 = tuple(cube4.index((v[3], v[0], v[1], v[2])) for v in cube4)
    zero4 = tuple(cube4.index((0, *v[1:])) for v in cube4)
    flip4 = tuple(cube4.index((1 - v[0], *v[1:])) for v in cube4)
    copy4 = tuple(cube4.index((v[2], v[3], v[2], v[3])) for v in cube4)
    d4 = audit((rot4, zero4, flip4, copy4))
    assert d4["sc"] and d4["E2"] and d4["d"] == 4
    y4 = frozenset(copy4)
    assert len(y4) == 4
    assert min(len(p) for z, p in orbit(y4, lambda z: (image(z, a) for a in (rot4, zero4, flip4, copy4))).items()
               if len(z) < 4) == 4 > comb(d4["d"] - len(y4) + 3, 2)

    print(
        f"[PASS] Quotient transversals & Frankl barriers: {checked_windows} windows, "
        "pooled Cerny-6 shortcut (6->1), n=6 (3>1) & 4-cube (4>3) barriers"
    )


def verify_direction_exclusions_and_killing_rank():
    @cache
    def dir_upper(n, d):
        per_mask = sum(comb(d, t) * min(2 ** (t - 1), n // 2) for t in range(1, d + 1))
        forced = sum(comb(d, t) * max(0, n - 2 ** (d - 1) - 2 ** (t - 1)) for t in range(1, d + 1))
        return min(per_mask, comb(n, 2) - forced)

    @cache
    def dir_lower(k, j):
        matchings = sum(comb(j, t) * max(0, -(-(k - 2 ** (j - 1)) // (2 ** (j - t)))) for t in range(1, j + 1))
        return max(comb(j + 1, 2), -(-comb(k, 2) // (k // 2)), matchings)

    @cache
    def dir_table(n, d, cap_n):
        k0 = min(n - 2, 2 ** (d - 1))
        tbl = {(1, 0): 0}
        for k in range(2, k0 + 1):
            for j in range((k - 1).bit_length(), min(k - 1, d - 1) + 1):
                need = dir_lower(k, j)
                if need > cap_n:
                    continue
                pf = comb(n - k + 2, 2) + max(v for (b, rk), v in tbl.items() if b < k and rk <= j)
                sim = cap_n + 1 - need + max(v for (b, rk), v in tbl.items() if b < k and rk < j)
                tbl[k, j] = min(pf, sim)
        return tbl

    # Exact cube subset check through d = 4.
    cube_exact = {}
    for d in range(1, 5):
        m = 2 ** d
        code = {}
        for i, j in combinations(range(m), 2):
            diff = tuple(((i >> t) & 1) - ((j >> t) & 1) for t in range(d))
            sign = next(v for v in diff if v)
            code[i, j] = tuple(v * sign for v in diff)
        for s_mask in range(1, 1 << m):
            pts = [i for i in range(m) if (s_mask >> i) & 1]
            if len(pts) < 2:
                continue
            dirs = len({code[i, j] for i, j in combinations(pts, 2)})
            key = (d, len(pts))
            cube_exact[key] = max(cube_exact.get(key, 0), dirs)
            assert dirs <= dir_upper(len(pts), d)
            if len(pts) > 2 ** (d - 1):
                assert dirs >= dir_lower(len(pts), d)

    expected_all = {2: 4, 3: 6, 4: 11, 5: 23, 6: 43, 7: 81, 8: 152}
    for d, exp_thresh in expected_all.items():
        fails = []
        for n in range(d + 2, 2 ** d + 1):
            cap_n = cube_exact.get((d, n), dir_upper(n, d))
            bnd = 1 + max(dir_table(n, d, cap_n).values())
            if 4 * n > 3 * (2 ** d):
                bnd = min(bnd, comb(d + 1, 2))
            if bnd > (n - 1) ** 2:
                fails.append(n)
        assert max([d + 1, *fails]) + 1 == exp_thresh

    def odd_support_upper(s):
        return (s - 2) ** 2 // 4 if s % 2 == 0 else (s - 3) * (s - 1) // 4 - 1

    expected_proper = {3: 5, 4: 9, 5: 15, 6: 25, 7: 41, 8: 69}
    for d, exp_thresh in expected_proper.items():
        legal = [(n, s) for n in range(d + 2, 2 ** (d - 1) + 2) for s in range(4, n)
                 if d - n + s >= (s - 1).bit_length()]
        failed = []
        for n, s in legal:
            e = d - n + s
            cap_s = comb(n, 2) - comb(s, 2) + min(comb(s, 2), (3 ** e - 1) // 2)
            ell = {4: 1, 5: 1, 6: 1, 7: 3, 8: 3}.get(s, odd_support_upper(s))
            worst = 0
            for m in range(1, min(d, n - (s + 1) // 2) + 1):
                if n > m * (2 ** (d + 1 - m)):
                    continue
                cap_n = min(dir_upper(n, d), cap_s, comb(m, 2) * (3 ** (d + 1 - m)) + (3 ** (d + 1 - m) - 1) // 2)
                tbl = dir_table(n, d, cap_n)
                direct = 1 + max(tbl.values())
                if 4 * n > 3 * (2 ** d):
                    direct = min(direct, comb(d + 1, 2))
                killed = ell + max(v for (k, _), v in tbl.items() if k <= m)
                worst = max(worst, min(direct, killed))
            if worst > (n - 1) ** 2:
                failed.append(n)
        assert max([d + 1, *failed]) + 1 == exp_thresh

    # Full-direction linear-h circuit family (arms = 1, 2).
    for arms in (1, 2):
        d = 3 * arms + 1
        basis_d = [tuple(int(i == j) for i in range(d)) for j in range(d)]
        verts = [(0,) * d, *basis_d, *(tuple(int(i // 3 == j) for i in range(d)) for j in range(arms))]
        n = len(verts)
        labels = [tuple(d if x[k] else 0 for x in verts) for k in range(d)]
        labels.append(tuple(0 if x[-1] else d for x in verts))
        labels.extend(tuple(p if x[-1] else q for x in verts) for p, q in combinations(range(n), 2))
        info = audit(labels)
        assert info["E2"] and info["sc"] and info["h"] == arms and info["k_min"] == 1
        assert info["Lambda"] == comb(n, 2) and info["rt"] == 2

    print(
        "[PASS] Direction exclusions & circuits: all-reducible (4,6,11,23,43,81,152) [5 at d=3], "
        "proper-support (5,9,15,25,41,69), circuit controls"
    )


def verify_hong_borisov_transfer_certificates():
    # Pure-Fraction Bernstein certificates on [lo, hi].
    def eval_bernstein(coeffs_low_to_high, lo, hi):
        deg = len(coeffs_low_to_high) - 1
        span = hi - lo
        power_poly = [Fraction(0)] * (deg + 1)
        cur = [Fraction(1)]
        for k, a_k in enumerate(coeffs_low_to_high):
            if a_k:
                for i, c_i in enumerate(cur):
                    power_poly[i] += a_k * c_i
            if k < deg:
                nxt = [Fraction(0)] * (len(cur) + 1)
                for i, c_i in enumerate(cur):
                    nxt[i] += c_i * lo
                    nxt[i + 1] += c_i * span
                cur = nxt
        bern = [
            sum(power_poly[j] * Fraction(comb(i, j), comb(deg, j)) for j in range(i + 1))
            for i in range(deg + 1)
        ]
        assert all(x >= 0 for x in bern), bern
        return bern

    def poly_mul(p, q):
        out = [Fraction(0)] * (len(p) + len(q) - 1)
        for i, a in enumerate(p):
            for j, b in enumerate(q):
                out[i + j] += a * b
        return out

    def poly_add(p, q, sign=1):
        m = max(len(p), len(q))
        return [(p[i] if i < len(p) else Fraction(0)) + sign * (q[i] if i < len(q) else Fraction(0))
                for i in range(m)]

    # low(c) = ((1+c)^3/8 - 1/8)/6 - c^2(1/2 + c/2 - 1/2) = c/16 + c^2/16 - 23c^3/48
    low = [Fraction(0), Fraction(1, 16), Fraction(1, 16), Fraction(-23, 48)]
    b_poly = [Fraction(1, 2), Fraction(1, 2)]
    a_poly = [Fraction(0), Fraction(17, 12)]
    b3 = poly_mul(poly_mul(b_poly, b_poly), b_poly)
    a3 = poly_mul(poly_mul(a_poly, a_poly), a_poly)
    c2 = [Fraction(0), Fraction(0), Fraction(1)]
    high = poly_add(
        [x * Fraction(1, 6) for x in poly_add(b3, a3, -1)],
        poly_mul(c2, poly_add(b_poly, a_poly, -1)),
        -1,
    )
    pay2 = [Fraction(1, 16), Fraction(-1, 4), Fraction(1, 4)]
    c3_minus_eighth = [Fraction(-1, 48), Fraction(0), Fraction(0), Fraction(1, 6)]
    floor = Fraction(55, 82944)

    one_plus_8c2 = [Fraction(1), Fraction(0), Fraction(8)]
    pay1_num = [Fraction(0), Fraction(0), Fraction(1, 2), Fraction(-1)]
    cert1 = poly_add(poly_add(poly_mul(low, one_plus_8c2), pay1_num, -1),
                     poly_mul([Fraction(0), Fraction(1, 1500)], one_plus_8c2), -1)
    cert2 = poly_add(poly_add(poly_mul(low, one_plus_8c2), pay1_num, -1),
                     [x * Fraction(1, 5000) for x in one_plus_8c2], -1)
    cert3 = poly_add(poly_add(low, pay2, -1), [Fraction(1, 5000)], -1)
    cert4 = poly_add(poly_add(high, pay2, -1), [Fraction(1, 5000)], -1)
    cert5 = poly_add(poly_add(c3_minus_eighth, high), [floor], -1)
    cert6 = poly_add(low, [floor], -1)
    cert7 = poly_add(high, [floor], -1)

    eval_bernstein(cert1, Fraction(0), Fraction(1, 3))
    eval_bernstein(cert2, Fraction(1, 10), Fraction(1, 3))
    eval_bernstein(cert3, Fraction(1, 3), Fraction(6, 17))
    eval_bernstein(cert4, Fraction(6, 17), Fraction(1, 2))
    eval_bernstein(cert5, Fraction(1, 2), Fraction(101, 200))
    eval_bernstein(cert6, Fraction(1, 10), Fraction(6, 17))
    eval_bernstein(cert7, Fraction(6, 17), Fraction(1, 2))

    # Numerical & rational frontier identities.
    assert floor - Fraction(14, 100000) == Fraction(135587, 259200000) > Fraction(1, 2000)
    val = Fraction(7, 48) - floor + Fraction(14, 100000)
    assert val == Fraction(37664413, 259200000)
    assert Fraction(145310235339, 10 ** 12) < val < Fraction(145310235340, 10 ** 12)
    assert Fraction(8, 100) * Fraction(12, 100) + (1 - Fraction(58, 100) ** 3) / 6 == Fraction(35937, 250000)
    above_505 = (1 - Fraction(101, 200) ** 3) / 6
    assert Fraction(7, 48) - above_505 > Fraction(1, 1600)
    assert above_505 < val and Fraction(35937, 250000) < val

    # 7/48 frontier root delta/2 - delta^3/6 = 7/48.
    d_lo = Fraction(300732777897, 10 ** 12)
    d_hi = Fraction(300732777898, 10 ** 12)
    assert d_lo / 2 - d_lo ** 3 / 6 < Fraction(7, 48) < d_hi / 2 - d_hi ** 3 / 6

    # gamma_ell = 0.9 and 0.8 explicit rational saving brackets.
    s9_lo, s9_hi = Fraction(948683298050, 10 ** 12), Fraction(948683298051, 10 ** 12)
    assert s9_lo * s9_lo < Fraction(9, 10) < s9_hi * s9_hi
    sav9_lower = (1 - s9_hi ** 3) / 6 - Fraction(9, 10) * (1 - s9_lo) / 2
    sav9_upper = (1 - s9_lo ** 3) / 6 - Fraction(9, 10) * (1 - s9_hi) / 2
    assert Fraction(144561677251, 10 ** 12) < Fraction(7, 48) - sav9_upper < Fraction(7, 48) - sav9_lower < Fraction(1445616773, 10 ** 10)

    s8_lo, s8_hi = Fraction(894427190999, 10 ** 12), Fraction(894427191000, 10 ** 12)
    assert s8_lo * s8_lo < Fraction(4, 5) < s8_hi * s8_hi
    sav8_lower = (1 - s8_hi ** 3) / 6 - Fraction(4, 5) * (1 - s8_lo) / 2
    sav8_upper = (1 - s8_lo ** 3) / 6 - Fraction(4, 5) * (1 - s8_hi) / 2
    assert Fraction(140652749066, 10 ** 12) < Fraction(7, 48) - sav8_upper < Fraction(7, 48) - sav8_lower < Fraction(1406527491, 10 ** 10)

    # Proper-support Case C polynomial f_kappa(c) = c/16 + (kappa - 7/16)c^2 - 23c^3/48.
    c0_hi = Fraction(1, 50 * 10 ** 14)
    assert Fraction(1, 10) * (Fraction(1, 16) - Fraction(7, 160) - Fraction(23, 4800)) == Fraction(67, 48000)
    assert Fraction(1, 16) - Fraction(23, 48) * Fraction(1, 100) * 3 > 0  # f_kappa'(c) > 0 on [0, 0.1] for kappa >= 7/16
    assert c0_hi * (Fraction(1, 16) + Fraction(1, 16) * c0_hi) < Fraction(67, 48000)  # f_kappa(c_0) < f_0(0.1)
    assert Fraction(1, 16) - Fraction(7, 16) * c0_hi - Fraction(23, 48) * c0_hi * c0_hi > 0

    print(
        "[PASS] Hong--Borisov transfer certificates: 7 rational Bernstein proofs, "
        "37664413/259200000 (0.1453102353395...), frontier delta>=0.300732777897, Case C f_kappa>0"
    )


def main():
    verify_extremal_families_and_d3()
    verify_mortality_support_escape_and_rigidity()
    verify_classical_classes_and_annular()
    verify_quotient_transversals_and_frankl_controls()
    verify_direction_exclusions_and_killing_rank()
    verify_hong_borisov_transfer_certificates()
    print("All Open Problem 8.1 reducible E2 checks passed.")


if __name__ == "__main__":
    main()
