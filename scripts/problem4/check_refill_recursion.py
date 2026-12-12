"""Binary quadratic basis recursion for pure compression and independent controls."""
from collections import deque
from functools import cache
from itertools import combinations
from random import Random

from check_arrival_formula import connectivity, pair_bfs
from two_block_family import construct


def image(T, f):
    return frozenset(f[x] for x in T)


def reservoir(rows, S):
    """One earliest witness set per vertex by multisource search."""
    witnesses = {x: S for x in S}
    queue = deque(S)
    while queue:
        x = queue.popleft()
        for f in rows:
            if f[x] not in witnesses:
                witnesses[f[x]] = image(witnesses[x], f)
                queue.append(f[x])
    assert len(witnesses) == len(rows[0])
    return S.intersection(*witnesses.values())


def insert(basis, value):
    while value:
        p = value.bit_length()-1
        if p not in basis:
            basis[p] = value
            return True
        value ^= basis[p]
    return False


def recurse(rows, initial, select=reservoir):
    """Evaluate (RF5) on a strongly connected synchronizing machine."""
    n = len(rows[0])
    counts = dict(calls=0, leaves=0, dependent=0, retained=0)

    @cache
    def solve(S):
        counts['calls'] += 1
        if len(S) == n:
            return 1
        R = select(rows, S)
        W = sorted(set(range(n))-R)
        tests = [(i,) for i in W]+list(combinations(W, 2))
        queue = deque([(S, 0)])
        basis = {}
        costs = []
        while queue:
            T, d = queue.popleft()
            vec = 1
            for test in tests:
                vec = (vec << 1) | (T.issuperset(test))
            if not insert(basis, vec):
                counts['dependent'] += 1
                continue
            counts['retained'] += 1
            if len(T) > len(S):
                counts['leaves'] += 1
                costs.append(d+solve(T))
                continue
            for f in rows:
                U = image(T, f)
                if len(U) < len(T):
                    costs.append(d+1)
                else:
                    queue.append((U | R, d+1))
        assert len(basis) <= 1+len(tests) and costs
        return min(costs)

    return solve(frozenset(initial)), counts


def first_event(rows, S, R):
    """Plain set search up to the first collision or missing reservoir point."""
    S = frozenset(S)
    queue = deque([(S, 0)])
    seen = {S}
    while queue:
        T, d = queue.popleft()
        for f in rows:
            U = image(T, f)
            if len(U) < len(T) or not U.issuperset(R):
                return d+1
            if U not in seen:
                queue.append((U, d+1))
                seen.add(U)
    raise AssertionError("A synchronizing machine must stop")


def main():
    rng = Random(480171)
    attempts = checked = leaves = discarded = 0
    for n in range(3, 10):
        for _ in range(120):
            attempts += 1
            rows = [[rng.randrange(n) for _ in range(n)]
                    for _ in range(rng.randint(2, 4))]
            if not connectivity(rows):
                continue
            S = frozenset(rng.sample(range(n), rng.randint(2, n-1)))
            c, times = pair_bfs(rows, S)
            assert c is not None
            R = reservoir(rows, S)
            for x in R:
                for y in range(n):
                    if x != y and times[x][y] is not None:
                        assert times[x][y] <= n-len(S)
            value, stats = recurse(rows, S)
            assert value == c
            assert recurse(rows, S, lambda f, T: frozenset())[0] == c
            checked += 1
            leaves += stats['leaves']
            discarded += stats['dependent']
    assert checked and leaves and discarded
    for t in range(3, 11):
        p = t+4
        obj = construct(p, t, 1)
        rows, S = obj['rows'], frozenset(obj['S'])
        P = frozenset(range(p))
        assert first_event(rows, S, P) == 2*t+1
        U = S
        for _ in range(2*t):
            U = image(U, rows[0])
        U = image(U, rows[1]) | P
        assert len(U) == len(S)+1 and pair_bfs(rows, U)[0] == t+1
        value, stats = recurse(rows, S)
        assert value == 3*t+2 and stats['leaves']
    print(f"Seeded {checked}/{attempts}, recursive leaves {leaves}, "
          f"dependent rows {discarded}, sharp families 8")


if __name__ == "__main__":
    main()
