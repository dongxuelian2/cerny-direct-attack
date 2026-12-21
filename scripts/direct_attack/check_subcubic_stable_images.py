"""Reproducible verification for subcubic stable-image reductions and obstructions.

Prints concise verification summaries to stdout; writes zero intermediate files.
"""
from collections import deque
from itertools import combinations
from math import isqrt, sqrt

from direct_attack.rv26_invariants import audit, compose, congruence, image, principals, reset


KARI = (
    (4, 4, 2, 3, 1, 5),
    (1, 5, 3, 4, 2, 0),
)


def cerny(n):
    return (
        tuple((i + 1) % n for i in range(n)),
        tuple(0 if i == n - 1 else i for i in range(n)),
    )


def rystsov6():
    return (
        (1, 2, 3, 0, 4, 5),
        (1, 0, 3, 2, 4, 5),
        (0, 0, 4, 4, 1, 5),
        (0, 1, 2, 3, 5, 4),
    )


def pr33_family(m):
    n = 2 * m + 3
    b_set = {0, m, m + 1, m + 2} | set(range(m + 3, 2 * m + 3))
    rows = []
    v = tuple(0 if q in b_set else q for q in range(n))
    rows.append(v)
    for i in range(m - 1):
        rows.append(tuple(i + 1 if x == i else i if x == i + 1 else x for x in v))
    sc = list(range(n))
    sc[m], sc[m + 1] = m + 1, m
    rows.append(tuple(sc))
    fb = list(range(n))
    fb[0], fb[m] = m, 0
    fb[m + 1], fb[m + 2] = m + 2, m + 1
    rows.append(tuple(fb))
    a = list(range(n))
    for q in (0, m, m + 1, m + 2):
        a[q] = m + 3
    for j in range(m - 1):
        a[m + 3 + j] = m + 3 + j + 1
    a[2 * m + 2] = 1
    rows.append(tuple(a))
    t = list(range(n))
    t[0], t[m], t[m + 1], t[m + 2] = 0, 0, m + 3, m + 3
    for j in range(m):
        t[m + 3 + j] = 0
    rows.append(tuple(t))
    return tuple(rows)


def binary_irred(m, k=None):
    """Binary simple irreducible E2 family: A={0..m-1}, chain Z={m..m+k-1}."""
    if k is None:
        k = m
    n = m + k
    b_set = {0} | set(range(m, n))
    c = tuple(1 if q in b_set else (q + 1) % m for q in range(n))
    a = list(range(n))
    a[0] = m
    for j in range(k - 1):
        a[m + j] = m + j + 1
    a[n - 1] = 1
    return (c, tuple(a))


def is_strongly_connected(rows):
    n = len(rows[0])
    for start in range(n):
        seen = {start}
        q = deque([start])
        while q:
            u = q.popleft()
            for row in rows:
                v = row[u]
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        if len(seen) < n:
            return False
    return True


def pair_distances(rows):
    n = len(rows[0])
    adj = {}
    dist = {}
    q = deque()
    for row in rows:
        for i in range(n):
            for j in range(i + 1, n):
                u, v = row[i], row[j]
                if u == v:
                    if (i, j) not in dist:
                        dist[(i, j)] = 1
                        q.append((i, j))
                else:
                    if u > v:
                        u, v = v, u
                    adj.setdefault((u, v), []).append((i, j))
    while q:
        p = q.popleft()
        d = dist[p]
        for prev in adj.get(p, ()):
            if prev not in dist:
                dist[prev] = d + 1
                q.append(prev)
    assert len(dist) == n * (n - 1) // 2
    return dist


def compress_threshold(subset, dist):
    return min(dist[(min(i, j), max(i, j))] for i, j in combinations(subset, 2))


