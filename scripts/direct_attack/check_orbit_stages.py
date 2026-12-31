"""Exhaustive two-stage controls for outside support, rank and denominators."""
from fractions import Fraction as F
from itertools import permutations, product
from math import lcm, prod

from direct_attack.check_deletion_kernels import dim


def determinant(A):
    return sum((-1)**sum(p[i] < p[j] for i in range(len(A)) for j in range(i)) *
               prod(A[i][j] for i, j in enumerate(p)) for p in permutations(range(len(A))))


def check(m, cells, stages):
    """Index 0 records aggregate mass in P. Other indices are outside points."""
    r = sum(map(len, cells))
    k = len(stages)
    size = [1]+[len(C) for i in range(1, r+1) for C in cells if i in C]
    q = lcm(*size)
    scale = m*q
    N = scale**k
    # After each stage every outside orbit is uniform as well.
    W = [[int(i == j) for j in range(r+1)] for i in range(r+1)]
    for a in stages:
        new = []
        for row in W:
            v = [0]*(r+1)
            v[0] += (m-1)*q*row[0]
            v[a[0]] += q*row[0]
            for i in range(1, r+1):
                v[a[i]] += scale*row[i]
            for C in cells:
                total = sum(v[i] for i in C)
                assert total % len(C) == 0
                for i in C:
                    v[i] = total//len(C)
            new.append(v)
        W = new

    assert all(sum(row) == N for row in W)
    assert all(2*row[0] >= N for row in W[1:])
    rank = dim(W[1:])
    assert rank <= k
    larger = dim(W) > k
    # Solve x(I-D0) = a on individual outside coordinates over the rationals.
    M = [[N*int(i == j)-W[i+1][j+1] for j in range(r)] for i in range(r)]
    b = [m*y for y in W[0][1:]]
    det = determinant(M)
    assert det > 0
    denom = F(det*N**(k+1), N**r)
    assert denom.denominator == 1 and denom <= 2**k*N**(k+1)
    x = [F(determinant(M[:i]+[b]+M[i+1:]), det) for i in range(r)]
    assert all(y >= 0 and (y*denom).denominator == 1 for y in x)
    pi = [m]+x
    assert all(sum(pi[i]*W[i][j] for i in range(r+1)) == N*pi[j]
               for j in range(r+1))
    return rank, larger, lcm(*(y.denominator for y in x))


def stages_on_three():
    m = 64
    cases = failures = strict = second_rank = full_larger = fractional = 0
    largest = 1
    for cells in (((1,), (2,), (3,)), ((1,), (2, 3)), ((1, 2, 3),)):
        O = (1, 2, 3)
        G = [p for p in permutations(O) if all({p[i-1] for i in C} == set(C) for C in cells)]
        for u, v in product(product(range(4), repeat=3), repeat=2):
            R1 = {i for C in cells if set(u) & set(C) for i in C}
            survives = any(v[i-1] for i in R1)
            actual = any(v[g[i-1]-1] for i in u if i for g in G)
            assert survives == actual
            if survives:
                failures += 1
                continue
            strict += 2*sum(len(C)*sum(y in C for y in u) for C in cells) < len(O)
            for a, b in product(range(4), repeat=2):
                rank, larger, denom = check(m, cells, [(a,)+u, (b,)+v])
                cases += 1
                largest = max(largest, denom)
                second_rank += rank == 2
                full_larger += larger
                fractional += denom > 1
    assert cases//16+failures == 3*4**6
    assert (cases, failures, strict) == (15792, 11301, 384)
    assert (second_rank, full_larger, fractional, largest) == (6912, 1356, 9433, 567)
    print(f"outside_rejected={failures} strict={strict} systems={cases}")
    print(f"rank_two={second_rank} full_larger={full_larger} "
          f"fractional={fractional} max_denominator={largest}")


def three_stages():
    cells = ((1,), (2, 3), (4,))
    stages = [(0, 1, 2, 0, 0), (0, 0, 4, 0, 3), (0, 1, 1, 2, 0)]
    R = {1, 2, 3, 4}
    for a, target in zip(stages, ({1, 2, 3}, {4}, set())):
        U = {a[x] for x in R}
        R = {i for C in cells if U.intersection(C) for i in C}
        assert R == target
    ranks = []
    for exits in product(range(5), repeat=3):
        ranks.append(check(128, cells, [(j,)+w[1:] for j, w in zip(exits, stages)])[0])
    assert len(ranks) == 125 and ranks.count(3) == 55
    print(f"three_stages={len(ranks)} rank_three={ranks.count(3)}")
    # Add three initially escaping points for strict halving at both nonfinal stages.
    cells += ((5,), (6,), (7,))
    good = 0
    for exits in product((1, 4), repeat=3):
        words = [(j,)+w[1:]+(0, 0, 0) for j, w in zip(exits, stages)]
        R = set(range(1, 8))
        for w in words:
            cost = sum(len(C)*sum(w[x] in C for x in R) for C in cells)
            assert 2*cost < len(R)
            outputs = {w[x] for x in R}
            R = {i for C in cells if outputs.intersection(C) for i in C}
        assert not R
        good += check(128, cells, words)[0] == 3
    assert good == 2
    print(f"seven_outside=8 rank_three={good}")


if __name__ == "__main__":
    stages_on_three()
    three_stages()
