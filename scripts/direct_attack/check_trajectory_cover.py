"""Check the three counts in the equal-block trajectory argument."""

from itertools import product


def compare_counts(n, blocks):
    states = set(range(n))
    actual = states
    events = []
    for b, t in enumerate(blocks):
        actual = {t[q] for q in actual}
        events.extend((b, q) for q in states - actual)

    # Trajectories starting inside an actual image stay inside later ones.
    # The other starts give every possible nonempty cover of events by one path.
    paths = []
    for start, q in events:
        path = {(start, q)}
        for b in range(start + 1, len(blocks)):
            q = blocks[b][q]
            path.add((b, q))
        paths.append(path)

    # Enumerate all unions of paths, retaining their minimum costs.
    costs = {frozenset(): 0}
    for path in paths:
        for covered, cost in list(costs.items()):
            union = covered | path
            costs[union] = min(costs.get(union, len(events) + 1), cost + 1)

    # A family is admissible exactly when each path meets it at most once.
    subsets = [{e for i, e in enumerate(events) if mask >> i & 1}
               for mask in range(1 << len(events))]
    families = [s for s in subsets if all(len(s & path) <= 1 for path in paths)]
    for targets in subsets:
        cover = min(cost for s, cost in costs.items() if targets <= s)
        packing = max(len(s) for s in families if s <= targets)
        current = states
        additions = 0
        for b, t in enumerate(blocks):
            current = {t[q] for q in current}
            required = {q for i, q in targets if i == b}
            additions += len(required - current)
            current |= required
        assert cover == additions == packing, (blocks, targets, cover, additions, packing)
    return len(subsets)


if __name__ == '__main__':
    for n, m, expected in ((2, 4, 2736), (3, 3, 398520)):
        maps = list(product(range(n), repeat=n))
        cases = sum(compare_counts(n, blocks) for blocks in product(maps, repeat=m))
        assert cases == expected
        print(f'n={n}, blocks={m}, cases={cases}, all three counts agree')
