"""Direct controls for rotation and forced omissions, in original letters."""
from itertools import product
from math import gcd

from check_arrival_formula import pair_bfs
from two_block_family import construct


def realize(k, j, sign, b, double, outer):
    """Recover a transformation directly from input and output windows."""
    n = 2*k+1
    a = list(range(1, n))+[0]+list(reversed(range(n, n+outer)))
    J = set(range(n, n+outer))

    def window(i):
        return J | {(i+t) % n for t in range(k)}

    repeats = {j, j+1} if double else {j}
    starts = [b]
    for i in range(k+int(double)):
        starts.append(starts[-1]+(0 if i in repeats else sign))
    targets = [window(t) for t in starts]
    z, = set.intersection(*targets)-J
    f = [None]*n+[z]+list(range(n+1, n+outer))
    for i, (p, q) in enumerate(zip(targets, targets[1:])):
        if p != q:
            left, = p-q
            right, = q-p
            assert f[i] in (None, left)
            f[i], f[i+k] = left, right
    if double:
        r = 1 if j == 0 else k-1
        l = j+(r == j)
        f[l] = f[l+k] = f[k]
    else:
        r = j
        f[2*k] = z+k
    f[r] = f[r+k] = n
    assert len(set(f)) == len(a)-1-int(double)
    for i, row in enumerate(targets):
        assert {f[x] for x in window(i)} == row

    def run(word):
        cur = window(0)
        for letter in word:
            g = a if letter == 'a' else f
            cur = {g[x] for x in cur}
        return cur

    if double:
        u, x, v = {
            (0, 1): (k+2, k-2+b, k+3-b),
            (0, -1): (k+2, k+2+b, k-1-b),
            (k-1, 1): (2*k, b, k-1-b),
            (k-1, -1): (2*k, b-1, k-b),
        }[j, sign]
        prefix = 'a'*u+'f'
        assert {x % n, (x+k) % n} <= run(prefix)
        word = prefix+'a'*v+'f'
        if len(word) > 3*k+2:
            word = prefix+('f' if (k, b) == (3, 0) else 'ff')
    else:
        word = 'a'*(2*k)+'f'+'a'*k+'f' if z == k else 'a'*(k+1)+'fff'
    assert len(word) <= 3*k+2
    assert len(run(word)) < k+outer, (k, j, sign, b, double, outer, word)


def main():
    words = spacings = visits = 0
    for k in range(3, 51):
        n = 2*k+1
        for outer in (1, 4):
            for j, sign, b in product((0, k-1), (1, -1), (0, 1)):
                realize(k, j, sign, b, True, outer)
                words += 1
            for b in (0, 1):
                realize(k, k-2+b, 1, b, False, outer)
                words += 1
            if k == 3:
                realize(k, 0, -1, 1, False, outer)
                words += 1
        for step in range(1, n):
            if gcd(step, n) != 1:
                continue
            domain = {step*i % n for i in range(k+2)}
            for end in (0, step*(k+1) % n):
                if {(end-k) % n, (end+k) % n} <= domain:
                    assert step in (1, n-1)
                spacings += 1
        for d in range(1, k):
            times = [min(i, (i+d) % (2*k)) for i in range(2*k)]
            assert max(times) == 2*k-d-1 and times.count(max(times)) == 1
            visits += 1
    for k in range(3, 16):
        obj = construct(k+4, k, 1)
        assert pair_bfs(obj["rows"], obj["S"])[0] == 3*k+2
    print(f"Boundary words {words}, endpoint tests {spacings}, "
          f"visit tests {visits}, sharp families 13")


if __name__ == "__main__":
    main()
