"""Reproducible verification for RV26-combined structural complexity reductions.

Prints concise verification summaries to stdout; writes no intermediate reports.
"""
from collections import deque
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import combinations, product
from math import ceil, comb, log, sqrt

from direct_attack.antipodal_corank_slack import rows as antipodal
from direct_attack.bijective_fiber_returns import nonbijective_boundary, sharp_family
from direct_attack.check_figure3_exact_rt import transitions as figure3
from direct_attack.direct_binary_image_obstruction import record as direct
from direct_attack.optimal_counter_history import profile as counter
from direct_attack.rv26_invariants import (
    audit, compose, image, monoid, nullspace, orbit, principals, reset, semigroup_radical,
)
from direct_attack.transposition_fold_obstruction import record as fold


P3_STRIPS = [
    (415, 455, 482),
    (455, 495, 461),
    (495, 535, 436),
    (535, 575, 409),
    (575, 615, 379),
    (615, 650, 351),
]
KARI = [[4, 4, 2, 3, 1, 5], [1, 5, 3, 4, 2, 0]]


def cycle(n):
    return [(i + 1) % n for i in range(n)]


def unit(n, p, q):
    return [q if i == p else i for i in range(n)]


def adjacent(n):
    return [[i + 1 if q == i else i if q == i + 1 else q for q in range(n)]
            for i in range(n - 1)]


def cerny(n):
    return [cycle(n), unit(n, n - 1, 0)]


def choose(n, k):
    return comb(n, k) if n >= k else 0


def J(b, c):
    return choose(c + 1, 3) - choose(c - b + 2, 3)


