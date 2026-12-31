"""Directed permutation words, integer sign extraction and cut controls."""
from itertools import combinations_with_replacement, permutations, product
from math import comb

from direct_attack.check_deletion_kernels import dim, distance, family, sink, stars


def compose(p, q):
    return tuple(q[x] for x in p)


def norm2(y):
    return sum(x*x for x in y)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def push(row, g):
    out = [0]*len(g)
    for x, q in enumerate(g):
        out[q] = row[x]
    return tuple(out)


def group_words(n, letters):
    words = {tuple(range(n)): ()}
    queue = list(words)
    for u in queue:
        for i, a in enumerate(letters):
            w = compose(u, a)
            if w not in words:
                words[w] = words[u] + (i,)
                queue.append(w)
    return words


def column_basis(x, words):
    cols = []
    paths = []
    for perm, word in words.items():
        y = compose(perm, x)
        if dim(cols+[y]) > len(cols):
            assert len(word) < len(x)
            cols.append(y)
            paths.append(word)
    return tuple(map(sum, zip(*cols))), paths


def contract(z, short):
    """Greedy convex contraction, retaining exact dyadic numerators."""
    n = len(z)
    row = z
    scale = 1
    steps = []
    while norm2(row)*n**4 > scale**2:
        before = norm2(row)
        g = min(short, key=lambda p: dot(row, push(row, p)))
        steps.append((row, g))
        moved = push(row, g)
        delta = norm2([a-b for a, b in zip(row, moved)])
        row = tuple(a+b for a, b in zip(row, moved))
        assert norm2(row) + delta == 4*before
        assert norm2(row) < 4*before
        scale *= 2
        assert len(steps) <= 128
    return steps


def literal_extension(z, steps, x, basis, words, letters):
    # Unroll the convex combination backwards. Choose the larger evaluation.
    y, suffixes = basis
    prefix = ()
    for row, g in reversed(steps):
        y1 = compose(g, y)
        if dot(row, y1) > dot(row, y):
            y = y1
            prefix = words[g]+prefix
    assert dot(z, y) >= 0
    n = len(x)
    f = tuple(i for i, t in enumerate(z) for _ in range(t+1))
    changes = []
    for suffix in suffixes:
        u = f
        for i in prefix+suffix:
            u = compose(u, letters[i])
        changes.append(sum(compose(u, x))-sum(x))
    assert sum(changes) == dot(z, y) and max(changes) > 0
    assert len(prefix) <= len(steps)*2*n


def actions(n):
    states = tuple(range(n))
    generators = list(permutations(states))
    columns = [x for x in product(range(2), repeat=n) if 0 < sum(x) < n]
    defects = [z for z in product(range(-1, n), repeat=n) if not sum(z) and any(z)]
    ys = [y for y in product(range(3), repeat=n) if min(y) != max(y)]
    transitive = tests = signs = 0
    max_steps = 0
    for a, b in combinations_with_replacement(generators, 2):
        letters = (a,) if a == b else (a, b)
        if len(sink(n, letters)) < n:
            continue
        words = group_words(n, letters)
        assert {p[0] for p in words} == set(states)
        transitive += 1
        short = [p for p, w in words.items() if len(w) <= 2*n]
        for y in ys:
            # E is the centered squared norm multiplied by n.
            E = n*norm2(y)-sum(y)**2
            D = max(2*(norm2(y)-dot(y, push(y, g))) for g in short)
            k = len(set(y))
            assert 2*n*D >= E or (128*n*n*D)**2*k**3 >= 2*n*E**2
            tests += 1
        bases = {x: column_basis(x, words) for x in columns}
        for z in defects:
            steps = contract(z, short)
            max_steps = max(max_steps, len(steps))
            for x in columns:
                if dot(z, x) < 0:
                    literal_extension(z, steps, x, bases[x], words, letters)
                    signs += 1
    print(f"n={n} actions={transitive} rows={tests} negative={signs} depth={max_steps}")


def crossing_formula(n):
    """All cuts, all outer permutations and every intervening cut stabilizer."""
    Q = set(range(n))
    perms = list(permutations(range(n)))
    count = 0
    for bits in range(1, (1 << n)-1):
        S = {x for x in Q if bits >> x & 1}
        T = Q-S
        stable = [u for u in perms if {u[x] for x in S} == S]
        for w in perms:
            A = {x for x in S if w[x] in T}
            B = {x for x in T if w[x] in S}
            for u in stable:
                lost = sum(u[w[x]] in B for x in A) + sum(u[w[x]] in A for x in B)
                assert sum(w[u[w[x]]] in T for x in S) == 2*len(A)-lost
                count += 1
    print(f"n={n} crossings={count}")


def direct_reset(n, rows):
    # Forward subset BFS with no 16-state certificate format restriction.
    width = 4
    tables = []
    for row in rows:
        chunks = []
        for i in range(0, n, width):
            tab = [0]
            for x in row[i:i+width]:
                tab += [v | (1 << x) for v in tab]
            chunks.append(tab)
        tables.append(chunks)
    front = {(1 << n)-1}
    seen = set(front)
    depth = 0
    while front:
        depth += 1
        new = set()
        for state in front:
            for chunks in tables:
                S, out = state, 0
                for tab in chunks:
                    out |= tab[S & 15]
                    S >>= width
                if out.bit_count() == 1:
                    return depth, len(seen)
                if out not in seen:
                    new.add(out)
        seen.update(new)
        front = new
    raise AssertionError("No reset found")


def layers(m):
    n = 4*m
    a = tuple((i+4) % n for i in range(n))
    p, q = (tuple(i ^ j if i < 4 else i for i in range(n)) for j in (1, 2))
    c = tuple((0 if i >= n-4 else i // 4)*4 + (2, 1, 0, 0)[i % 4] for i in range(n))
    A = (a, p, q, c)
    assert n-len(set(c)) == m+3 and len(sink(n, A[:3])) == n
    assert family(A) <= (m-1)**2+5 and min(map(len, stars(n, A))) >= m-1
    rt, seen = direct_reset(n, A)
    if n <= 16:
        assert distance(n, A) == rt
    word = (c,)+((a,)*(m-1)+(c,))*(m-2)+(p, q, c, q, c)
    image = tuple(range(n))
    for g in word:
        image = compose(image, g)
    assert len(set(image)) == 1 and rt == len(word) == (m-1)**2+5
    print(f"columns={m} n={n} rt={rt} earlier={seen}")


def adjacent():
    # The crossing lower bound h^2 is attained by exchanging two intervals.
    for h in range(1, 41):
        n = 8*h
        word = [j for i in range(h) for j in range(4*h-1-i, 5*h-1-i)]
        order = list(range(n))
        for j in word:
            order[j], order[j+1] = order[j+1], order[j]
        assert len(word) == h*h and sum(x < n//2 for x in order[n//2:]) == h
        assert sum(i for i, x in enumerate(order) if x < n//2) == comb(n//2, 2)+h*h
    print("Adjacent cuts through h=40 passed.")


if __name__ == "__main__":
    for order in range(2, 5):
        actions(order)
    for order in range(2, 6):
        crossing_formula(order)
    adjacent()
    for columns in range(3, 7):
        layers(columns)
