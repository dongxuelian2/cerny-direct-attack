"""Check the finite deletion and routing bounds using actual prefix costs."""

from collections import Counter, deque
from itertools import combinations, permutations, product


def representatives(q):
    """Unordered distinct letters, up to simultaneous state relabelling."""
    done = set()
    for letters in combinations(product(q, repeat=len(q)), 2):
        if letters in done:
            continue
        for perm in permutations(q):
            done.add(tuple(sorted(tuple(perm[a[perm.index(z)]] for z in q)
                                  for a in letters)))
        yield letters


def distances(q, letters):
    """Breadth-first distances in the monoid, in nondecreasing order."""
    seen = {q: 0}
    queue = deque([q])
    while queue:
        w = queue.popleft()
        for a in letters:
            t = tuple(a[k] for k in w)
            if t not in seen:
                seen[t] = seen[w] + 1
                queue.append(t)
    return seen


def step_cost(q, subsets, words, mu, v, p):
    """Maximize over configurations the cheaper of merging and switching."""
    cost = 0
    for x in q:
        for a in subsets:
            if x in a:
                continue
            m = min(mu[i, j] for i, j in combinations(a | {x}, 2))
            if m <= cost:
                continue
            found = set()
            for w, t in words.items():
                if t + words[v] >= m:
                    break
                root = v[w[x]]
                hit = any(v[w[i]] == p for i in a)
                if (root, not hit) in found:
                    m = t + words[v]
                    break
                found.add((root, hit))
            cost = max(cost, m)
    assert 0 < cost <= 2 * len(q) + words[v]
    return cost


def check(n):
    q = tuple(range(n))
    subsets = [frozenset(s) for h in range(1, n + 1) for s in combinations(q, h)]
    counts = Counter()
    for letters in representatives(q):
        words = distances(q, letters)
        if any((p,) * n not in words for p in q):
            continue
        counts['automata'] += 1
        delta = max(next(t for w, t in words.items() if w[i] == j)
                    for i, j in product(q, repeat=2))
        mu = {(i, j): next(t for w, t in words.items() if w[i] == w[j])
              for i, j in product(q, repeat=2)}
        for v, length in words.items():
            outs = set(v)
            if len(outs) == 1:
                continue
            for p in outs:
                d = min(mu[p, z] for z in outs - {p})
                route = max(next(t for w, t in words.items()
                                 if v[w[x]] != p and mu[p, v[w[x]]] == d) for x in q)
                cost = step_cost(q, subsets, words, mu, v, p)

                # Test every starting subset, even if no word has that image.
                for a in subsets:
                    avoid = next(t for w, t in words.items() if all(v[w[i]] != p for i in a))
                    if avoid <= route:
                        continue
                    for h in range(1, 2 + (avoid - 1 - route) // cost):
                        bound = d + (h - 1) * cost + route + length
                        for x in q:
                            assert sum(i != x and mu[x, i] <= bound for i in a) >= h
                            counts[f'degree_{h}'] += 1

                # Check existence directly by scanning all realizable maps.
                for y in q:
                    for f in subsets:
                        if y in f:
                            continue
                        b = max(mu[i, j] for i in f for j in f)
                        if delta + b >= d:
                            continue
                        j = 1 + (d - 1 - delta - b) // cost
                        for x in q:
                            for a in subsets:
                                if x in a or len(a) > j:
                                    continue
                                assert any(w[x] == y and all(w[i] not in f for i in a)
                                           and t <= len(a) * cost + delta for w, t in words.items())
                                counts[f'routing_{len(a)}'] += 1
    return counts


if __name__ == '__main__':
    for size, expected in [
        (2, dict(automata=2, degree_1=4)),
        (3, dict(automata=21, degree_1=2310, degree_2=36, routing_1=1728)),
        (4, dict(automata=395, degree_1=717016, degree_2=17264, routing_1=860064)),
    ]:
        totals = check(size)
        print(f'n={size}, {dict(totals)}', flush=True)
        assert totals == expected