def verify_binary_irreducible_family():
    for m in range(2, 8):
        rows = binary_irred(m)
        c, a = rows
        n = 2 * m
        expected_rt = (m - 1) * (2 * m - 1)

        # Explicit witness word a^(m+1) (c^(m-1) a^(m+1))^(m-2) of exact length.
        word = (1,) * (m + 1) + ((0,) * (m - 1) + (1,) * (m + 1)) * (m - 2)
        assert len(word) == expected_rt
        cur = frozenset(range(n))
        for idx in word:
            cur = image(cur, rows[idx])
        assert len(cur) == 1

        if m <= 5:
            info = audit(rows, verify_trace=True)
            assert info["sc"] and info["E2"] and info["h"] == 0 and info["d"] == n - 1
            assert len(info["congruences"]) == 2
            assert info["rt"] == expected_rt
        else:
            assert is_strongly_connected(rows)
            assert len(principals(rows)) == 1
            assert len(reset(rows)) == expected_rt

        # Verify rho_K(Qc) = m for all 1 <= K <= m and |Aw & B| <= 1.
        a_set = image(frozenset(range(n)), c)
        b_set = {0} | set(range(m, n))
        assert a_set == frozenset(range(m))
        frontier = {a_set}
        seen_a = {a_set}
        for _ in range(m):
            nxt = set()
            for x in frontier:
                for row in rows:
                    y = image(x, row)
                    assert len(y & b_set) <= 1
                    if y.issubset(a_set):
                        assert len(y) == m
                    if y not in seen_a:
                        seen_a.add(y)
                        nxt.add(y)
            frontier = nxt

        # Verify exact D(L) <= m + L // (m + 1) and e_{E_1}(Aw) == 0 for m <= 5.
        if m <= 5:
            dist = pair_distances(rows)
            e1_pairs = {p for p, d in dist.items() if d == 1}
            assert e1_pairs == set(combinations(sorted(b_set), 2)) | {(1, n - 1)}
            gc_pairs = set(combinations(sorted(b_set), 2))
            q_full = frozenset(range(n))
            seen_q = {q_full: 0}
            dq = deque([q_full])
            max_corank = [0] * (2 * m + 3)
            while dq:
                s = dq.popleft()
                d_len = seen_q[s]
                if n - len(s) > max_corank[d_len]:
                    max_corank[d_len] = n - len(s)
                if d_len < 2 * m + 2:
                    for row in rows:
                        t = image(s, row)
                        if t not in seen_q:
                            seen_q[t] = d_len + 1
                            dq.append(t)
            running = 0
            for length in range(2 * m + 3):
                running = max(running, max_corank[length])
                assert running <= m + length // (m + 1)
            # Exhaust all reachable images of A and check e_{E_1}(Aw) <= 1 and e_{G_c}(Aw) == 0.
            seen_all_a = {a_set}
            dq_a = deque([a_set])
            while dq_a:
                x = dq_a.popleft()
                assert sum(1 for i, j in combinations(sorted(x), 2) if (i, j) in e1_pairs) <= 1
                assert not any((i, j) in gc_pairs for i, j in combinations(sorted(x), 2))
                for row in rows:
                    y = image(x, row)
                    if y not in seen_all_a:
                        seen_all_a.add(y)
                        dq_a.append(y)

    print(
        "[PASS] Binary irreducible short-return family: m=2..7 exact rt=(m-1)(2m-1), "
        "rho_K(Qc)=m (K<=m), h=0, e_{E_1}(Aw)<=1 and e_{G_c}(Aw)=0"
    )


def verify_separation_family():
    for m, k in ((4, 2), (5, 2), (6, 3)):
        rows = binary_irred(m, k)
        n = m + k
        assert is_strongly_connected(rows) and len(principals(rows)) == 1
        q_full = frozenset(range(n))
        seen = {q_full: 0}
        dq = deque([q_full])
        max_corank = [0] * (2 * n + 1)
        while dq:
            s = dq.popleft()
            d_len = seen[s]
            if n - len(s) > max_corank[d_len]:
                max_corank[d_len] = n - len(s)
            if d_len < 2 * n:
                for row in rows:
                    t = image(s, row)
                    if t not in seen:
                        seen[t] = d_len + 1
                        dq.append(t)
        running = 0
        for length in range(2 * n + 1):
            running = max(running, max_corank[length])
            assert running <= k + length // (k + 1)

    for k in range(2, 7):
        m = k * k
        n = m + k
        assert isqrt(n) == k
        rows = binary_irred(m, k)
        assert is_strongly_connected(rows)
        if k <= 4:
            assert len(principals(rows)) == 1
        r = m // 2
        word = (1,) * (k + 1) + ((0, 0) + (1,) * (k + 1)) * (r - 1)
        assert len(word) == (k + 1) + (r - 1) * (k + 3)
        img = frozenset(range(n))
        for idx in word:
            img = image(img, rows[idx])
        assert len(img) == m - r
        assert n - len(img) == k + r >= n // 2

    print(
        "[PASS] D(n-1) vs D(o(n^2)) separation: D(L)<=k+floor(L/(k+1)) checked on (4,2),(5,2),(6,3); "
        "corank k+floor(m/2) at k=2..6"
    )


def verify_transversal_compression_bound():
    controls = (
        ("Cerny-6", cerny(6), 4),
        ("Cerny-8", cerny(8), 4),
        ("Kari-6", KARI, 4),
        ("Rystsov-6", rystsov6(), 3),
        ("PR33-2", pr33_family(2), 3),
        ("PR33-3", pr33_family(3), 2),
        ("BinaryIrred-3", binary_irred(3), 4),
        ("BinaryIrred-4", binary_irred(4), 4),
    )
    checked_images = 0
    for name, rows, max_len in controls:
        n = len(rows[0])
        dist = pair_distances(rows)
        q_full = tuple(range(n))
        frontier = [(q_full, 0)]
        best_len = {frozenset(q_full): 0}
        for length in range(1, max_len + 1):
            nxt = []
            for word_map, _ in frontier:
                for row in rows:
                    comp = compose(word_map, row)
                    img = frozenset(comp)
                    if len(img) >= 2 and img not in best_len:
                        best_len[img] = length
                        assert compress_threshold(img, dist) <= (n - len(img) + 1) + length, (name, img)
                        checked_images += 1
                    nxt.append((comp, length))
            frontier = nxt

    print(
        f"[PASS] Transversal compression bound: c(Qv) <= (n-|Qv|+1)+|v| verified across "
        f"{checked_images} distinct reachable images on 8 DFAs"
    )


