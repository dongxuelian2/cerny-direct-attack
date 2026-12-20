"""Integer enclosure of the compression integrals in the mixing theorem."""

from bisect import bisect_left, bisect_right
from itertools import accumulate
from math import isqrt

P = 12_000_000                 # one real unit
N = 2400                       # intervals in the normalized rank variable
DC = P // 2000
DT = P // 1000
TARGET = 121 * P // 1000


def ceil_div(x, y):
    return -(-x // y)


def profile(d, *, reachable=False):
    """Right endpoints at the upper defect parameter d. Round up."""
    out = [0]
    for i in range(1, N + 1):
        r = i * (P // N)
        q = isqrt(r * P - 1) + 1 if 16 * r <= P else 2 * r + P // 8
        g = ((d * P + (P - d) * r) * P
             - d * max(0, (P - d) * (P - r) - d * P))
        skew = (d * P + (P - d) * min(P, q)) ** 2
        # The two degree estimates and the skew bound share denominator 8 P^4.
        degree_numerator = 4 * P * g
        if reachable:
            m = P - d
            cut = max(0, min(d * P, m * (P - r)) - m * r)
            twice_z = isqrt(r**2 + (P - r)**2) - r
            growth = 4 * P**2 * (d * P + m * r) - 2 * P * m * min(d, m) * twice_z
            degree_numerator = min(degree_numerator - cut**2, growth)
        out.append(ceil_div(min(degree_numerator, 4 * skew), 8 * P**3))
    assert all(a <= b for a, b in zip(out, out[1:]))
    return out, list(accumulate(out))


def low_degree(d, m, t):
    """Lower bound on the normalized degree at time t. Round down."""
    if t <= 0:
        return 0
    z = max(0, isqrt(2 * t * P) - d)
    inverse = z**2 // m if 4 * z <= m else (8 * z - m) // 16
    return max(0, (2 * t * P - 2 * d**2) // (P + d), 2 * t - d, inverse)


def thin(m, f, j):
    """Upper bound after j removals, using lower rounding on each loss."""
    assert 0 <= f <= m
    b = m
    for _ in range(j):
        if 2 * b <= m - f:
            break
        if 2 * b >= m + f:
            b -= f * (2 * b - m) // b
        else:
            b -= (2 * b - m + f) ** 2 // (4 * b)
    return b


def enclosure(*, reachable=False):
    assert P % N == N % 3 == P % 2000 == P % 1000 == 0
    assert DC % 2 == 0 and (P // 2) % DC == 0 and (P // 2) % DT == 0
    best = (-1, 0, 0)
    boxes = 0
    for c in range(0, P, DC):
        d, m = c + DC, P - c
        k = ceil_div(d**2, 2 * P)
        g, prefix = profile(d, reachable=reachable)

        def degree(time):
            bound = low_degree(d, m, time)
            if reachable and time > 0:
                # Every upper endpoint strictly below time rules out its rank parameter.
                i = bisect_left(g, time, 1) - 1
                bound = max(bound, (P - d) * i // N)
            return bound

        # Upper bound for twice the high-rank contribution, in units of P^-2.
        high = m * k
        if d <= P // 2:
            length = P // 2 - c
            x = min(k, length // 2)
            high = min(high, d * k + 2 * (length - x) * x)
        for a in range(0, P // 2, DT):
            boxes += 1
            t = a + DT
            e = degree(a - k)
            upper = min(high, k * max(0, m - 2 * e))
            # The cap t applies up to r=1/3 in the lower-rank integral.
            i = bisect_right(g, t, 1, N // 3 + 1) - 1
            total = prefix[N] - prefix[N // 3] + prefix[i] + (N // 3 - i) * t
            if d <= P // (2 if reachable else 20):
                j = min(120, (63 * P) // (100 * d))
                if j * k < a:
                    b = thin(m, degree(a - j * k), j)
                    # Use the extra cap only where s>b and r<=1/3.
                    end = max(0, min(N // 3, ((P - d - 2 * b) * N - 1) // (P - d)))
                    pos = bisect_right(g, j * k, 1, end + 1) - 1
                    before = prefix[min(end, i)] + max(end - i, 0) * t
                    total += prefix[pos] + (end - pos) * j * k - before
            numerator = m * total + N * upper
            best = max(best, (numerator, c, a))
    denominator = 2 * N * P**2
    assert boxes == 1_000_000
    num, c, a = best
    print(f"{boxes} boxes, {N} rank intervals, largest upper bound {num}/{denominator}")
    print(f"Worst lower endpoints c={c}/{P} and T={a}/{P}")
    return num, denominator


def check():
    num, denominator = enclosure()
    assert num * 48_000_000_000_000 == 5_786_025_327_509 * denominator
    assert num * P < TARGET * denominator
    print("Every upper bound is strictly below 121/1000.")


def check_reachable():
    num, denominator = enclosure(reachable=True)
    assert num * 144_000_000_000_000 == 17_128_546_621_619 * denominator
    assert num * 1000 < 119 * denominator
    print("The reachable-pair integral bound is strictly below 119/1000.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    check()
    check_reachable()
