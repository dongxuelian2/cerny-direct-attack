"""Exact DFA, residual-core, synchronized-algebra, and cut-space invariant auditor.

Input transition rows list letter maps on states 0, ..., n-1 under right action.
"""
from argparse import ArgumentParser
from collections import deque
from fractions import Fraction
from itertools import combinations
import json
from math import comb, gcd, lcm
from pathlib import Path


def compose(x, y):
    return tuple(y[q] for q in x)


def orbit(seed, follow):
    paths = {seed: ()}
    queue = deque([seed])
    while queue:
        x = queue.popleft()
        for label, y in enumerate(follow(x)):
            if y not in paths:
                paths[y] = paths[x] + (label,)
                queue.append(y)
    return paths


def image(x, a):
    return frozenset(a[q] for q in x)


def reset(rows):
    seed = frozenset(range(len(rows[0])))
    paths = {seed: ()}
    queue = deque([seed])
    while queue:
        x = queue.popleft()
        if len(x) == 1:
            return paths[x]
        for i, a in enumerate(rows):
            y = image(x, a)
            if y not in paths:
                paths[y] = paths[x] + (i,)
                queue.append(y)
    return None


def congruence(rows, pairs):
    n = len(rows[0])
    parent = list(range(n))
    todo = deque(pairs)

    def root(q):
        while parent[q] != q:
            q = parent[q]
        return q

    while todo:
        p, q = todo.popleft()
        x, y = root(p), root(q)
        if x != y:
            parent[max(x, y)] = min(x, y)
            todo.extend((a[p], a[q]) for a in rows)
    return tuple(root(q) for q in range(n))


def principals(rows):
    return {congruence(rows, [(p, q)])
            for p, q in combinations(range(len(rows[0])), 2)}


def lattice(rows, atoms_generators):
    identity = tuple(range(len(rows[0])))
    return set(orbit(identity, lambda x: (
        congruence(rows, list(enumerate(x)) + list(enumerate(y)))
        for y in atoms_generators)))


def refines(x, y):
    return all(y[q] == y[x[q]] for q in range(len(x)))


def canonical(row):
    first = {}
    return tuple(first.setdefault(q, i) for i, q in enumerate(row))


def ideal(rows, seed, allowed=None):
    seen = set(seed)
    queue = deque(seed)
    while queue:
        x = queue.popleft()
        for a in rows:
            for y in (compose(x, a), compose(a, x)):
                if y not in seen and (allowed is None or y in allowed):
                    seen.add(y)
                    queue.append(y)
    return seen


def monoid(rows):
    identity = tuple(range(len(rows[0])))
    return set(orbit(identity, lambda x: (compose(x, a) for a in rows)))


def semigroup_radical(rows, elements):
    """Inverse image of the nilpotent radical in the reset Rees quotient."""
    reverse = {x: [] for x in elements}
    good = set()
    for x in elements:
        if len(set(x)) > 1 and compose(x, x) == x:
            good.add(x)
        for a in rows:
            reverse[compose(x, a)].append(x)
            reverse[compose(a, x)].append(x)
    queue = deque(good)
    while queue:
        for x in reverse[queue.popleft()]:
            if x not in good:
                good.add(x)
                queue.append(x)
    return elements - good


def rank_by_images(rows):
    n = len(rows[0])
    states = orbit(frozenset(range(n)), lambda x: (image(x, a) for a in rows))
    r = min(len(x) for x in states if len(x) > 1)
    images = sorted(tuple(sorted(x)) for x in states if len(x) == r)
    seed = images[0]
    witness = tuple(range(n))
    for i in states[frozenset(seed)]:
        witness = compose(witness, rows[i])
    kernels = orbit(canonical(witness), lambda x: (
        canonical(compose(a, x)) for a in rows if len(set(compose(a, x))) == r))
    return r, images, sorted(kernels)


def local_group(rows, points):
    tuples = orbit(points, lambda x: (
        compose(x, a) if len(set(compose(x, a))) == len(points) else x
        for a in rows))
    return sorted(tuple(points.index(q) for q in x)
                  for x in tuples if set(x) == set(points))


def group_stats(group):
    r = len(group[0])
    transitive = len({g[0] for g in group}) == r
    two_transitive = len({(g[0], g[1]) for g in group}) == r * (r - 1)
    primitive = transitive and all(len(set(p)) == 1 for p in principals(group))
    return dict(order=len(group), transitive=transitive, primitive=primitive,
                two_transitive=two_transitive, permutations=group)


