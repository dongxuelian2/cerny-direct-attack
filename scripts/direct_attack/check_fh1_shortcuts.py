"""Exhaust all six-state maps for one balanced FH1 saturation candidate."""
from itertools import product

N = 6
Q = (1 << N) - 1
HISTORY = (16, 5, 6, 10, 48, 9, 37, 41, 21, 25, 38, 42, 22, 26,
           58, 57, 53, 15, 54, 47, 31, 63)
COUNTS = (1, 1, 11, 8, 4, 1, 7, 9, 7, 4, 6, 7, 7, 1, 1, 11, 8, 4, 3, 3, 2)


def inverse_table(row):
    fibers = [0] * N
    for p, q in enumerate(row):
        fibers[q] |= 1 << p
    table = [0] * (Q + 1)
    for target in range(1, Q + 1):
        bit = target & -target
        table[target] = table[target ^ bit] | fibers[bit.bit_length() - 1]
    return table


def main():
    h = HISTORY
    expected = {t for t in range(1, Q + 1)
                if (t & 3).bit_count() == (t & 12).bit_count()} - {32}
    assert len(h) == len(set(h)) == 22 and set(h) == expected
    assert h[0] == 16 and h[-1] == Q
    assert all(v & u != v for i, u in enumerate(h) for v in h[i + 1:])
    lower = [max((j for j, v in enumerate(h) if v & t == v), default=0)
             for t in range(Q + 1)]
    seeds = tuple(enumerate(h)) + tuple((0, 1 << p) for p in range(N))
    domains = [[] for _ in h[1:]]
    count = 0
    for row in product(range(N), repeat=N):
        inv = inverse_table(row)
        for i, target in seeds:
            t = target
            for k in range(1, min(7, len(h) - 1 - i) + 1):
                t = inv[t]
                if lower[t] > i + k:
                    break
            else:
                continue
            break
        else:
            count += 1
            for j, (x, y) in enumerate(zip(h, h[1:])):
                if inv[x] == y:
                    domains[j].append(row)
    assert count == 115
    assert tuple(map(len, domains)) == COUNTS
    a, = domains[0]
    b, = domains[1]
    assert a == (4, 1, 4, 0, 0, 1) and b == (4, 2, 0, 5, 3, 1)
    image = {b[a[p]] for p in range(N) if h[11] >> p & 1}
    assert image == {2, 4} and all(h[8] >> p & 1 for p in image)
    assert 11 > 8 + 2
    print(f"maps={N**N} power_safe={count} domains={COUNTS}")
    print(f"forced a={a}, b={b}; S_11 ab={sorted(image)} subset S_8; 11>10")


if __name__ == '__main__':
    main()
