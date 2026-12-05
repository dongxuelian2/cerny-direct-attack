"""Reproducible verification for Stage 3 corank prefixes and uniform sub-Shitov bounds.

Prints concise verification summaries to stdout; writes zero intermediate files.
"""
from collections import deque
from fractions import Fraction
from itertools import combinations
from math import comb
from random import Random

from direct_attack.check_figure3_exact_rt import transitions as figure3
from direct_attack.direct_binary_image_obstruction import record as direct
from direct_attack.rv26_invariants import audit, compose


X0 = Fraction(25, 129)
Y0 = Fraction(125, 258)
BASE = Fraction(7, 48)
CAP = Fraction(15625, 798768)
BENCHMARK = BASE + CAP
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


def rystsov_lift(m):
    n = m + 4

    def swap(i, j):
        row = list(range(n))
        row[i], row[j] = j, i
        return row

    return [
        [1, 2, 3, 0] + list(range(4, n)),
        [1, 0, 3, 2] + list(range(4, n)),
        [0, 0, 4, 4, 1] + list(range(5, n)),
    ] + [swap(i, i + 1) for i in range(4, n - 1)]


def act(mask, links):
    out = 0
    while mask:
        bit = mask & -mask
        out |= links[bit.bit_length() - 1]
        mask ^= bit
    return out


def profile(rows):
    n = len(rows[0])
    full = (1 << n) - 1
    maps = [[1 << p for p in row] for row in rows]
    depths = {full: 0}
    queue = deque([full])
    values = [None] * n
    while queue:
        x = queue.popleft()
        depth = depths[x]
        corank = n - x.bit_count()
        for k in range(corank, -1, -1):
            if values[k] is not None:
                break
            values[k] = depth
        if corank == n - 1:
            break
        for links in maps:
            y = act(x, links)
            if y not in depths:
                depths[y] = depth + 1
                queue.append(y)
    return values


def word_row(n, rows, indices):
    result = tuple(range(n))
    for i in indices:
        result = compose(result, rows[i])
    return result


def kernel_excess(row):
    sizes = [row.count(v) for v in set(row)]
    r = len(row) - len(sizes)
    excess = sum(s - 2 for s in sizes if s >= 2)
    assert sizes.count(1) == len(row) - 2 * r + excess
    return excess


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