def johnson(n, r):
    upper = n * ((n - 1) // (r - 1)) // r
    if (n - 1) % (r - 1) == 0 and n * ((n - 1) // (r - 1)) % r:
        upper -= 1
    return upper


def simple_bound(n, r, packing_cap):
    return min((choose(n - k + 2, 3) + (k - 1) // (r - 1) * packing_cap, k)
               for k in range(2, n + 1))


def packing(p, n):
    """Exact floor of (n^(1 + log_p 2) - n) / p via certified high-precision bounds."""
    if n < p:
        return 0
    q = n
    k = 0
    while q % p == 0:
        q //= p
        k += 1
    if q == 1:
        return n * (2 ** k - 1) // p
    with localcontext() as ctx:
        ctx.prec = 80
        d = Decimal
        val = d(n) * ((d(n).ln() * d(2).ln() / d(p).ln()).exp() - 1) / p
        eps = d(10) ** (-60)
        lo, hi = int(val - eps), int(val + eps)
        assert lo == hi
        return lo


def packing_hybrid(n, p, limit, h=0):
    q = p - 1
    m = (n - 1 - h) // q

    def cost(k):
        return choose(n - k + 2, 3) + min(k - 1, n - 1 - h) // q * limit, -k

    end = min(n, (m + 1) * q)
    last = end // q
    lo, hi = 1, last
    while lo < hi:
        mid = (lo + hi) // 2
        if cost(mid * q)[0] > cost((mid + 1) * q)[0]:
            lo = mid + 1
        else:
            hi = mid
    return min(cost(lo * q), cost(n))


def cyclic_core(k, p=3, diagonal=False):
    n = p ** k
    shift = [q - q % p + (q + 1) % p for q in range(n)]
    swap = [q // p + (q % p) * p ** (k - 1) for q in range(n)]
    kill = [q - q % p for q in range(n)]
    rows = [shift, swap, kill]
    if diagonal and k >= 2:
        rows.append([q - q // p % p * p + (q % p) * p for q in range(n)])
    return rows


def distances(rows):
    n = len(rows[0])
    pairs = list(combinations(range(n), 2))
    rev = {p: [] for p in pairs}
    values = {}
    todo = deque()
    for p, q in pairs:
        for a in rows:
            if a[p] == a[q]:
                if (p, q) not in values:
                    values[p, q] = 1
                    todo.append((p, q))
            else:
                rev[tuple(sorted((a[p], a[q])))].append((p, q))
    while todo:
        p = todo.popleft()
        for q in rev[p]:
            if q not in values:
                values[q] = values[p] + 1
                todo.append(q)
    return values


def verify_cubic_envelopes():
    # 1. Exact Fibre-Frankl discrete max G_n(b) and 5/96 asymptotic cap.
    small_maxima = {2: 0, 3: 0, 4: 2, 5: 4, 6: 8, 7: 13}
    for n in range(2, 121):
        vals = {b: J(b, b) + J(b, n - b) for b in range(1, n // 2 + 1)}
        m = max(vals.values())
        if n <= 7:
            assert m == small_maxima[n]
        else:
            b_opt = ceil((3 * n - sqrt(n * n - 8 * n)) / 8)
            assert vals[b_opt] == m
        assert Fraction(m, n ** 3) <= Fraction(5, 96)

    # 2. Simple former-rank r >= 3 hybrid floors (18, 46, 93) and r=3 constant.
    expected_floors = {3: (18, 48, 47), 4: (46, 171, 165), 5: (93, 426, 422)}
    for r, (exp_n, exp_d, exp_crit) in expected_floors.items():
        first_n = next(n for n in range(r, 150)
                       if simple_bound(n, r, johnson(n, r))[0] > (n - 1) ** 2)
        assert first_n == exp_n
        cap = johnson(first_n, r)
        assert cap == exp_d
        crit = next(p for p in range(cap + 1) if simple_bound(first_n, r, p)[0] > (first_n - 1) ** 2)
        assert crit == exp_crit
    # At n=93, rank 5 also breaks below (93-1)^2 = 8464 with packing 423 (5-GDD construction).
    assert simple_bound(93, 5, 423)[0] > 92 ** 2
    r3_coeff = 1 / 12 - sqrt(6) / 108
    assert abs(r3_coeff - 0.060652872752) < 1e-11
    print(f"[PASS] Cubic envelopes: Fibre-Frankl <= 5/96, simple r=3,4,5 floors=(18,46,93), r3_coeff={r3_coeff:.12f}")


def verify_cyclic_entropy_and_packing():
    # 1. Exact rational certificate for p=3 entropy inequality.
    assert 3 ** 5 < 2 ** 8
    u0 = Fraction(415, 1000)
    assert u0 ** 8 > (u0 + Fraction(1, 6)) ** 13
    u1 = Fraction(650, 1000)
    assert u1 ** 8 > (u1 + (1 - u1) / 3) ** 13
    for x0, y0, b0 in P3_STRIPS:
        x, y, b = (Fraction(v, 1000) for v in (x0, y0, b0))
        assert y ** 8 > (y + b / 3) ** 13
        for t in (Fraction(1, 3), Fraction(1)):
            v = t * b
            assert ((x + v) * (v + (1 - b - x) / 2) ** 2) ** 13 < v ** 24

    # 2. Sharp polynomial state floors for p in {3, 5, 7, 11}.
    expected = {
        3: (21, (23, 517, 47), (29, 794, 22, 71)),
        5: (1173, (1177, 1385034, 4711), (1252, 1565500, 1204, 5153)),
        7: (38521, (38527, 1484336149, 231169), (39042, 1524200248, 38760, 235396)),
        11: (11902957, (11902961, 141680471045152, 119029612), (11914139, 141946685240245, 11909260, 119174017)),
    }
    for p, (exp_u, exp_pure, exp_hyb) in expected.items():
        z = p - 1
        lo, hi = p, ceil((p * z + 1) ** (log(p) / log(2))) + 3
        with localcontext() as ctx:
            ctx.prec = 75
            while lo < hi:
                mid = (lo + hi) // 2
                d = Decimal
                a = (d(mid).ln() * d(2).ln() / d(p).ln()).exp()
                test = d(mid) * (a - 1) - p * z * (mid - 1)
                assert abs(test) > d(10) ** (-55)
                if test > 0:
                    hi = mid
                else:
                    lo = mid + 1
        assert lo == exp_u
        n = lo
        pure = hybrid = None
        while hybrid is None:
            cap = min(packing(p, n), johnson(n, p))
            if pure is None and (n - 1) // z * cap > (n - 1) ** 2:
                pure = (n, (n - 1) // z * cap, cap)
            val, mk = packing_hybrid(n, p, cap)
            if val > (n - 1) ** 2:
                hybrid = (n, val, -mk, cap)
            n += 1
        assert pure == exp_pure and hybrid == exp_hyb

    # 3. Exhaustive subset packing on F_3^1, F_3^2, F_5^1 and sharpness DFAs.
    for p, m in ((3, 1), (3, 2), (5, 1)):
        pts = list(product(range(p), repeat=m))
        idx = {q: i for i, q in enumerate(pts)}
        lines = set()
        for a, v in product(pts, product((0, 1), repeat=m)):
            if any(v):
                lines.add(sum(1 << idx[tuple((x + j * y) % p for x, y in zip(a, v))]
                              for j in range(p)))
        assert len(lines) == packing(p, len(pts))
        for mask in range(1, 1 << len(pts)):
            assert sum(mask & ln == ln for ln in lines) <= packing(p, mask.bit_count())

    for prime in (3, 5):
        rec = audit(cyclic_core(2, prime, diagonal=True))
        assert rec["Lambda"] == packing(prime, prime ** 2)
        assert rec["local_group"]["order"] == prime

    # Vertical C_3 sharp packing controls on 2 * 3^k states (k=1,2).
    for k in (1, 2):
        size = 3 ** k
        base = cyclic_core(k, 3, diagonal=True)
        rows = [
            [(q + size) % (2 * size) for q in range(2 * size)],
            [q % size for q in range(2 * size)],
            list(base[0]) + list(range(size, 2 * size)),
        ]
        for a in base[:2]:
            rows.append([a[q % size] + q // size * size for q in range(2 * size)])
        for a in base[2:]:
            rows.append([a[q % size] for q in range(2 * size)])
        paths = orbit(frozenset(range(2 * size)), lambda x: (image(x, a) for a in rows))
        assert sum(len(s) == 3 for s in paths) == 2 * packing(3, size)

    # S_3 affine control attains AG(2,3) = 12 triples on 9 states.
    s3_rows = cyclic_core(2) + [
        [3 * (q // 3) + (q % 3 + q // 3) % 3 for q in range(9)],
        [3 * (q // 3) + (2 * q) % 3 for q in range(9)],
    ]
    s3_info = audit(s3_rows)
    assert s3_info["local_group"]["order"] == 6 and s3_info["Lambda"] == 12

    # Non-simple core head asymptotic coefficient and n <= 28 finite square bound.
    nonsimple_coeff = 1 / 80 - 2 * sqrt(2) / (3 * 80 ** 1.5)
    assert abs(nonsimple_coeff - 0.0111823843) < 1e-9
    for n in range(2, 29):
        c3_val = packing_hybrid(n, 3, min(packing(3, n), johnson(n, 3)))[0]
        r5_val = min(choose(n - j + 2, 3) + (j - 1) * n * (n - 1) // 80 for j in range(2, n + 1))
        assert max(c3_val, r5_val) <= (n - 1) ** 2
    print(f"[PASS] Cyclic entropy & packing: p=3..11 floors certified, non-simple coeff={nonsimple_coeff:.9f}, C3 threshold=29")


def verify_vertical_radical_and_returns():
    # 1. Radical monoid non-injectivity on core elements.
    rad4 = [[0, 0, 0, 3], [3, 1, 2, 0], [1, 2, 3, 1]]
    rad4_ext = rad4 + [[0, 3, 0, 3]]
    assert audit(rad4)["classification"] == "radical"
    assert audit(rad4_ext)["classification"] == "radical"
    assert compose(rad4_ext[0], rad4_ext[3]) == tuple(rad4_ext[0])
    assert compose(rad4_ext[3], rad4_ext[0]) == tuple(rad4_ext[3])
    assert rad4_ext[0][0] == rad4_ext[3][0] and rad4_ext[0][3] == rad4_ext[3][3]

    # 2. Radical pre-multiplication u_0 w in Syn(A) removes the O(n^{5/2}) suffix.
    radical_cases = {
        "rv26/radical": rad4,
        "vertical-noninjective": rad4_ext,
        "radical/lift-6": [[2, 3, 4, 5, 0, 1], [0, 1, 0, 0, 3, 2]],
        "radical/C3-lift-6": [[0, 0, 0, 0, 4, 5], [4, 1, 2, 3, 5, 0], [1, 2, 3, 4, 1, 1]],
        "radical/premultiply-7": [[1, 2, 0, 3, 4, 5, 6], [3, 4, 3, 5, 6, 0, 1],
                                  [0, 1, 0, 2, 2, 2, 2], [0, 0, 2, 3, 4, 5, 6]],
    }
    for name, rows in radical_cases.items():
        n = len(rows[0])
        info = audit(rows)
        assert info["sc"] and info["classification"] == "radical"
        sigma = info["monolith"]
        classes = sorted(set(sigma))
        idx = {q: i for i, q in enumerate(classes)}
        qrows = tuple(tuple(idx[sigma[row[q]]] for q in classes) for row in rows)
        u0 = reset(qrows)
        identity = tuple(range(n))
        u0_t = identity
        for ch in u0:
            u0_t = compose(u0_t, rows[ch])
        assert len({sigma[q] for q in u0_t}) == 1
        m = monoid(rows)
        rad = semigroup_radical(rows, m)
        nonreset = [x for x in rad if len(set(x)) > 1]
        assert nonreset
        for w_t in nonreset:
            assert all(w_t[p] == w_t[q] for p in range(n) for q in range(n) if sigma[p] == sigma[q])
            assert len(set(compose(u0_t, w_t))) == 1
        sizes = {c: sigma.count(c) for c in set(sigma)}
        min_c = min(sizes, key=lambda c: (sizes[c], c))
        qpaths = orbit(idx[sigma[u0_t[0]]], lambda ci: (qrows[i][ci] for i in range(len(rows))))
        r = qpaths[idx[min_c]]
        ur_t = u0_t
        for ch in r:
            ur_t = compose(ur_t, rows[ch])
        word_of = orbit(identity, lambda x: (compose(x, a) for a in rows))
        z = min((word_of[x] for x in m if compose(ur_t, x) in rad), key=len)
        prod = identity
        for ch in u0 + u0 + r + z:
            prod = compose(prod, rows[ch])
        assert len(set(prod)) == 1
        if name == "radical/premultiply-7":
            ad = compose(tuple(rows[2]), tuple(rows[3]))
            assert ad in rad and len(set(ad)) == 2 and len(set(compose(u0_t, ad))) == 1

    # 3. Balanced-cuts RV26 Ex. 6.5 (b=4, s=2): quasi-simple, bijective-return lift 29 < 49.
    b, s = 4, 2
    n = b * s
    within = list(range(n))
    within[:b] = cycle(b)
    swap = list(range(n))
    swap[0], swap[1] = 1, 0
    bal = [
        within, swap, [(q + b) % n for q in range(n)],
        [q // b * b + (q % b) if q // b >= 2 else (q + b) % (2 * b) for q in range(n)],
        [0 if q % b < b // 2 else 1 for q in range(n)],
    ]
    bal_info = audit(bal)
    assert bal_info["classification"] == "quasi-simple" and bal_info["algebra_dim"] == 37
    assert s * (s - 1) + (2 * s - 1) * (b - 1) ** 2 < (n - 1) ** 2
    print("[PASS] Vertical core & radical: u_0 w verified on 5 radical DFAs, balanced-cuts excluded")


def verify_open_problem_81():
    # 1. Rystsov h=1 simple reducible E_2 quadratic family: rt = m(m+1)/2 + 2.
    def rystsov_lift(m):
        n = m + 4
        swaps = [[i + 1 if q == i else i if q == i + 1 else q for q in range(n)]
                 for i in range(4, n - 1)]
        return [[1, 2, 3, 0] + list(range(4, n)),
                [1, 0, 3, 2] + list(range(4, n)),
                [0, 0, 4, 4, 1] + list(range(5, n))] + swaps

    for m in range(2, 9):
        rows = rystsov_lift(m)
        info = audit(rows)
        n = m + 4
        assert info["sc"] and info["E2"] and info["h"] == 1
        assert info["rt"] == m * (m + 1) // 2 + 2
        assert info["Lambda"] == comb(n, 2) - 2 and info["k_min"] == 1

    # 2. Dense Boolean-cube pointer sharpness: rt = d(d+1)/2 < d^2.
    for d in (2, 3, 4):
        n = 2 ** d
        rows = [[q ^ (1 << i) for q in range(n)] for i in range(d)]
        rows.append([q & ~1 for q in range(n)])
        for i in range(d - 1):
            hi, lo = 1 << (i + 1), 1 << i
            rows.append([q ^ ((hi | lo) if bool(q & hi) != bool(q & lo) else 0) for q in range(n)])
        info = audit(rows)
        assert info["E2"] and info["h"] == n - 1 - d and info["rt"] == d * (d + 1) // 2

    # 3. Complete reachability without all singleton core fibres (n=4).
    cr_rows = [[0, 3, 1, 2], [1, 1, 3, 2], [0, 0, 1, 3], [0, 2, 0, 0]]
    cr_info = audit(cr_rows)
    actual = orbit(frozenset(range(4)), lambda s: (image(s, a) for a in cr_rows))
    singles = sorted({q for ker in cr_info["core_kernels"] for q in range(4) if ker.count(ker[q]) == 1})
    assert cr_info["E2"] and cr_info["irreducible"] and len(actual) == 15 and singles == [1, 2, 3]
    print("[PASS] Open Problem 8.1: Rystsov h=1 quadratic (n=6..12), Boolean pointer (d=2..4), CR witness")


def conditioned_shitov(kappa):
    lo, hi = 4 * kappa / 3, 0.5
    while hi - lo > 1e-13 and hi >= lo:
        y = (lo + hi) / 2
        x = (y + 2 * kappa) / 2.5
        if 6 * y - 12 * y * y - 2.4 * x * x > 0:
            lo = y
        else:
            hi = y
    best = 1 / 216
    for y in (4 * kappa / 3, lo, hi, 0.5):
        x = (y + 2 * kappa) / 2.5
        if 0 <= x <= y <= 0.5:
            best = max(best, (-2 * x ** 3 - 4 * y ** 3 + 3 * y * y) / 24)
    return 7 / 48 + 2 * best


def verify_dense_e2_and_obstructions():
    # 1. Stationary extremal cut hit and avoidance bounds (length <= d) on Cerny & Kari.
    for rows in (cerny(4), cerny(6), KARI):
        info = audit(rows)
        n = info["n"]
        pi = nullspace([[sum(a[q] == p for a in rows) - len(rows) * int(q == p)
                         for q in range(n)] for p in range(n)])[0]
        cuts = {frozenset(i for i in range(n) if ker[i] == c)
                for ker in info["core_kernels"] for c in set(ker)}
        small = min(cuts, key=lambda c: sum(pi[q] for q in c))
        large = max(cuts, key=lambda c: sum(pi[q] for q in c))
        paths = orbit(frozenset(range(n)), lambda x: (image(x, a) for a in rows))
        assert min(len(w) for s, w in paths.items() if s <= large) <= info["d"]
        assert min(len(w) for s, w in paths.items() if not (s & small)) <= info["d"]

    # 2. Conditioned Shitov strict gain for fixed kappa > 0 and Cerny filtration barrier.
    sh0 = 7 / 48 + 15625 / 798768
    assert abs(conditioned_shitov(0.0) - sh0) < 1e-12
    for kappa in (0.01, 0.05, 0.10):
        assert conditioned_shitov(kappa) < sh0
    for n in range(3, 13):
        dists = distances(cerny(n))
        assert sorted(dists.values()) == list(range(1, comb(n, 2) + 1))
        for k in range(2, n + 1):
            assert comb(n, 2) - comb(k, 2) + 1 - comb(n - k + 2, 2) == (k - 2) * (n - k)

    # 3. Core obstruction survival vs elimination fixtures.
    irr_e2 = [
        ("cerny/5", cerny(5)),
        ("fold/3", adjacent(6) + [fold(3)["fold_row"]]),
        ("binary-image/3", list(direct(3)["rows"].values())),
        ("averaging/5", adjacent(5) + [unit(5, 4, 0)]),
        ("augmented-counter/3", counter(3)["explicit_original_rows"] + adjacent(7)),
        ("local-phase/004", [[0, 2, 3, 4, 1], [1, 0, 3, 2, 0]]),
        ("local-phase/005", [[0, 0, 2, 4, 3], [2, 0, 3, 4, 1]]),
        ("shortest-binary", [[2, 1, 1, 4, 3], [3, 0, 1, 1, 2]]),
        ("kari", KARI),
        ("antipodal/3", antipodal(3)),
        ("figure3/3", figure3(3)),
    ]
    for name, rows in irr_e2:
        info = audit(rows)
        assert info["E2"] and info["irreducible"], f"{name} failed irr-E2 check"

    # Selector-coded extension is quasi-simple; bijective sharp family is quasi-simple;
    # nonbijective odd-tail and Kari square are outside all residual classes.
    a2 = direct(2)["rows"]["a"]
    c2 = list(range(5))
    c2[0], c2[2] = 2, 0
    tern2 = [a2, c2, [0, 1, 0, 1, 0]]
    assert audit(tern2)["E2"] and audit(tern2)["irreducible"]
    sel2 = [[q * 3 + (i + 1) % 3 for q in range(5) for i in range(3)],
            [tern2[i][q] * 3 for q in range(5) for i in range(3)]]
    assert audit(sel2)["classification"] == "quasi-simple"
    assert audit(sharp_family(2, 2)[0])["classification"] == "quasi-simple"
    assert audit(nonbijective_boundary(3)[0])["classification"] == "other"
    kari_sq = [[q + (a[q // 6 ** i % 6] - q // 6 ** i % 6) * 6 ** i for q in range(36)]
               for i in range(2) for a in KARI]
    assert len(reset(kari_sq)) == 50
    assert abs(conditioned_shitov(0.01) - 0.1652385899) < 1e-8
    print("[PASS] Dense E2 & obstructions: Shitov conditioned gain + 15 obstruction witnesses verified")


def main():
    verify_cubic_envelopes()
    verify_cyclic_entropy_and_packing()
    verify_vertical_radical_and_returns()
    verify_open_problem_81()
    verify_dense_e2_and_obstructions()
    print("All RV26 structural reduction certificates passed.")


if __name__ == "__main__":
    main()
