"""Finite controls for rank products and the two scalar iterations."""

from collections import Counter, deque
from fractions import Fraction as F
from itertools import combinations_with_replacement, product


def all_images(n, alphabet):
    # BFS over subsets, including non-synchronizing semigroups.
    root = frozenset(range(n))
    distance = {root: 0}
    queue = deque([root])
    while queue:
        current = queue.popleft()
        for letter in alphabet:
            other = frozenset(letter[x] for x in current)
            if other not in distance:
                distance[other] = distance[current] + 1
                queue.append(other)
    best = [n]*(max(distance.values()) + 1)
    for image, depth in distance.items():
        best[depth] = min(best[depth], len(image))
    for i in range(1, len(best)):
        best[i] = min(best[i], best[i-1])
    while len(best) > 1 and best[-1] == best[-2]:
        best.pop()
    return tuple(best)


def diameter(n, alphabet):
    result = 0
    for source in range(n):
        seen = {source}
        for radius in range(1, n):
            seen |= {a[x] for a in alphabet for x in seen}
            if len(seen) == n:
                result = max(result, radius)
                break
        else:
            return None
    return result


def check_automata():
    counts = Counter()
    total = sync = trials = effective = strict = 0
    for n in range(2, 5):
        for letters in combinations_with_replacement(product(range(n), repeat=n), 2):
            delta = diameter(n, letters)
            if delta is not None:
                ranks = all_images(n, letters)
                counts[n, delta, ranks] += 1
                total += 1
                sync += ranks[-1] == 1
    for (n, delta, ranks), weight in counts.items():
        def r(t):
            return ranks[min(t, len(ranks)-1)]

        for s, t, h, steps in product(range(len(ranks)), range(len(ranks)),
                                      range(len(ranks)), range(1, n+2)):
            length = s+t+steps*delta
            ref = r(h)
            loss = ref-r(2*h+length)
            den = ref*(n**steps-(n-1)**steps)
            right = ((ref+loss)*den
                     + (r(s)-ref+loss)*(r(t)-ref+loss)*n**steps)
            assert r(length)*den <= right
            trials += weight
            effective += weight*(right < min(r(s), r(t))*den)
            strict += weight*(ref > 1 and loss == 0 and right < min(r(s), r(t))*den)
    return total, sync, len(counts), trials, effective, strict


def check_iterations():
    # Normalize U=1. Check every mesh point, including boundary cases.
    # Use the smallest e>=0 on the same mesh satisfying the product bound.
    steps = positive = checks = 0
    mesh = 8192
    for d_int in range(mesh//64 + 1):
        d = F(d_int, mesh)
        bound = 4*d*d
        for i in range(mesh//64+1-d_int):
            value = F(i, mesh)
            e_int = i
            while e_int and i*mesh <= ((e_int-1)*mesh + (i+d_int+e_int-1)**2):
                e_int -= 1
            assert i*mesh <= e_int*mesh + (i+d_int+e_int)**2
            e = F(e_int, mesh)
            w = value-bound
            assert w+e >= 2*w*(1-8*w)
            if w > 0:
                assert w+e >= 7*w/4
                positive += 1
            steps += 1
    for x, y in product(range(129), repeat=2):
        z, w = F(x, 1024), F(y, 1024)
        assert (z*z - w*w)/2 <= max(z-w, F(0))/8
        checks += 1
    return steps, positive, checks


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    print(*check_automata(), 'strongly connected, synchronizing, profiles, products, gains, flat gains')
    print(*check_iterations(), 'growth tests, positive cases, squaring tests')