def verify_path_cerny_and_lifts():
    for n in range(3, 13):
        path = adjacent(n)
        vals = profile(path + [unit(n, 0, 1)])
        avg = profile(path + [unit(n, n - 1, 0)])
        assert vals == [0] + [k * (k + 3) // 2 - 1 for k in range(1, n)]
        assert avg == [0] + [comb(k + 1, 2) for k in range(1, n)]
        cc = profile(cerny(n))
        half = (n + 1) // 2
        assert cc[1:half + 1] == [3 * k - 2 for k in range(1, half + 1)]
        excess = [
            kernel_excess(word_row(n, cerny(n), [1] + [0, 0, 1] * (k - 1)))
            for k in range(1, half + 1)
        ]
        assert excess == [0] * (n // 2) + ([1] if n % 2 else [])
        for k in range(1, half + 1):
            assert n - len(set(word_row(n, cerny(n), [1] + [0, 0, 1] * (k - 1)))) == k

    for m in range(2, 11):
        n = m + 4
        rows = rystsov_lift(m)
        vals = profile(rows)
        assert vals == [0, 1, 1] + [2 + comb(k - 2, 2) for k in range(3, n)]
        rotate = tuple(range(4)) + tuple(range(5, n)) + (4,)
        cyc_rows = [*rows[:3], rotate]
        cyc_vals = profile(cyc_rows)
        assert all(cyc_vals[k] <= 2 * k - 5 for k in range(4, n))
        if n <= 9:
            cyc = audit(cyc_rows)
            assert cyc["E2"] and cyc["k_min"] == 1
            assert (cyc["h"], cyc["Lambda"]) == (1, comb(n, 2) - 2)

    for rows in (adjacent(7) + [unit(7, 0, 1)], adjacent(7) + [unit(7, 6, 0)], rystsov_lift(5)):
        info = audit(rows)
        n = info["n"]
        assert info["E2"] and info["k_min"] == 1
        assert (info["h"], info["Lambda"]) == ((1, comb(n, 2) - 2) if n == 9 else (0, comb(n, 2)))

    print("[PASS] Exact profiles & h=1 lifts: path/avg/Cerny (n=3..12), Rystsov & 4-letter cyclic lift (n=6..14)")


def circular_sweep(n, source, target):
    rows = [cycle(n), unit(n, source, target)]
    state = (1 << n) - 1
    maps = [[1 << p for p in a] for a in rows]
    word = []
    for i in range(n):
        if (state >> source) & 1 and (state >> target) & 1:
            state = act(state, maps[1])
            word.append(1)
        if i + 1 < n:
            state = act(state, maps[0])
            word.append(0)
    k = n - state.bit_count()
    assert k >= (n + 1) // 2 and len(word) == n - 1 + k
    return len(word), k


def verify_small_alphabet_sweeps():
    sweep_count = 0
    for n in range(2, 41):
        for d in range(1, n):
            circular_sweep(n, 0, d)
            sweep_count += 1
    assert sweep_count == 780

    rng = Random(20261205)
    observed_max_half = {}
    qualifying_total = 0
    for n in (5, 6, 7, 8, 10, 12):
        best_half = 0
        for _ in range(96):
            pi = list(range(n))
            rng.shuffle(pi)
            p, q = rng.sample(range(n), 2)
            pi[p] = pi[q]
            if len(set(pi)) != n - 1:
                continue
            v = profile([cycle(n), pi])
            if v[-1] is not None:
                qualifying_total += 1
                half_ceil = (n + 1) // 2
                assert all(v[k] <= k * k for k in range(half_ceil + 1))
                best_half = max(best_half, v[n // 2])
        observed_max_half[n] = best_half
    assert qualifying_total == 566
    assert observed_max_half == {5: 4, 6: 8, 7: 8, 8: 12, 10: 12, 12: 20}

    kari_vals = profile(KARI)
    assert kari_vals == [0, 1, 4, 9, 17, 25]

    expected_dzyga_half = {3: 5, 4: 7, 5: 7, 6: 9}
    for p in (3, 4, 5, 6):
        rows = figure3(p)
        val = profile(rows)
        assert val[3 * p // 2] == expected_dzyga_half[p]
        assert val[2 * p - 2] == 2 * p - 1 and val[2 * p - 1] == 4 * p
        dd = distances(rows)
        assert min(dd[0, q] for q in range(1, 3 * p)) == 4 * p

    for p in range(3, 9):
        rows = list(direct(p)["rows"].values())
        val = profile(rows)
        assert val[p + 1] == 1

    print(
        "[PASS] Bounded-alphabet sweeps: 780 circular sweeps, "
        f"{qualifying_total} defect-1 controls, Kari (17,25), Dzyga (p=3..6), double-cycle (p=3..8)"
    )


def critical(kappa):
    if kappa <= X0 / 4:
        return 2 * X0 * kappa
    if kappa <= X0:
        return (X0 / 2 + 2 * kappa) ** 2 / 2
    return None


def tail_saving(gamma, s):
    if gamma >= Fraction(1, 4):
        assert s * s == gamma
        x = 1 - s
    else:
        x = Fraction(1, 2)
    tail_cost = (1 - x) ** 3 / 6 - Fraction(1, 48) + gamma * x / 2
    return BASE - tail_cost


def verify_exact_lp_and_frontier():
    assert BENCHMARK == Fraction(8257, 49923)
    assert (-2 * X0 ** 3 - 4 * Y0 ** 3 + 3 * Y0 ** 2) / 12 == CAP
    assert 2 * X0 < 1 and 2 * Y0 < 1
    assert Y0 / Fraction(2) - X0 / Fraction(4) == X0
    eta = Y0 * (Fraction(1, 2) - Y0)
    assert 0 < eta < X0 * X0
    lower, upper = Fraction(5, 29), Fraction(1, 5)
    assert (5 * lower / 2) * (Fraction(1, 2) - 5 * lower / 2) == lower ** 2
    assert 5 * upper / 2 == Fraction(1, 2)

    # Case 1 capped integral: alpha = y^2 / 2 crosses CAP near 0.090228160707965.
    lo, hi = Fraction(0), Fraction(1, 2)
    for _ in range(100):
        mid = (lo + hi) / 2
        if mid * mid * (1 - Fraction(4, 3) * mid) / 4 < CAP:
            lo = mid
        else:
            hi = mid
    alpha_lo, alpha_hi = lo * lo / 2, hi * hi / 2
    assert Fraction(90228160707965, 10 ** 15) < alpha_lo < alpha_hi < Fraction(90228160707966, 10 ** 15)

    expected_crit = {
        Fraction(1, 100): Fraction(1, 258),
        X0 / 4: Fraction(625, 33282),
        Fraction(1, 10): Fraction(146689, 3328200),
        X0: Fraction(15625, 133128),
        Fraction(1, 5): None,
        Fraction(1, 2): None,
    }
    for kappa, expected in expected_crit.items():
        actual = critical(kappa)
        assert actual == expected
        if actual is not None:
            y = X0 if kappa <= X0 / 4 else X0 / 2 + 2 * kappa
            assert actual == 2 * (kappa * X0 if kappa <= X0 / 4 else y * y / 4)
            assert kappa * kappa / 2 < actual

    for s in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(9, 10), Fraction(99, 100), Fraction(1)):
        gamma = s * s
        expected = (1 - s) ** 2 * (1 + 2 * s) / 6 if s >= Fraction(1, 2) else BASE - gamma / 4
        assert tail_saving(gamma, s) == expected

    delta_lo = Fraction(344406807262840, 10 ** 15)
    delta_hi = Fraction(344406807262842, 10 ** 15)
    assert delta_lo / 2 - delta_lo ** 3 / 6 < BENCHMARK < delta_hi / 2 - delta_hi ** 3 / 6
    pure_floor = 2 * BENCHMARK
    assert Fraction(330789415700178, 10 ** 15) < pure_floor < Fraction(330789415700179, 10 ** 15)

    print("[PASS] Exact LP & rank-2 frontier: S=8257/49923, 3-branch threshold, Delta_Sh, delta_*>=0.344407")


def verify_uniform_sub_shitov():
    eps = Fraction(3, 50)
    target = Fraction(1643, 10000)

    # Branch 4.1 (D >= 0.06 n).
    def x_of(y):
        return Fraction(2, 5) * (y + 2 * eps)

    def dg(y):
        return 6 * y - 12 * y * y - Fraction(12, 5) * x_of(y) ** 2

    lo, hi = 4 * eps / 3, Fraction(1, 2)
    assert dg(lo) > 0 and dg(hi) < 0
    for _ in range(25):
        mid = (lo + hi) / 2
        if dg(mid) > 0:
            lo = mid
        else:
            hi = mid
    assert Fraction(4761164343357, 10 ** 13) <= lo < hi <= Fraction(4761164468527, 10 ** 13)
    large_upper = BASE + (-2 * x_of(lo) ** 3 - 4 * lo ** 3 + 3 * hi ** 2) / 12
    assert large_upper < Fraction(164269055, 10 ** 9) < target
    assert BASE + Fraction(1, 108) < target

    # Branch 4.2 (D < 0.06 n): exact 260-bin rational lower Riemann certificate.
    def save(t):
        return t * t / 2 - eps * t * (1 - t) / (1 - 2 * t)

    def dsave(t):
        return t - (eps / 2) * (1 + 1 / (1 - 2 * t) ** 2)

    assert dsave(Fraction(15, 100)) > 0
    small_gain = sum(min(save(Fraction(i, 1000)), save(Fraction(i + 1, 1000))) / 1000
                     for i in range(150, 410))
    scaled = 1_000_000 * small_gain
    small_low = Fraction(scaled.numerator // scaled.denominator, 1_000_000)
    assert small_low == Fraction(61, 25000)
    small_upper = Fraction(1, 6) - small_low
    assert small_upper == Fraction(12317, 75000)
    assert small_upper < target

    # Finite degree-transport inequality on four control automata.
    for _, rows in (("Cerny-11", cerny(11)), ("Kari", KARI), ("Rystsov-11", rystsov_lift(7)), ("Dzyga-12", figure3(4))):
        n = len(rows[0])
        ds = distances(rows)
        pr = profile(rows)
        short = max(k for k, length in enumerate(pr) if length <= n - 1)
        edges = {t: [sum(d <= t and q in pair for pair, d in ds.items()) for q in range(n)]
                 for t in range(max(ds.values()) + n)}
        for t in range(max(ds.values()) + 1):
            assert max(edges[t]) <= min(edges[t + n - 1]) + short

    print(
        "[PASS] Uniform sub-Shitov certificate: "
        f"large<={float(large_upper):.9f}, small<={float(small_upper):.9f}, 4 degree controls"
    )


def verify_fibre_excess_identity():
    for rows in (cerny(8), rystsov_lift(5), KARI, figure3(4)):
        n = len(rows[0])
        checked = 0
        frontier = {tuple(range(n))}
        seen = set(frontier)
        for _ in range(4):
            next_frontier = set()
            for x in frontier:
                for row in rows:
                    y = compose(x, row)
                    if y not in seen:
                        seen.add(y)
                        next_frontier.add(y)
                        kernel_excess(y)
                        checked += 1
            frontier = next_frontier
        assert checked > 0
    print("[PASS] Fibre-excess identity: |A| = n - 2r + Delta(u) verified on bounded word prefixes")


def main():
    verify_path_cerny_and_lifts()
    verify_small_alphabet_sweeps()
    verify_exact_lp_and_frontier()
    verify_uniform_sub_shitov()
    verify_fibre_excess_identity()
    print("All Stage 3 E2 corank-prefix checks passed.")


if __name__ == "__main__":
    main()