def verify_transported_sparsity_and_degree_bound():
    controls = (
        ("Cerny-7", cerny(7), ((0, 1), (1, 0, 1))),
        ("Kari-6", KARI, ((0,), (0, 1))),
        ("BinaryIrred-3", binary_irred(3), ((0,), (1, 1, 1, 1))),
        ("BinaryIrred-4", binary_irred(4), ((0,), (1, 1, 1, 1, 1))),
        ("PR33-2", pr33_family(2), ((0,), (5,))),
        ("PR33-3", pr33_family(3), ((0,), (6, 6))),
    )
    checked_pairs = 0
    for name, rows, words in controls:
        n = len(rows[0])
        dist = pair_distances(rows)
        max_d = max(dist.values())
        for v_word in words:
            v_map = tuple(range(n))
            for idx in v_word:
                v_map = compose(v_map, rows[idx])
            a_set = frozenset(v_map)
            assert 2 <= len(a_set) < n

            # For each z in Q, find a word w of length <= n-1 with z in A w.
            path_to = {}
            q = deque([(a_set, ())])
            seed_x = next(iter(a_set))
            state_seen = {seed_x: ()}
            sq = deque([seed_x])
            while sq:
                u = sq.popleft()
                for idx, row in enumerate(rows):
                    nxt = row[u]
                    if nxt not in state_seen:
                        state_seen[nxt] = state_seen[u] + (idx,)
                        sq.append(nxt)
            for z in range(n):
                w_seq = state_seen[z]
                assert len(w_seq) <= n - 1
                img_w = a_set
                for idx in w_seq:
                    img_w = image(img_w, rows[idx])
                assert z in img_w
                path_to[z] = img_w

            for t in range(n - 1, max_d + n):
                delta_a = max(
                    sum(1 for y in a_set if y != x and dist[(min(x, y), max(x, y))] <= t)
                    for x in a_set
                )
                t_prev = t - (n - 1)
                deg_prev = [
                    sum(1 for y in range(n) if y != z and dist[(min(y, z), max(y, z))] <= t_prev)
                    for z in range(n)
                ]
                for z in range(n):
                    aw = path_to[z]
                    assert deg_prev[z] <= (n - len(aw)) + delta_a, (name, v_word, t, z)
                    checked_pairs += 1

                # Verify exact edge decomposition across Q = A U B.
                b_set = frozenset(range(n)) - a_set
                e_a = sum(1 for i, j in combinations(sorted(a_set), 2) if dist[(i, j)] <= t_prev)
                e_total = sum(1 for (i, j), d in dist.items() if d <= t_prev)
                rhs = e_a
                for b in b_set:
                    d_a = sum(1 for a_q in a_set if dist[(min(a_q, b), max(a_q, b))] <= t_prev)
                    d_b = sum(1 for b2 in b_set if b2 != b and dist[(min(b, b2), max(b, b2))] <= t_prev)
                    rhs += d_a + 0.5 * d_b
                assert abs(e_total - rhs) < 1e-9

    print(
        f"[PASS] Transported degree & sparsity bound: {checked_pairs} (t, z) checks and "
        "exact A/B edge decompositions across 6 DFAs"
    )


def verify_fibre_congruence_quotient_stability():
    # Control 1: C_5 lifted to n=9 with 4 doubletons {0,1}..{6,7} and 1 singleton class {8}.
    v9 = (0, 0, 2, 2, 4, 4, 6, 6, 8)
    c9 = (2, 3, 4, 5, 6, 7, 8, 8, 0)
    d9 = (0, 1, 2, 3, 4, 5, 6, 7, 1)
    b9 = (0, 1, 2, 3, 4, 5, 0, 1, 0)
    rows9 = (v9, c9, d9, b9)
    assert is_strongly_connected(rows9)
    classes9 = ({0, 1}, {2, 3}, {4, 5}, {6, 7}, {8})
    # Verify classes9 is a congruence and quotient is strongly connected synchronizing.
    class_of9 = {q: idx for idx, cls in enumerate(classes9) for q in cls}
    quot9 = []
    for row in rows9:
        q_row = []
        for cls in classes9:
            imgs = {class_of9[row[q]] for q in cls}
            assert len(imgs) == 1
            q_row.append(next(iter(imgs)))
        quot9.append(tuple(q_row))
    quot9 = tuple(quot9)
    assert is_strongly_connected(quot9) and reset(quot9) is not None and reset(rows9) is not None
    ker9 = [(i, j) for i, j in combinations(range(9), 2) if v9[i] == v9[j]]
    assert congruence(rows9, ker9) == (0, 0, 2, 2, 4, 4, 6, 6, 8)

    # Take v = v9: |A| = 5, singleton class {8} is a single-v-fibre congruence class.
    a9 = frozenset(v9)
    assert len(a9) == 5
    q_full = tuple(range(9))
    s_full = tuple(range(5))
    frontier = [(q_full, s_full)]
    for _ in range(5):
        nxt = []
        for u_q, u_s in frontier:
            for row, q_row in zip(rows9, quot9):
                nu_q = compose(u_q, row)
                nu_s = compose(u_s, q_row)
                lhs = 5 - len(set(nu_s))
                rhs = len(a9) - len(set(compose(nu_q, v9)))
                assert lhs <= rhs
                nxt.append((nu_q, nu_s))
        frontier = nxt

    # Control 2: 2-fibre-per-class quotient on n=8 (s=2 == |A|/2, 2 classes of size 4).
    # Classes: C0={0,1,2,3}, C1={4,5,6,7}; v folds {0,1}->0, {2,3}->2, {4,5}->4, {6,7}->6.
    v8 = (0, 0, 2, 2, 4, 4, 6, 6)
    g8_swap = (4, 5, 6, 7, 0, 1, 2, 3)
    g8_rot = (1, 2, 3, 0, 5, 6, 7, 4)
    g8_collapse = (0, 0, 1, 2, 0, 1, 2, 3)
    rows8 = (v8, g8_swap, g8_rot, g8_collapse)
    assert is_strongly_connected(rows8) and reset(rows8) is not None
    ker8 = [(i, j) for i, j in combinations(range(8), 2) if v8[i] == v8[j]]
    assert congruence(rows8, ker8) == (0, 0, 0, 0, 4, 4, 4, 4)
    classes8 = ({0, 1, 2, 3}, {4, 5, 6, 7})
    class_of8 = {q: idx for idx, cls in enumerate(classes8) for q in cls}
    quot8 = tuple(
        tuple(next(iter({class_of8[row[q]] for q in cls})) for cls in classes8)
        for row in rows8
    )
    a8 = frozenset(v8)
    assert len(a8) == 4 and len(classes8) == len(a8) // 2
    frontier8 = [(tuple(range(8)), tuple(range(2)))]
    for _ in range(5):
        nxt = []
        for u_q, u_s in frontier8:
            for row, q_row in zip(rows8, quot8):
                nu_q = compose(u_q, row)
                nu_s = compose(u_s, q_row)
                assert 2 - len(set(nu_s)) <= len(a8) - len(set(compose(nu_q, v8)))
                nxt.append((nu_q, nu_s))
        frontier8 = nxt

    print(
        "[PASS] Fibre-congruence quotient stability: single-fibre C_5 lift (n=9, s=5) and "
        "2-fibre-per-class control (n=8, s=2=|A|/2)"
    )


