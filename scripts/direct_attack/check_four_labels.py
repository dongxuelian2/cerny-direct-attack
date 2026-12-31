"""Signed components, quotient resets and noncommuting return words."""
from itertools import combinations, permutations, product

from direct_attack.check_deletion_kernels import distance, pairs, remove, sink


def bit_rows(s):
    yield from product((0, 1), repeat=s)


def multipliers(s):
    # Normalize y(R), y(S) to 0, 1. A test h with h(R) != h(S)
    # can be normalized there by subtracting a constant and scaling.
    cases = 0
    for tail in bit_rows(s-2):
        y = (0, 1)+tail
        for h in bit_rows(s):
            for b in (0, 1):
                pullback = [(-1)**(q ^ b) * (h[j] ^ q)
                            for j in range(s) for q in (0, 1)]
                sums = [pullback[2*j]+pullback[2*j+1] for j in range(s)]
                multiple = all(v == (-1)**p * sums[0] for p, v in zip(y, sums))
                assert multiple == (len({p ^ u for p, u in zip(y, h)}) == 1)
                cases += 1
    return cases


def trees(s):
    # Label R and S by 0 and 1. No other identification of vertices.
    count = tests = 0
    for edges in combinations(pairs(s)[1:], s-2):
        tree = ((0, 1),)+edges
        parts = list(range(s))
        for x, y in tree:
            if parts[x] == parts[y]:
                break
            parts = [parts[x] if i == parts[y] else i for i in parts]
        else:
            count += 1
            proper = []
            for bits in bit_rows(s):
                if all(bits[i] != bits[j] for i, j in tree):
                    proper.append(bits)
                tests += 1
            u, v = proper
            assert all(a != b for a, b in zip(u, v))
    assert count*s == 2*s**(s-2)
    return count, tests


def apply(word, starts):
    row = tuple(starts)
    for a in word:
        row = tuple(a[i] for i in row)
    return row


def star(s):
    # Synthetic quotient actions. The projected joins are (0,i).
    # Use state 2*j+q for the two signs of component j.
    points = range(2*s)
    labels = [(int(j != 0), q) for j in range(s) for q in (0, 1)]
    middle = [tuple(x+2 if x//2 == i-1 else x for x in points)
              for i in range(2, s)]
    translations = [tuple(2*(p ^ u)+(q ^ v) for p, q in labels)
                    for u, v in ((0, 1), (1, 0))]
    count = largest = 0
    for u, v, b, c, d in bit_rows(5):
        first = tuple(2*(p ^ q ^ u)+(q ^ v) for p, q in labels)
        last = tuple(2*(p ^ b)+(q ^ c ^ int(x//2 == s-1))
                     for x, (p, q) in enumerate(labels))
        P = middle+[last, first]
        returned = apply(P, range(4))
        assert set(returned) == set(first) == set(range(4))
        assert apply([first, returned], range(4)) != apply([returned, first], range(4))
        for x, y in pairs(4):
            delta = x ^ y
            orbit = set()
            for _ in range(3):
                orbit.add(delta)
                delta = returned[0] ^ returned[delta]
            assert orbit == {1, 2, 3}
        for out in bit_rows(s):
            i = next((j for j in range(1, s) if out[j] == out[0]), None)
            if i is None:
                continue
            a = tuple(2*out[x//2]+((x % 2) ^ d) for x in points)
            L = middle[:i-1]+[a, first]
            x, y = sorted(set(apply(L, range(4))))
            assert x ^ y == 3 and returned[x] ^ returned[y] == 2
            word = [first]+L+P+L
            assert len(word) <= 3*s+1 and len(set(apply(word, points))) == 1
            assert len(sink(2*s, translations+middle+[a, first, last])) == 2*s
            largest = max(largest, len(word))
            count += 1
    assert largest == 3*s+1 and count == 32*(2**s-2)
    return count, largest


def lifts(h):
    # Return actions with zero translation. Each block bijection
    # can vary independently, with consecutive indices in each block.
    perms = tuple(permutations(range(h)))

    def rows(base):
        for block in product(perms, repeat=4):
            yield tuple(h*base[j]+k for j in range(4) for k in block[j])

    T = list(rows((0, 3, 2, 1)))
    P = list(rows((0, 3, 1, 2)))
    points = range(4*h)
    assert all(set(a) == set(points) for a in T+P)
    count = 0
    for a in T:
        for b in P:
            # Compare the images of the difference of the first two
            # unit rows in the second block under the two products.
            x, y = h, h+1
            left = (a[b[x]], a[b[y]])
            right = (b[a[x]], b[a[y]])
            assert left[0] != left[1] and right[0] != right[1] and left != right
            count += 1
    return count


def sharp_example():
    rows = [tuple(map(int, a)) for a in ("1022", "0211", "0132", "0121")]
    assert sink(4, rows[:2]) == {0, 1, 2}
    assert len(set(apply([rows[i] for i in (0, 2, 3, 1, 0, 2, 3)], range(4)))) == 1
    assert all(distance(4, remove(rows, i)) is None for i in range(4))
    return distance(4, rows)


if __name__ == "__main__":
    totals = [0, 0, 0, 0]
    for size in range(2, 9):
        test = multipliers(size)
        count, trials = trees(size) if size <= 7 else (0, 0)
        actions, length = star(size)
        print(size, test, count or "-", trials or "-", actions, length, flush=True)
        totals = [x+y for x, y in zip(totals, (test, count, trials, actions))]
    assert totals == [43688, 5295, 644052, 15808]
    lifted = lifts(2), lifts(3)
    assert lifted == (256, 1679616)
    print("lifts", *lifted)
    threshold = sharp_example()
    assert threshold == 7
    print("four-state threshold", threshold)
