"""Exact examples for mass transport, record adjustment and cycle elimination."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def dot(x, c):
    return sum(a*b for a, b in zip(x, c, strict=True))


def check_parts():
    # The equations from (1,1,0) and (1,1,1) allow a segment of solutions.
    # The third coordinate vanishes throughout the segment.
    trials = 0
    eps = F(1, 10**60)
    for t, size, a, b in product([0, F(1, 3), 1], [1, 3, 17, 97],
                                 range(1, 4), range(1, 4)):
        x = (t+a*eps, 1-t+b*eps, eps)
        y = max(F(0), min(F(1), (1+x[0]-x[1])/2))
        star = (y, 1-y, 0)
        error = (a+b+size)*eps
        for r in range(size+1):
            c = (1, 1, r)
            assert abs(dot(x, c)-1) <= error
            assert dot(star, c) == 1
            delta = tuple(u-v for u, v in zip(star, x))
            assert dot(tuple(map(abs, delta)), c) <= 3*error
            for p in product(*(range(j+1) for j in c)):
                assert abs(dot(delta, p)) <= 3*error
                trials += 1
    # A signed residual alone can miss a change on a single coordinate.
    assert dot((1, -1), (1, 1)) == 0 and dot((1, -1), (1, 0)) == 1
    return trials


def check_records(h, bulk):
    # Three rows are indicators of consecutive blocks of sizes h,h,bulk+2.
    # H consists of the first two blocks. Two singletons visit H at the
    # second cut and the bulk reaches H together at the third cut.
    n = 2*h+bulk+2
    first = [q % h for q in range(2*h)]+[h, h+1]+[2*h]*bulk
    second = list(range(n))
    second[h], second[h+1], second[2*h] = 0, 0, 1
    positions = list(range(n))
    unseen = set(positions)
    records = []
    for step in (list(range(n)), first, second):
        positions = [step[q] for q in positions]
        records = [(step[q], p) for q, p in records]
        groups = {}
        for q in sorted(unseen):
            dest = positions[q]
            if dest < 2*h:
                groups.setdefault(dest, [0, 0, 0])[min(q//h, 2)] += 1
                unseen.remove(q)
        records.extend(groups.items())
    assert not unseen and len(records) == 2*h+3
    eps = F(1, 10**60)
    beta, star = (F(1, 2)+eps, F(1, 2)-eps, eps), (F(1, 2), F(1, 2), 0)
    D, e = 2*eps, bulk*eps
    corrected = [F(0)]*n
    clipped = 0
    for q, p in records:
        old, new = dot(beta, p), dot(star, p)
        clipped += abs(new-old) > D
        corrected[q] += old if abs(new-old) > D else new
    assert clipped == 1
    # Independent uniform rotations on the three blocks give the cone
    # average. All final positions belong to the first block.
    average = sum(corrected[:h])/h
    beta_new = (average, 0, 0)
    for target in range(h):
        tail = count_sum = max_records = 0
        expectation = F(0)
        for rotation in range(h):
            dest = (target-rotation) % h
            read = [p for q, p in records if q == dest]
            counts = tuple(sum(p[i] for p in read) for i in range(3))
            direct = [0]*3
            for j, pos in enumerate(positions):
                if pos == dest:
                    direct[min(j//h, 2)] += 1
            assert counts == tuple(direct)
            max_records = max(max_records, len(read))
            assert abs(dot(beta, counts)-1) <= e
            if sum(counts) <= 4:
                assert corrected[dest] == dot(star, counts) == 1
            else:
                tail += 1
            count_sum += sum(counts)
            expectation += corrected[dest]/h
        assert tail == 1 and max_records == 4 and count_sum == n
        assert expectation == dot(beta_new, (1, 0, 0))
        assert abs(expectation-1) == e/h
        assert abs(expectation-1) <= (e+max_records*D)*tail/h
        assert F(tail, h) <= F(count_sum, 4*h)
    return h*h


def check_exponents():
    # Divide the exponents by p_0 and upper bound nu/p_0 by one.
    totals = 0
    for k in range(1, 65):
        B = 100*(k+1)
        b, theta = B**(k+5), B
        assert theta+F(1, 20) < F(b, 2)
        assert 2*k < F(theta, 4)
        assert k+1 < F(theta, 4)-F(theta, 5)
        assert theta+F(1, 20)-F(b, 2)+1-F(theta, 5) < -F(b, 3)
        for j in range(k+2):
            a = F(b, 4*B**(k+2-j))
            s = B*a
            assert 2*k*a < F(b, 3)
            assert theta+F(1, 20)+1+2*k*a < s/2
            assert theta < s/2
            totals += 1
    return totals


def check_pivots(main, extra, counts):
    # Rows of counts specify references. Compute the lifted map on
    # coordinate columns and compare with rotations on the entire tail.
    periods = main+extra
    k = len(main)
    h, n = sum(main), sum(periods)
    cycles = [range(sum(periods[:i]), sum(periods[:i+1]))
              for i in range(len(periods))]
    labels = (0, 0, 1)[:k]
    d = max(labels)+1

    def unit(i):
        return tuple(int(i == j) for j in range(n+d))

    def rotate(v, t):
        return tuple(v[c[(j+t) % len(c)]] for c in cycles
                     for j in range(len(c)))+v[n:]

    def shift_sum(a, c, b):
        out = [0]*(n+d)
        for j, q in enumerate(c):
            if a[q]:
                for i, y in enumerate(rotate(b, len(c)-j)):
                    out[i] += a[q]*y
        return tuple(out)

    def refs(dirty=False):
        result = []
        for i, row in enumerate(counts):
            ref = list(unit(n+labels[i]))
            for c, size in zip(cycles, row):
                for t in range(size):
                    ref[c[(t+i) % len(c)]] = 1
            ref[h] = int(dirty and i == 0)
            result.append(tuple(ref))
        return result

    def act(b, pivots):
        for c, a in zip(cycles, pivots):
            x, y = shift_sum(a, c, b), shift_sum(b, c, a)
            b = tuple(u-v for u, v in zip(x, y, strict=True))
        return b

    def choose(references):
        pivots = []
        for c in cycles[:k]:
            images = [act(v, pivots) for v in references]
            a = next((v for v in images if sum(v[i] for i in c)), None)
            if a is None:
                break
            pivots.append(a)
        return pivots

    pivots = choose(refs())
    assert len(pivots) == k
    if k > 1:
        assert len(choose([refs()[0]]*k)) == 1
    delta = norm = 1
    for c, a in zip(cycles, pivots):
        delta *= sum(a[i] for i in c)
        norm *= sum(abs(a[i]) for i in c)
        assert not any(a[h:n])
    assert delta and abs(delta) <= norm
    columns = [act(unit(i), pivots) for i in range(n+d)]
    for i, v in enumerate(columns):
        assert not any(v[:h])
        if i < h:
            assert not any(v[h:n])
        elif i < n:
            b = unit(i)
            for c, a in zip(cycles, pivots):
                b = shift_sum(a, c, b)
            assert b == v and sum(v) == delta
            assert sum(map(abs, v)) <= norm
        else:
            assert v == tuple(x*delta for x in unit(i))
    for b in refs()+refs(True):
        assert act(b, pivots) == tuple(dot(b, row) for row in zip(*columns))
    # One routing to the main cycles makes the second application zero
    # on state coordinates. The two factors scale every label by delta^2.
    for i, v in enumerate(columns):
        t = act(tuple(v[j % h] for j in range(n))+v[n:], pivots)
        assert not any(t[:n])
        if i >= n:
            assert t[i] == delta**2
    # A reference with one tail hit can create a main-to-tail entry.
    bad = choose(refs(True))
    assert any(any(act(unit(i), bad)[h:n]) for i in range(h))
    return len(columns)


def check_packets(n, steps):
    # Split off a geometric parcel at a heaviest source. Route this
    # source to j with probability z[j]/B and move all other inputs
    # by the same deterministic transformation conditional on j.
    z = [(i*i+3) % 7 for i in range(n)]
    B = sum(z)
    rem = [F(2*(i+1), n+1) for i in range(n)]
    full, suffix = rem.copy(), [0]*n
    mass = 0
    for k in range(steps):
        b = (1-F(1, n))**k
        i = max(range(n), key=rem.__getitem__)
        assert sum(rem) == n*b and rem[i] >= b
        rem[i] -= b

        def push(row):
            out = [0]*n
            for j in range(n):
                for q, a in enumerate(row):
                    to = j if q == i else (q*q+2*j+k) % n
                    out[to] += a*F(z[j], B)
            return out

        rem, full, suffix = map(push, (rem, full, suffix))
        suffix = [u+b*v for u, v in zip(suffix, z)]
        mass += b
        assert all(u == v+w/B for u, v, w in zip(full, rem, suffix))
    assert mass == n*(1-(1-F(1, n))**steps)
    assert all(u/B <= v for u, v in zip(suffix, full))
    assert sum(abs(u*n/(B*mass)-v) for u, v in zip(suffix, full)) <= 2*(n-mass)
    if steps <= n:
        assert mass >= F(steps, 2)
        assert all(u/mass <= F(2*B, steps)*v for u, v in zip(suffix, full))
    return 1


def check_pullbacks():
    # Incidence on K(2,3), with vertices given by its six edges.
    # The two rows and three columns have equal indicator sums.
    blocks = [{0, 1, 2}, {3, 4, 5}, {0, 3}, {1, 4}, {2, 5}]
    coeff = [1, 1, -1, -1, -1]
    seen = set()
    for size in range(1, 7):
        for mask in range(1, 1 << 6):
            indices = [i for i in range(6) if mask & (1 << i)]
            if size < len(indices):
                continue
            # Every surjection onto the selected set has identical
            # column containment relations. Repeat one selected input.
            for first in indices:
                f = indices+[first]*(size-len(indices))
                sets = [frozenset(j for j, q in enumerate(f) if q in block)
                        for block in blocks]
                if not all(sets):
                    continue
                combined = {}
                for a, u in zip(coeff, sets):
                    combined[u] = combined.get(u, 0)+a
                assert sum(combined.values()) == -1
                for j in range(size):
                    assert sum(c for u, c in combined.items() if j in u) == 0
                assert 2*size <= sum(map(len, sets))
                ordered = any(a < b for a in sets for b in sets)
                if not ordered:
                    assert all(not c for u, c in combined.items() if len(u) == 1)
                seen.add((mask, tuple(f), ordered))
    assert {v[-1] for v in seen} == {False, True}
    return len(seen)


def check_coupled_cuts():
    # Test the two separate signs in (AE7) on fibres of arbitrary
    # surjections of a small ground set, with a fixed unequal partition.
    n = 8
    blocks = ((0,), (1, 2, 3), (4, 5), (6, 7))
    cuts = []
    for r in range(2, 8):
        for a, b in product(range(1, n), range(n)):
            A = [(i+2*r) % n for i in range(r)]
            image = [A[(i*a+b) % r] for i in range(r)]
            loss = r-len(set(image))
            count = [len(set(A) & set(f)) for f in blocks]
            y = [sum(q in f for q in image) for f in blocks]
            mass = (F(1), F(5, 2), F(3), F(3, 2))
            error = sum(abs(F(n, r)*t-u) for t, u in zip(y, mass))
            costs = []
            for sign in (-1, 1):
                d = sum(max(0, sign*(c-F(r, n)*m)) for c, m in zip(count, mass))
                assert d <= loss+F(r, n)*error
                costs.append(d)
            cuts.append((r, count, costs))
    total = 0
    for r, c, costs in cuts:
        for r2, c2, costs2 in cuts:
            if r < r2:
                continue
            good_mass = sum(m for u, v, m in zip(c, c2, mass) if u == v)
            assert F(r-r2, n)*good_mass <= costs[0]+costs2[1]
            total += 1
    return total


def check_two_readings():
    # Include residues on both sides of the rounding window,
    # complementary pairs, exact halves and a nonzero integer part.
    trials = 0
    for scale in [1, 2, 3, 7]:
        D = 100*scale
        eps = F(1, 1000*D)
        z = [F(0), F(3), eps, F(5)-eps]
        for a in range(1, 40):
            t = F(a, 80)
            z.extend((t, 3-t, 2+t+eps, 2-t-eps))
        distances = [abs(t-round(t)) for t in z]
        assert sum(distances) <= D
        candidates = [F(1, 8)+3*i*eps for i in range(10*D+1)]
        cut = next(t for t in candidates if all(abs(t-d) > eps for d in distances))
        assert F(1, 8) <= cut <= F(1, 5)
        rounded = [round(t) if d < cut else t//1+F(1, 2)
                   for t, d in zip(z, distances, strict=True)]
        for i, j in combinations(range(len(z)), 2):
            s = z[i]+z[j]
            if abs(s-round(s)) <= eps:
                assert rounded[i]+rounded[j] == round(s)
                trials += 1
        for value, result in zip(z, rounded, strict=True):
            if abs(value-round(value)) <= eps:
                assert result == round(value)
                trials += 1
    return trials


def check_three_readings(m):
    # Two chains share y_0. Each chain forces a different value there.
    row = {}
    tests = []
    forced = []
    for depth in [m, m+1]:
        forced.append(1-F(1, 2**(depth+1)))
        for i in range(depth+1):
            x, twin = (depth, i, 0), (depth, i, 1)
            y = (depth if i else 0, i, 2)
            row[x] = row[twin] = F(1, 2**(depth+1-i))
            row.setdefault(y, 1-row[x])
            tests.extend(({x, y}, {twin, y}))
            if i < depth:
                tests.append({x, twin, (depth, i+1, 2)})
            else:
                tests.append({x, twin})
    assert forced[0] != forced[1]
    assert max(abs(1-sum(row[q] for q in t)) for t in tests) == F(1, 2**(m+2))
    assert sum(abs(t-round(t)) for t in row.values()) < 6
    assert max(sum(q in t for t in tests) for q in row) == 4
    assert all(not (a <= b or b <= a) for a, b in combinations(tests, 2))
    return len(tests)


def check_transversals():
    # All hypergraphs of rank at most two on four points,
    # including the empty family. The bound concerns the union.
    n = 4
    subsets = range(1 << n)
    edges = [s for s in subsets if 1 <= s.bit_count() <= 2]
    trials = 0
    for mask in range(1 << len(edges)):
        family = [s for i, s in enumerate(edges) if mask & (1 << i)]
        k = max([1]+[s.bit_count() for s in family])
        minimal = []
        for z in subsets:
            if all(s & z for s in family) and all(c & z != c for c in minimal):
                minimal.append(z)
        for h in range(1, n+1):
            union = 0
            for z in minimal:
                if z.bit_count() <= h:
                    union |= z
            assert union.bit_count() <= (2*k-1)*comb(k+h-1, k)
            trials += 1
    return trials


def check_fan_extension():
    # G is the graph of pairs surviving the next horizon.
    # The distinguished p is separate from the entire next image.
    # Enumerate the common neighbourhood test at saturation.
    n = 5
    p = 0
    pairs = list(combinations(range(1, n), 2))
    trials = 0
    for mask in range(1 << len(pairs)):
        graph = {e for i, e in enumerate(pairs) if mask & (1 << i)}
        graph.update((p, q) for q in range(1, n))
        for x in range(n):
            candidates = [y for y in range(n) if tuple(sorted((x, y))) in graph]
            for choice in range(1 << len(candidates)):
                neighbours = [y for i, y in enumerate(candidates) if choice & (1 << i)]
                admissible = [S for size in range(1, len(neighbours)+1)
                              for S in combinations(neighbours, size)
                              if all(tuple(sorted(e)) in graph for e in combinations(S, 2))]
                if admissible:
                    d = max(map(len, admissible))
                    for S in admissible:
                        if len(S) == d:
                            assert (p in S) == (p in neighbours)
                            trials += 1
    return trials


if __name__ == '__main__':
    print(check_parts(), 'subcolumns on solution segments')
    print(sum(check_records(h, b) for h, b in product((3, 5, 8, 11), (5, 7, 37))),
          'target and rotation pairs with repeated mergers')
    print(check_exponents(), 'adjacent threshold pairs')

    print(sum(check_packets(n, t) for n in range(2, 14) for t in range(1, n+1)),
          'exact comparisons of packet masses')
    cases = [((4,), ((2,),)),
             ((4, 6), ((1, 1), (2, 1))),
             ((4, 6, 8), ((1, 1, 1), (2, 1, 2), (1, 3, 2)))]
    print(sum(check_pivots(main, extra, counts) for main, counts in cases
              for extra in [(1,), (2, 4, 6), (3, 3), (5, 7, 2, 2)]),
          'lifted coordinate columns with clean and perturbed references')

    print(sum(check_packets(n, 3*n) for n in range(2, 14)),
          'comparisons with more rounds than states')
    print(check_pullbacks(), 'pullbacks of an integer certificate')
    print(check_coupled_cuts(), 'comparisons of two signed rank errors')

    print(check_two_readings(), 'simultaneously rounded singles and pairs')
    print(sum(check_three_readings(m) for m in (1, 3, 8, 13, 30, 80)),
          'tests in incompatible chains of triples and pairs')
    print(check_transversals(), 'unions of minimal transversals')
    print(check_fan_extension(), 'largest independent neighbourhoods with a protected point')