def verify_prefix_image_sparsity():
    # Exact constant identities for psi(a) and (13 - 8*sqrt(2))/12.
    x0 = sqrt(2) - 1.0
    total = (1.0 - (1.0 - x0) ** 3) / 6.0 + (1.0 - 2.0 * x0) ** 2 / 4.0
    closed = (13.0 - 8.0 * sqrt(2)) / 12.0
    assert abs(total - closed) < 1e-12 and closed < 7.0 / 48.0
    ac = (3.0 + sqrt(2)) / 7.0
    assert abs(0.75 * ac * ac - (ac / 2.0 - ((1.0 - ac) ** 2) / 8.0)) < 1e-12
    for a_int in range(1, 100):
        a = a_int / 100.0
        psi_a = 0.75 * a * a if a <= ac else a / 2.0 - ((1.0 - a) ** 2) / 8.0
        cands = [k * a / 400.0 for k in range(401)]
        if (1.0 - a) / 2.0 <= a:
            cands.append((1.0 - a) / 2.0)
        best = min(
            d * d + (a - d) * (a + min(a, 1.0 - a + d)) / 2.0
            for d in cands
        )
        assert best <= psi_a + 1e-12

    controls = (
        ("Cerny-8", cerny(8)),
        ("Kari-6", KARI),
        ("BinaryIrred-4", binary_irred(4)),
        ("BinaryIrred-5-2", binary_irred(5, 2)),
    )
    checked = 0
    for name, rows in controls:
        n = len(rows[0])
        dist = pair_distances(rows)
        max_d = max(dist.values())
        q_full = frozenset(range(n))
        vis = {q_full: ()}
        dq = deque([q_full])
        sample_vs = []
        while dq and len(vis) < 400:
            s = dq.popleft()
            w = vis[s]
            if 2 <= len(s) <= n // 2 + 1 and len(sample_vs) < 8:
                sample_vs.append((w, s))
            if len(w) >= 8:
                continue
            for idx, row in enumerate(rows):
                ns = image(s, row)
                if ns not in vis:
                    vis[ns] = w + (idx,)
                    dq.append(ns)

        for v_word, a_set in sample_vs:
            path_from_a = {x: () for x in a_set}
            pq = deque(a_set)
            while pq:
                x = pq.popleft()
                for idx, row in enumerate(rows):
                    y = row[x]
                    if y not in path_from_a:
                        path_from_a[y] = path_from_a[x] + (idx,)
                        pq.append(y)

            for r in range(len(v_word) + 1):
                u_word = v_word[:r]
                u_img = q_full
                for idx in u_word:
                    u_img = image(u_img, rows[idx])
                pre = {}
                for q0 in range(n):
                    cur = q0
                    for idx in u_word:
                        cur = rows[idx][cur]
                    pre[cur] = q0

                for t in range(r + n - 1, max_d + 1):
                    delta_a = max(
                        sum(1 for y in a_set if y != x and dist[(min(x, y), max(x, y))] <= t)
                        for x in a_set
                    )
                    t_eff = t - r - (n - 1)
                    for y in u_img:
                        wq = path_from_a[pre[y]]
                        assert len(wq) <= n - 1
                        xy = a_set
                        for idx in wq + u_word:
                            xy = image(xy, rows[idx])
                        assert y in xy and xy.issubset(u_img)
                        lhs = sum(
                            1 for z in u_img
                            if z != y and dist[(min(y, z), max(y, z))] <= t_eff
                        )
                        assert lhs <= (len(u_img) - len(xy)) + delta_a, (name, v_word, r, t, y)
                        checked += 1

    print(
        f"[PASS] Prefix-image sparsity & sub-7/48 constants: exact psi(a) and "
        f"(13-8*sqrt(2))/12 identities; {checked} finite-sample checks across 4 DFAs"
    )


