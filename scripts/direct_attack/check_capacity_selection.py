"""Exact local controls for thinning, absorption and selection with labels."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb


def subsets(points, start=0):
    for size in range(start, len(points) + 1):
        yield from combinations(points, size)


def compose(left, right):
    return tuple(right[x] for x in left)


def check_thinning():
    # The law on b is uniform on two maps, including repeated choices.
    # Recompute the worst test expectation on the whole tree at each cut.
    states = tuple(range(3))
    maps = list(product(states, repeat=len(states)))
    trials = strict = positive = 0
    for a in maps:
        image = tuple(sorted(set(a)))
        for law in combinations_with_replacement(maps, 2):
            left = [compose(a, b) for b in law]
            current = Counter({a: 1})
            expectation = {test: 0 for test in subsets(image, 1)}
            for step in range(1, 5):
                following = Counter()
                for c, weight in current.items():
                    successors = [compose(m, c) for m in left]
                    for row in successors:
                        assert set(row) <= set(c) <= set(image)
                        following[row] += weight
                    for test in expectation:
                        # The counts are over distinct elements of X.
                        total = sum(c[b[x]] in test for b in law for x in image)
                        expectation[test] = max(expectation[test], total)
                        for size in range(1, len(test)+1):
                            for block in combinations(test, size):
                                hits = sum(set(block) <= set(row) for row in successors)
                                assert size * hits <= total
                                if not set(block) <= set(c):
                                    assert hits == 0
                                trials += 1
                current = following
                assert sum(current.values()) == 2**step
                for size in range(1, len(image)+1):
                    for num in range(1, 2*size):
                        bad = {block for test, bound in expectation.items() if bound <= num
                               for block in combinations(test, size)}
                        if not bad:
                            continue
                        remaining = sum(weight for c, weight in current.items()
                                        if any(set(b) <= set(c) for b in bad))
                        assert remaining * size**step <= len(bad) * num**step
                        if comb(len(image), size) * num**step < (2*size)**step:
                            strict += 1
                            assert remaining < 2**step
                            positive += remaining > 0
    assert 0 < positive < strict
    return trials, strict, positive


def check_absorption():
    total = triples = 0
    for n in range(2, 6):
        states = tuple(range(n))
        for colours in product(range(3), repeat=n):
            p = {i for i in states if colours[i] == 1}
            e = {i for i in states if colours[i] == 2}
            if not p or not e:
                continue
            for g in product(*(sorted(p) if i in p | e else states for i in states)):
                extra = {i for i in states if g[i] in e}
                assert not extra & (p | e)
                assert all(g[g[i]] in p for i in p | e | extra)
                total += 1
                triples += bool(extra)
    return total, triples


def check_switches():
    # The first point has image 0 on both branches. Number the other
    # images of branch one consecutively, with the protected point at 1.
    trials = changes = 0
    for h in range(1, 5):
        positions = tuple(range(1, h+2))
        tails = [set(t) for t in subsets(positions[1:])] + [{1}]
        for labels in product(range(4), repeat=h):
            for d in subsets((1, 2, 3), 1):
                if labels[0] not in d:
                    continue
                for other in permutations(positions, h):
                    if any(z in d and y == 1 for y, z in zip(other, labels, strict=True)):
                        continue
                    for hit in tails:
                        removed = sum(z for y, z in enumerate(labels, 1) if y in hit and y != 1)
                        first = sum(z for y, z in enumerate(labels, 1) if y in hit)
                        second = sum(z for y, z in zip(other, labels, strict=True) if y in hit)
                        trials += 1
                        if removed % 4 not in d:
                            if first % 4 in d:
                                assert hit == {1} and second % 4 not in d
                                changes += 1
                            assert first % 4 not in d or second % 4 not in d
    return trials, changes


def check_mergers():
    trials = 0
    for h in range(1, 5):
        for labels in product(range(4), repeat=h):
            for action in product(range(h), repeat=h):
                fibres = {x: [] for x in action}
                for x, z in zip(action, labels, strict=True):
                    fibres[x].append(z)
                reduced = [sum(f) % 4 for f in fibres.values()]
                for d in subsets((1, 2, 3), 1):
                    growth = sum(z in d for z in reduced) - sum(z in d for z in labels)
                    assert growth <= h - len(fibres)
                    trials += 1
    return trials


def check_thresholds():
    # Use signed fractions on the 1/128 grid. Test the rounding rule
    # whenever all distances avoid the closed tolerance interval.
    trials = 0
    for cut in range(16, 26):
        candidates = []
        for x in range(-192, 193):
            d = min(x % 128, (-x) % 128)
            if abs(d-cut) <= 1:
                continue
            rounded = 128 * ((x + 64) // 128) if d < cut else 128 * (x // 128) + 64
            candidates.append((x, rounded))
        for (x, rx), (y, ry) in combinations_with_replacement(candidates, 2):
            target = 128 * ((x + y + 64) // 128)
            if abs(x + y - target) <= 1:
                assert rx + ry == target
                trials += 1
    return trials


def check_potential():
    trials = 0
    for h in range(1, 5):
        for weights in product(range(7), repeat=h):
            # Units of 1/4. A whole fibre maps to a single point.
            heavy = sum(w >= 4 for w in weights)
            before = 4 * heavy + 2 * sum(w for w in weights if w < 4)
            after = 4 if sum(weights) >= 4 else 2 * sum(weights)
            assert before >= after
            if heavy >= 2 or (heavy == 0 and sum(weights) >= 4):
                assert before >= after + 4
            trials += 1
    return trials


def check_reference():
    trials = 0
    for n in range(2, 5):
        states = tuple(range(n))
        for image in subsets(states, 1):
            r = len(image)
            mass = F(n, r)
            for u in product(states, repeat=n):
                counts = Counter(u[i] for i in image)
                rank = len(set(u))
                discrepancy = sum(abs(mass * counts[y] - mass) for y in set(u))
                assert discrepancy == mass * (rank - r + 2*(r - len(counts)))
                trials += 1
    return trials


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    print(*check_thinning(), 'conditional tests, strict union bounds, positive residual cases')
    print(*check_absorption(), 'absorption maps, nonempty third layers')
    print(*check_switches(), 'labelled switches, uses of the second branch')
    print(check_mergers(), 'merger inequalities')
    print(check_thresholds(), 'signed threshold roundings')
    print(check_potential(), 'weighted potential comparisons')
    print(check_reference(), 'reference image comparisons')