class IntBasis:
    """Primitive integer row elimination preserving the rational span."""

    def __init__(self):
        self.rows = {}

    def add(self, row):
        row = list(row)
        for i in range(len(row)):
            if row[i] == 0:
                continue
            v = self.rows.get(i)
            if v is None:
                content = gcd(*row)
                sign = 1 if row[i] > 0 else -1
                self.rows[i] = [sign * x // content for x in row]
                return True
            factor = gcd(v[i], row[i])
            left, right = v[i] // factor, row[i] // factor
            row = [left * x - right * y for x, y in zip(row, v)]
            content = gcd(*row)
            if content > 1:
                row = [x // content for x in row]
        return False

    def __len__(self):
        return len(self.rows)


def aug_matrix(row):
    n = len(row)
    return tuple(int(row[p] == j) - int(row[-1] == j)
                 for p in range(n - 1) for j in range(n - 1))


def nullspace(matrix):
    if not matrix:
        return []
    a = [list(map(Fraction, row)) for row in matrix]
    cols = len(a[0])
    pivots = []
    for j in range(cols):
        rank = len(pivots)
        p = next((k for k in range(rank, len(a)) if a[k][j]), None)
        if p is None:
            continue
        a[rank], a[p] = a[p], a[rank]
        divisor = a[rank][j]
        a[rank] = [x / divisor for x in a[rank]]
        for k, row in enumerate(a):
            if k != rank and row[j]:
                a[k] = [x - row[j] * y for x, y in zip(row, a[rank])]
        pivots.append(j)
    basis = []
    for j in sorted(set(range(cols)) - set(pivots)):
        v = [Fraction(0)] * cols
        v[j] = Fraction(1)
        for i, p in enumerate(pivots):
            v[p] = -a[i][j]
        scale = lcm(*(x.denominator for x in v))
        basis.append(tuple(int(scale * x) for x in v))
    return basis


def algebra(rows, trace=True):
    n = len(rows[0])
    d = n - 1
    identity = tuple(range(n))
    basis = IntBasis()
    basis.add(aug_matrix(identity))
    words = [identity] if d else []
    for x in words:
        for a in rows:
            y = compose(x, a)
            if basis.add(aug_matrix(y)):
                words.append(y)
        if len(basis) == d * d:
            break
    if not trace or len(basis) == d * d:
        return len(basis), 0 if trace else None, words
    # tr_V(xy) equals the fixed-state count of xy minus 1 (trivial quotient).
    gram = [[sum(y[x[i]] == i for i in range(n)) - 1 for y in words] for x in words]
    radical = nullspace(gram)
    matrices = [aug_matrix(x) for x in words]
    u = IntBasis()
    for coefficients in radical:
        flat = [sum(c * v[j] for c, v in zip(coefficients, matrices) if c)
                for j in range(d * d)]
        for i in range(d):
            u.add(flat[i * d:(i + 1) * d])
    return len(basis), len(u), words


def cut_data(kernels, n):
    cuts = set()
    for labels in kernels:
        blocks = {}
        for q, j in enumerate(labels):
            blocks[j] = blocks.get(j, 0) | (1 << q)
        cuts.update(blocks.values())
    basis = IntBasis()
    for mask in sorted(cuts):
        basis.add((mask >> q) & 1 for q in range(n))
    return n - len(basis), min((x.bit_count() for x in cuts), default=None), len(cuts)


def audit(rows, full_core=False, verify_trace=False, basis_output=False):
    rows = tuple(map(tuple, rows))
    if not rows or not rows[0]:
        raise ValueError("Supply at least one letter and one state.")
    n = len(rows[0])
    if any(len(a) != n or any(type(q) is not int or not 0 <= q < n for q in a)
           for a in rows):
        raise ValueError("Rows must map 0,...,n-1 to 0,...,n-1.")
    word = reset(rows)
    sc = all(len(orbit(q, lambda p: (a[p] for a in rows))) == n for q in range(n))
    ps = principals(rows)
    cong = lattice(rows, ps)
    atoms = sorted(x for x in ps if all(x == y or not refines(y, x) for y in ps))
    sigma = atoms[0] if len(atoms) == 1 else None
    simple = n >= 2 and len(cong) == 2 and word is not None
    label = "simple" if simple else "other"
    data = dict(n=n, alphabet=len(rows), sc=sc, rt=None if word is None else len(word),
                reset_word=word, congruences=sorted(cong), monolith=sigma,
                former_rank=None, core_rank=None, core_size=None,
                local_group=None, Lambda=None, gamma=None, k_min=None)
    kernels, images, core = [], [], None
    if simple:
        r, images, kernels = rank_by_images(rows)
        data.update(former_rank=r, core_rank=r)
        if full_core:
            core = {x for x in monoid(rows) if len(set(x)) == r}
    elif word is not None and n >= 2:
        m = monoid(rows)
        data["monoid_size"] = len(m)
        data["former_rank"] = min(len(set(x)) for x in m if len(set(x)) > 1)
        rad = semigroup_radical(rows, m)
        semisimple = all(len(set(x)) == 1 for x in rad)
        data["semigroup_radical_size"] = len(rad)
        if sigma is not None:
            classes = sorted(set(sigma))
            indices = {q: i for i, q in enumerate(classes)}

            def quotient(x):
                return tuple(indices[sigma[x[q]]] for q in classes)

            qrows = tuple(map(quotient, rows))
            if semisimple and all(len(set(x)) == 1 or
                                    any(x[q] != x[sigma[q]] for q in range(n)) for x in m):
                label = "quasi-simple"
            elif not semisimple:
                qrad = semigroup_radical(qrows, {quotient(x) for x in m})
                if any(quotient(x) in qrad for x in m - rad):
                    label = "radical"
            if label in ("quasi-simple", "radical"):
                fibre = {x for x in m - rad if len(set(quotient(x))) == 1}
                # A regular minimal ideal is the terminal nonzero two-sided
                # reachability class in the fibre, with zero transitions omitted.
                idempotents = {x for x in fibre if compose(x, x) == x}
                core = None
                if idempotents:
                    seed = min(idempotents)
                    candidate = ideal(rows, [seed], fibre)
                    for y in sorted(idempotents.intersection(candidate)):
                        sub = ideal(rows, [y], fibre)
                        if len(sub) < len(candidate):
                            candidate = sub
                    assert any(compose(x, x) == x for x in candidate)
                    assert all(ideal(rows, [x], fibre) == candidate for x in candidate)
                    core = candidate
                    images = sorted({tuple(sorted(set(x))) for x in core})
                    kernels = sorted({canonical(x) for x in core})
                    data["core_rank"] = len(images[0])
    elif n >= 2:
        data["former_rank"] = min(len(s) for s in orbit(
            frozenset(range(n)), lambda x: (image(x, a) for a in rows)))
    data["classification"] = label
    h_cut = None
    if images:
        stats = group_stats(local_group(rows, images[0]))
        h_value, kmin, cut_count = cut_data(kernels, n)
        core_size = len(kernels) * len(images) * stats["order"]
        if core is not None:
            assert len(core) == core_size
            if full_core:
                data["core"] = sorted(core)
        if simple:
            h_cut = h_value
        data.update(core_size=core_size, local_group=stats, Lambda=len(images),
                    gamma=str(Fraction(len(images), comb(n, 2))),
                    k_min=kmin, kernel_count=len(kernels), cut_count=cut_count,
                    core_images=images, core_kernels=kernels)
    data["E2"] = simple and data["core_rank"] == 2 and data["local_group"]["order"] == 2
    if simple and data["core_rank"] == 2 and h_cut == 0 and not (verify_trace or basis_output):
        adim, h, mat_basis = (n - 1) ** 2, 0, None
    else:
        adim, h, mat_basis = algebra(rows, trace=h_cut is None or verify_trace)
        if h_cut is not None:
            assert h is None or h == h_cut
            h = h_cut
    data.update(algebra_dim=adim, h=h, d=n - 1 - h, irreducible=adim == (n - 1) ** 2)
    if basis_output:
        data["algebra_basis"] = mat_basis
    return data


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON containing rows or a list of letter rows")
    parser.add_argument("--full-core", action="store_true", help="List explicit core transformations")
    parser.add_argument("--verify-trace", action="store_true", help="Cross-check the cut method")
    parser.add_argument("--basis", action="store_true", help="Print exact spanning transformations")
    args = parser.parse_args()
    value = json.loads(args.input.read_text(encoding="utf-8-sig"))
    rows = value.get("rows", value) if isinstance(value, dict) else value
    if isinstance(rows, dict):
        rows = list(rows.values())
    print(json.dumps(audit(rows, args.full_core, args.verify_trace, args.basis), indent=2))


if __name__ == "__main__":
    main()