def verify_power_law_and_neighborhood_transport():
    # Exact numerical roots beta_r of sum_{j=1}^r beta^j = 1 and Frankl-Pin binomial inequality.
    roots = []
    for r in range(1, 7):
        lo, hi = 0.5, 1.0
        for _ in range(100):
            mid = 0.5 * (lo + hi)
            if sum(mid ** j for j in range(1, r + 1)) < 1.0:
                lo = mid
            else:
                hi = mid
        roots.append(0.5 * (lo + hi))
        binom3 = (r * (r + 1) * (r + 2)) // 6
        assert binom3 < ((r + 1) ** 3) / 6.0
    assert abs(roots[0] - 1.0) < 1e-12
    assert abs(roots[1] - (sqrt(5) - 1.0) / 2.0) < 1e-12
    for idx in range(len(roots) - 1):
        assert roots[idx] > roots[idx + 1] > 0.5

    controls = (
        ("Cerny-8", cerny(8)),
        ("Kari-6", KARI),
        ("BinaryIrred-4", binary_irred(4)),
    )
    nbhd_checks = 0
    for name, rows in controls:
        n = len(rows[0])
        dist = pair_distances(rows)
        max_d = max(dist.values())

        # Verify universal Frankl-Pin corank floor D_n(C(r+2, 3)) >= r for r=1,2,3.
        q_full = frozenset(range(n))
        vis = {q_full: 0}
        dq = deque([q_full])
        d_by_len = [0] * 11
        while dq:
            s = dq.popleft()
            dl = vis[s]
            if n - len(s) > d_by_len[dl]:
                d_by_len[dl] = n - len(s)
            if dl < 10:
                for row in rows:
                    ns = image(s, row)
                    if ns not in vis:
                        vis[ns] = dl + 1
                        dq.append(ns)
        for length in range(1, 11):
            d_by_len[length] = max(d_by_len[length], d_by_len[length - 1])
        for r in (1, 2, 3):
            binom3 = (r * (r + 1) * (r + 2)) // 6
            assert d_by_len[binom3] >= r, (name, r, binom3, d_by_len[binom3])

        # Verify exact finite-sample neighborhood triangle transport across all (x, z, s).
        for x in range(n):
            path = {x: ()}
            pq = deque([x])
            while pq:
                u = pq.popleft()
                for idx, row in enumerate(rows):
                    v = row[u]
                    if v not in path:
                        path[v] = path[u] + (idx,)
                        pq.append(v)
            for z in range(n):
                w = path[z]
                assert len(w) <= n - 1
                qw = q_full
                for idx in w:
                    qw = image(qw, rows[idx])
                for s in range(n - 1, max_d + 1):
                    s_prev = s - (n - 1)
                    nx = [u for u in range(n) if u != x and dist[(min(x, u), max(x, u))] <= s]
                    e_nx = sum(
                        1 for u, v in combinations(nx, 2)
                        if dist[(min(u, v), max(u, v))] <= s
                    )
                    nz_hit = [
                        u for u in qw
                        if u != z and dist[(min(z, u), max(z, u))] <= s_prev
                    ]
                    e_nz_hit = sum(
                        1 for u, v in combinations(nz_hit, 2)
                        if dist[(min(u, v), max(u, v))] <= s_prev
                    )
                    assert e_nx >= e_nz_hit, (name, x, z, s, e_nx, e_nz_hit)
                    nbhd_checks += 1

    print(
        f"[PASS] Frankl-Pin floor, beta_r roots & neighborhood transport: beta_2=(sqrt(5)-1)/2, "
        f"r<=3 floor, and {nbhd_checks} triangle transport checks across 3 DFAs"
    )


