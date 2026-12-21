"""Exact finite checks of coloured alignment and half-integral selection."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


def marked_alignments():
    """Check the final replacement of the residual classes in an alignment."""
    checked = changed = cross = 0
    for n in range(1, 6):
        points = tuple(range(n))
        rows = list(product(range(3), repeat=n))
        for x in rows:
            # Permuting the initial positions can always put the first row in order.
            if tuple(sorted(x)) != x:
                continue
            for y in rows:
                if sorted(y) != list(x) or x == y:
                    continue
                diff = [i for i in points if x[i] != y[i]]
                for size in range(1, len(diff)+1):
                    for marks in combinations(diff, size):
                        v = tuple(b if i in marks else a
                                  for i, (a, b) in enumerate(zip(x, y, strict=True)))
                        if sorted(v) != list(x):
                            continue
                        assert sum(a != b for a, b in zip(x, v, strict=True)) == size
                        if y == v:
                            continue
                        for labels in product(range(3), repeat=n):
                            # 0 denotes outside P, 1 and 2 denote two output slots.
                            def hits(row):
                                return [(i, labels[i]) for i in points if labels[i] and row[i]]

                            first, second = hits(x), hits(y)
                            if any(len({z for _, z in h}) != len(h) for h in (first, second)):
                                continue
                            both = first+second
                            if any(i in marks and j != i and z == t
                                   for i, z in both for j, t in both):
                                continue

                            def residual(row):
                                return Counter((z, row[i]) for i, z in hits(row) if i not in marks)

                            if residual(x) != residual(y):
                                continue
                            assert Counter((z, y[i]) for i, z in second) == \
                                Counter((z, v[i]) for i, z in hits(v))
                            assert len({z for _, z in first+hits(v)}) == len(set(first+hits(v)))
                            checked += 1
                            changed += y != v and bool(residual(y))
                            cross += any(i != j and z == t for i, z in first for j, t in second)
    assert 0 < cross <= changed <= checked
    return checked, changed, cross


def roundings():
    # All weights use half-units. Quotient only by permutation of positions.
    checked = covered = 0
    for n in range(1, 9):
        for x in product(range(3), repeat=n):
            if tuple(sorted(x)) != x:
                continue
            for y in product(range(3), repeat=n):
                if list(x) != sorted(y) or y == x:
                    continue
                pairs = list(zip(x, y, strict=True))
                a, b, c = (sum(set(pair) == {i, j} for pair in pairs)
                           for i, j in [(0, 2), (1, 2), (0, 1)])
                for sign, rule in [(1, (0, 1, 1, 1, 2)), (-1, (0, 0, 1, 2, 2))]:
                    z = [rule[u+v] for u, v in pairs]
                    assert 2*(sum(z)-sum(x)) == sign*(c-b)
                    assert 2*(z.count(2)-x.count(2)) == -a-sign*b
                    for i, (p, q) in enumerate(pairs):
                        if min(p, q) >= 2:
                            assert z[i] == 2
                            covered += 1
                        for j in range(i):
                            if min(p+x[j], q+y[j]) >= 2:
                                assert z[i]+z[j] >= 2
                                covered += 1
                    checked += 1
    return checked, covered


def potential(root):
    """Integrate the decreasing slope exactly at N=root^3."""
    n = root**3
    radius = F(1, 128*root**2)
    kept = [(F(1, 4), F(1, 2))]
    for j in range(1, root+1):
        for ell in range(3*j+1):
            d = F(ell-j, 2*j)
            kept = [(l, r) for a, b in kept for l, r in
                    [(a, min(b, d-radius)), (max(a, d+radius), b)] if l < r]
    length = sum(b-a for a, b in kept)
    assert length >= F(3, 16)
    speed = length / (3*n)
    potential = [F(0)]
    for k in range(1, 3*n+1):
        remaining = speed
        value = potential[-1]
        while remaining:
            a, b = kept.pop()
            drop = min(b-a, remaining)
            value += (b-drop/2)*drop/speed
            if drop < b-a:
                kept.append((a, b-drop))
            remaining -= drop
        potential.append(value)
    assert not kept
    return potential


def cost():
    checked = up = down = 0
    for root in (1, 2, 3):
        n = root**3
        f = potential(root)
        # K ones, J half-units. Some triples are counted for several J,
        # so only use the maximum J allowed at each K.
        for k in range(3*n//2+1):
            j = 3*n-2*k
            for a in range(2*k+1):
                for b in range(min(2*k-a, 2*j)+1):
                    if (a+b) % 2:
                        continue
                    for c in range(b % 2, 2*j-b+1, 2):
                        m = a+b+c
                        if not m:
                            continue
                        gains = [f[k]-f[k-(a+sign*b)//2]-F(sign*(c-b), 4)
                                 for sign in (-1, 1)]
                        target = F(m, 2000*root**2)
                        assert max(gains) >= target
                        checked += 1
                        up += gains[0] < target
                        down += gains[1] < target
    assert up and down
    return checked, up, down


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    print(*marked_alignments(), 'residual replacements, nonempty readings, cross coincidences')
    print(*roundings(), 'roundings, singleton and pair inequalities')
    print(*cost(), 'cost bounds, first rounding needed, second rounding needed')
