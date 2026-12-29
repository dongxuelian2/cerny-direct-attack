"""Search directly for a common path with disjoint inverse sets."""

from collections import Counter
from itertools import combinations, product
from math import inf

from .check_neighbour_deletion import distances, representatives


def switch_limit(q, words, p, h):
    """Least step allowance for sets of one to h-1 companions, with v empty."""
    worst = 0
    for x in q:
        for k in range(1, h):
            for s in combinations(set(q) - {x}, k):
                seen = set()
                for w, length in words.items():
                    root = w[x]
                    hit = any(w[u] == p for u in s)
                    if len({root} | {w[u] for u in s}) <= k or (root, not hit) in seen:
                        worst = max(worst, length)
                        break
                    seen.add((root, hit))
                else:
                    return inf
    return worst


def find_path(q, x, p, y, h, limit, words, protected, return_times):
    m = 2 * h - 1
    steps = [w for w, t in words.items() if t <= limit]
    seen = set()

    # Search all step maps, with or without a checkpoint. Keep even the
    # positions that the proof discards. No prefix switch is enforced.
    def search(i, w, marks, tests):
        if len(tests) == h:
            assert all(a.isdisjoint(b) for a, b in combinations(tests, 2))
            return True
        key = (i, w, marks, len(tests))
        if i == m or key in seen:
            return False
        seen.add(key)
        remaining = (m - i - 1) * limit
        for t in steps:
            v = tuple(t[z] for z in w)
            occupied = frozenset(t[z] for z in marks)
            if p in occupied or return_times[v[x]] > remaining:
                continue
            test = {b for b in q if v[b] == p}
            if protected:
                assert any(cost <= remaining and r[v[x]] == y and r[p] == p and
                           {b for b in q if r[v[b]] == p} == test for r, cost in words.items())
            if search(i + 1, v, occupied | {p}, tests + [test]):
                return True
        return any(search(i + 1, tuple(t[z] for z in w),
                          frozenset(t[z] for z in marks), tests) for t in steps)

    return search(0, q, frozenset(), [])


def check(n):
    q = tuple(range(n))
    counts = Counter()
    for letters in representatives(q):
        words = distances(q, letters)
        delta = max(next((t for w, t in words.items() if w[x] == y), inf)
                    for x, y in product(q, repeat=2))
        if delta == inf:
            continue
        for p in q:
            d = next((t for w, t in words.items() if w.count(w[p]) > 1), inf)
            for h in range(2, n):
                limit = max(delta, switch_limit(q, words, p, h))
                if limit == inf:
                    continue
                protected = d > (2 * h - 2) * limit
                for y in set(q) - {p}:
                    returns = [next((t for w, t in words.items() if w[b] == y and w[p] == p), inf)
                               for b in q]
                    for x in q:
                        assert find_path(q, x, p, y, h, limit, words, protected, returns)
                        counts[h, protected] += 1
    return counts


if __name__ == '__main__':
    for size, expected in [
        (3, {(2, False): 414, (2, True): 36}),
        (4, {(2, False): 20436, (2, True): 552, (3, False): 20436, (3, True): 384}),
    ]:
        totals = check(size)
        print(f'n={size}, {dict(totals)}', flush=True)
        assert totals == expected