def verify_bifiltered_doubling_and_d1_bound():
    # Exact D(1)=o(n) -> 7/48 polynomial identity on (0, 1/2].
    for k in range(1, 501):
        a = k / 1000.0
        f_a = 0.375 * (1.0 - a) * a * a + (1.0 - ((1.0 + a) / 2.0) ** 3) / 6.0
        exact = a * (19.0 * a * a - 15.0 * a + 3.0) / 48.0
        assert abs((7.0 / 48.0 - f_a) - exact) < 1e-14 and exact > 0.0

    controls = (
        ("Cerny-7", cerny(7), 0),
        ("Kari-6", KARI, 1),
        ("BinaryIrred-5-2", binary_irred(5, 2), 2),
    )
    max_t = 10
    dt_checks = 0
    cn_checks = 0
    for name, rows, expected_dtr in controls:
        n = len(rows[0])
        ident = tuple(range(n))
        seen = {ident: 0}
        dq = deque([ident])
        tr_best = [[n] * n for _ in range(n)]
        for i in range(n):
            tr_best[i][i] = 0
        min_c_at_len = {}
        while dq:
            m_map = dq.popleft()
            d_len = seen[m_map]
            cor = n - len(set(m_map))
            if d_len <= n - 1:
                for i in range(n):
                    j = m_map[i]
                    if cor < tr_best[i][j]:
                        tr_best[i][j] = cor
            if cor > 0:
                fib = {}
                for i, val in enumerate(m_map):
                    fib.setdefault(val, []).append(i)
                for grp in fib.values():
                    if len(grp) >= 2:
                        for idx in range(len(grp)):
                            u = grp[idx]
                            for jdx in range(idx + 1, len(grp)):
                                v = grp[jdx]
                                mp = min_c_at_len.setdefault((u, v), {})
                                if d_len not in mp or cor < mp[d_len]:
                                    mp[d_len] = cor
            if d_len >= max_t:
                continue
            for row in rows:
                nm = tuple(row[x] for x in m_map)
                if nm not in seen:
                    seen[nm] = d_len + 1
                    dq.append(nm)

        d_tr = max(max(row) for row in tr_best)
        assert d_tr == expected_dtr, (name, d_tr, expected_dtr)

        adj = [[None] * n for _ in range(max_t + 1)]
        for t in range(1, max_t + 1):
            for c in range(n):
                a_arr = [0] * n
                for (u, v), mp in min_c_at_len.items():
                    if any(dl <= t and cv <= c for dl, cv in mp.items()):
                        a_arr[u] |= 1 << v
                        a_arr[v] |= 1 << u
                adj[t][c] = a_arr

        for t in range(1, max_t - (n - 1) + 1):
            for c in range(n - d_tr):
                mt = max(x.bit_count() for x in adj[t][c])
                dt = min(x.bit_count() for x in adj[t + n - 1][c + d_tr])
                assert mt <= dt + d_tr, (name, t, c, mt, dt, d_tr)
                dt_checks += 1

        for t1 in range(1, max_t // 2 + 1):
            for t2 in range(t1 + 1, max_t + 1):
                for c1 in range(n):
                    for c2 in range(c1, n):
                        d_in = min(x.bit_count() for x in adj[t2 - t1][c2 - c1])
                        a1 = adj[t1][c1]
                        a2 = adj[t2][c2]
                        for x in range(n):
                            mask = a1[x]
                            for y in range(x + 1, n):
                                if (mask >> y) & 1:
                                    cn = (a2[x] & a2[y]).bit_count()
                                    assert cn >= d_in - c1, (name, t1, t2, c1, c2, x, y, cn, d_in)
                                    cn_checks += 1

    print(
        f"[PASS] Bi-filtered E_{{t,c}} transport/lifting & D(1)=o(n) 7/48 identity: "
        f"D^tr=(0,1,2), {dt_checks} degree-transport and {cn_checks} common-neighbor checks across 3 DFAs"
    )


def verify_structural_barriers():
    # 1. Transversal and G_band(1/3) skew-intersecting barriers.
    transversal_checked = 0
    for m, s in ((6, 4), (10, 4), (10, 6), (20, 8)):
        n = 2 * m
        k = n - s
        a_base = [2 * r for r in range(s - 2)]
        w_fibs = list(range(s - 2, m))
        pairs = []
        for idx1 in range(len(w_fibs)):
            for idx2 in range(idx1 + 1, len(w_fibs)):
                r1, r2 = w_fibs[idx1], w_fibs[idx2]
                for x in (2 * r1, 2 * r1 + 1):
                    for y in (2 * r2, 2 * r2 + 1):
                        pairs.append((frozenset(a_base + [x, y]), frozenset((x, y))))
        r_pad1, r_pad2 = 2 * w_fibs[0], 2 * w_fibs[1]
        for r in range(s - 2):
            for r2 in w_fibs[1:]:
                for y in (2 * r2, 2 * r2 + 1):
                    s_set = frozenset(
                        [2 * u for u in range(s - 2) if u != r] + [2 * r + 1, y, r_pad1]
                    )
                    pairs.append((s_set, frozenset((2 * r + 1, y))))
        for r1 in range(s - 2):
            for r2 in range(r1 + 1, s - 2):
                s_set = frozenset(
                    [2 * u for u in range(s - 2) if u not in (r1, r2)]
                    + [2 * r1 + 1, 2 * r2 + 1, r_pad1, r_pad2]
                )
                pairs.append((s_set, frozenset((2 * r1 + 1, 2 * r2 + 1))))
        assert len(pairs) == (k + 2) * (k + 1) // 2 - (m + s - 2)
        for s_set, b_set in pairs:
            assert len(s_set) == s and len(b_set) == 2 and b_set.issubset(s_set)
            assert len({x // 2 for x in s_set}) == s
        for i in range(len(pairs)):
            si = pairs[i][0]
            for j in range(i + 1, len(pairs)):
                assert not pairs[j][1].issubset(si)
        transversal_checked += 1

    for n, s in ((24, 4), (36, 6)):
        d0 = n // 3
        band_pairs = []
        for d in range(s - 1, d0):
            for x in range(n):
                s_set = frozenset([(x + idx) % n for idx in range(s - 1)] + [(x + d) % n])
                b_set = frozenset((x, (x + d) % n))
                band_pairs.append((s_set, b_set))
        assert len(band_pairs) == n * (d0 - s + 1)
        for s_set, b_set in band_pairs:
            assert len(s_set) == s and b_set.issubset(s_set)
            for p, q in combinations(s_set, 2):
                diff = abs(p - q)
                assert min(diff, n - diff) < d0
        for i in range(len(band_pairs)):
            si = band_pairs[i][0]
            for j in range(i + 1, len(band_pairs)):
                assert not band_pairs[j][1].issubset(si)
        transversal_checked += 1

    # 2. Strongly connected double-cover reduction.
    def exact_dtr(rows):
        n = len(rows[0])
        ident = tuple(range(n))
        seen = {ident: 0}
        dq = deque([ident])
        best = [[n] * n for _ in range(n)]
        for i in range(n):
            best[i][i] = 0
        while dq:
            mp = dq.popleft()
            d_len = seen[mp]
            cor = n - len(set(mp))
            for i in range(n):
                j = mp[i]
                if cor < best[i][j]:
                    best[i][j] = cor
            if d_len >= n - 1:
                continue
            for row in rows:
                nm = tuple(row[x] for x in mp)
                if nm not in seen:
                    seen[nm] = d_len + 1
                    dq.append(nm)
        return max(max(row) for row in best)

    def subset_compress_len(rows, start_set):
        seen = {start_set: 0}
        dq = deque([start_set])
        while dq:
            cur = dq.popleft()
            d_len = seen[cur]
            if len(cur) < len(start_set):
                return d_len
            for row in rows:
                nxt = image(cur, row)
                if nxt not in seen:
                    seen[nxt] = d_len + 1
                    dq.append(nxt)
        return -1

    b4_nonperm = ((1, 2, 0, 2), (2, 3, 1, 0))
    for bm, q0, g0 in ((cerny(4), 3, 0), (b4_nonperm, 0, 0)):
        m = len(bm[0])
        n = 2 * m
        cov = []
        for idx, row in enumerate(bm):
            nrow = [0] * n
            for q in range(m):
                for bit in (0, 1):
                    nb = bit ^ (1 if q == q0 and idx == g0 else 0)
                    nrow[2 * q + bit] = 2 * row[q] + nb
            cov.append(tuple(nrow))
        cov.append(tuple(2 * q for q in range(m) for _ in (0, 1)))
        cov = tuple(cov)
        assert reset(cov) is not None
        for s_start in range(n):
            reach = {s_start}
            rq = deque([s_start])
            while rq:
                x = rq.popleft()
                for row in cov:
                    if row[x] not in reach:
                        reach.add(row[x])
                        rq.append(row[x])
            assert len(reach) == n
        c0 = m - len(set(bm[g0]))
        assert exact_dtr(cov) <= 6 * exact_dtr(bm) + 2 * c0
        for sub in combinations(range(m), 3):
            s_bar = frozenset(sub)
            s_lift = frozenset(2 * q for q in sub)
            assert subset_compress_len(cov, s_lift) >= subset_compress_len(bm, s_bar)

    # 3. Simple O(1)-leaky band-graph barrier.
    for m in (3, 4, 6, 10):
        n = 3 * m
        a_gen = tuple((x + 1) % n for x in range(n))
        b_gen = tuple(0 if x == n - 1 else x for x in range(n))
        u_gen = tuple(x % m for x in range(n))
        band_rows = (a_gen, b_gen, u_gen)
        assert len(pair_distances(band_rows)) == n * (n - 1) // 2
        if m <= 6:
            assert all(len(set(congruence(band_rows, [p]))) == 1 for p in combinations(range(n), 2))
        g0 = {
            (x, y)
            for x in range(n)
            for y in range(x + 1, n)
            if min(y - x, n - (y - x)) >= m
        }
        assert len(g0) == 3 * m * (m + 1) // 2
        leaks = []
        rev = {}
        for x in range(n):
            for y in range(x + 1, n):
                for row in band_rows:
                    nx, ny = row[x], row[y]
                    key = None if nx == ny else ((nx, ny) if nx < ny else (ny, nx))
                    rev.setdefault(key, []).append((x, y))
        for row in band_rows:
            cnt = 0
            for x in range(n):
                for y in range(x + 1, n):
                    if (x, y) not in g0:
                        nx, ny = row[x], row[y]
                        if nx == ny or ((nx, ny) if nx < ny else (ny, nx)) in g0:
                            cnt += 1
            leaks.append(cnt)
        assert tuple(leaks) == (0, 2, 0)
        dist_g0 = {p: 0 for p in g0}
        dq = deque(g0)
        for p in rev.get(None, ()):
            if p not in dist_g0:
                dist_g0[p] = 1
                dq.append(p)
        while dq:
            p = dq.popleft()
            for prev in rev.get(p, ()):
                if prev not in dist_g0:
                    dist_g0[prev] = dist_g0[p] + 1
                    dq.append(prev)
        for x in range(n):
            for y in range(x + 1, n):
                if (x, y) not in g0:
                    if y - x < m:
                        p, q, d_arc = x, y, y - x
                    else:
                        p, q, d_arc = y, x, n - (y - x)
                    phi = min(d_arc * n - p, (m - d_arc) * n - q)
                    assert dist_g0[(x, y)] == phi
        max_phi = max(dist_g0.values())
        for k_len in range(1, max_phi + 1):
            assert sum(1 for v in dist_g0.values() if 1 <= v <= k_len) <= 2 * k_len

    # 4. Exact l1 rank-stability identity, simple doubleton-fibre Dm, and 2-layer cover.
    for rows in (cerny(6), KARI):
        n = len(rows[0])
        q_full = frozenset(range(n))
        for v_len in (1, 2):
            for g_idx in range(len(rows)):
                v_word = (g_idx,) * v_len
                a_set = q_full
                for idx in v_word:
                    a_set = image(a_set, rows[idx])
                for w_word in ((0,), (1,), (0, 1), (1, 0), (0, 1, 0)):
                    counts = [0] * n
                    for st in a_set:
                        cur = st
                        for idx in w_word + v_word:
                            cur = rows[idx][cur]
                        counts[cur] += 1
                    l1 = sum(abs(counts[z] - 1) for z in a_set) + sum(
                        counts[z] for z in range(n) if z not in a_set
                    )
                    img_sz = sum(1 for z in range(n) if counts[z] > 0)
                    assert l1 == 2 * (len(a_set) - img_sz)

    for m in range(2, 13):
        n = 2 * m
        u_gen = tuple(x % m for x in range(n))
        h_gen = tuple(1 if x == n - 1 else x + 1 for x in range(n))
        dm_rows = (u_gen, h_gen)
        # The final return u contributes one letter to the corank budget.
        a_set = frozenset(range(m))
        boundary = a_set
        for _ in range(m + 1):
            boundary = image(boundary, h_gen)
        assert len(image(boundary, u_gen)) == m - 1
        seen_active = {a_set: 0}
        pending = deque([a_set])
        while pending:
            active = pending.popleft()
            k = seen_active[active]
            assert m - len(image(active, u_gen)) <= (k + 1) // (m + 2)
            if k < 3 * (m + 2):
                for row in dm_rows:
                    nxt = image(active, row)
                    if nxt not in seen_active:
                        seen_active[nxt] = k + 1
                        pending.append(nxt)
        if m <= 7:
            assert all(len(set(congruence(dm_rows, [p]))) == 1 for p in combinations(range(n), 2))
            e1_cnt = sum(
                1
                for x in range(n)
                for y in range(x + 1, n)
                if u_gen[x] == u_gen[y] or h_gen[x] == h_gen[y]
            )
            assert e1_cnt == m + 1
            rw = reset(dm_rows)
            assert rw is not None and len(rw) == 2 * m * m - 2 * m + 1
        if m <= 5:
            q_full = frozenset(range(n))
            vis = {q_full: 0}
            dq = deque([q_full])
            d_by_len = [0] * 13
            while dq:
                s_cur = dq.popleft()
                dl = vis[s_cur]
                if n - len(s_cur) > d_by_len[dl]:
                    d_by_len[dl] = n - len(s_cur)
                if dl < 12:
                    for row in dm_rows:
                        ns = image(s_cur, row)
                        if ns not in vis:
                            vis[ns] = dl + 1
                            dq.append(ns)
            for l_len in range(1, 13):
                d_by_len[l_len] = max(d_by_len[l_len], d_by_len[l_len - 1])
                assert d_by_len[l_len] <= m + (l_len - 1) // (m + 2)
        w_reset = [0] + [1] * (m + 1) + [0]
        for j in range(1, m - 1):
            w_reset.extend([1] * j + [0] + [1] * (2 * m - 1 - j) + [0])
        assert len(w_reset) == 2 * m * m - 2 * m + 1
        s_end = frozenset(range(n))
        for idx in w_reset:
            s_end = image(s_end, dm_rows[idx])
        assert len(s_end) == 1

    # Transverse 2-class congruence cover of C_5.
    bm5 = cerny(5)
    m5 = 5
    n10 = 2 * m5
    cov2 = []
    for row in bm5:
        cov2.append(tuple(2 * row[q] + b for q in range(m5) for b in (0, 1)))
    cov2.append(tuple(2 * q for q in range(m5) for _ in (0, 1)))
    cov2.append(tuple(2 * q + (1 - b) for q in range(m5) for b in (0, 1)))
    cov2.append(tuple(2 * ((q + 1) % m5 if b == 1 else q) + b for q in range(m5) for b in (0, 1)))
    cov2 = tuple(cov2)
    assert reset(cov2) is not None
    assert len(set(congruence(cov2, [(2 * q, 2 * q + 1) for q in range(m5)]))) == 1
    assert len(set(congruence(cov2, [(0, 2)]))) == 2

    print(
        f"[PASS] Structural barriers (Theorem 10): {transversal_checked} skew families, "
        f"2 double covers, 4 band-graph DFAs, exact l1 identity, Dm (m=2..12), and C5 transverse cover"
    )


def main():
    verify_binary_irreducible_family()
    verify_separation_family()
    verify_transversal_compression_bound()
    verify_transported_sparsity_and_degree_bound()
    verify_fibre_congruence_quotient_stability()
    verify_prefix_image_sparsity()
    verify_power_law_and_neighborhood_transport()
    verify_bifiltered_doubling_and_d1_bound()
    verify_structural_barriers()
    print("All subcubic stable-image checks passed.")


if __name__ == "__main__":
    main()
