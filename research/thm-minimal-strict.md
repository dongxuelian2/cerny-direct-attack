---
id: T-MINIMAL-STRICT
status: proved
statement: "For every n≥3 the maximum size M(n) of an inclusion-minimal synchronizing alphabet satisfies n≤M(n)≤2n−3. The upper bound requires no connectivity hypothesis."
requires: [D-DELETION-KERNELS, T-MINIMAL-ALPHABET, L-ROOTED-CLIQUES]
---

# Excluding equality in the general dimension bound

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[T-MINIMAL-ALPHABET](thm-minimal-alphabet.md) and
[L-ROOTED-CLIQUES](lem-rooted-cliques.md)

The lower example is in the linear bound. Suppose $m=2n-2$ for a
minimal alphabet. Since $m\le n+h-2$ with $h$ the size of its sink,
the state digraph is strongly connected.

The [rooted subalphabet theorem](thm-rooted-two.md) gives another
proof by taking at most $n-1$ labels on a tree. The direct proof
below uses only the original dimension bound and rooted nesting.
The [stationary cuts](thm-cut-alphabet.md) improve the coefficient
and give a strictly smaller integer bound from order six.

## Every tree and every ordering

Choose any directed spanning tree oriented toward its root and let
$B$ be its labels. The dimension bound gives
$m\le |B|+n-\dim W(B)$. Thus every tree has $n-1$ different labels
and $\dim W(B)=1$. More generally, adding **any** one further letter
$a$ gives $\dim W(B\cup\{a\})\le2$ by the same bound. The minimum
images for $B$ are all the same set $I$, since their indicators are
proportional. Each letter of $B$ permutes $I$, which must therefore
equal the sink of $B$ by the rooted clique lemma. In particular $I$
contains the chosen root and $|I|\ge2$ by minimality.

The strict chain in the alphabet theorem takes $n-1$ steps from this
line to the full space, so it is a complete flag invariant under $B$.
All permutation letters in $B$ commute. Indeed each preserves every
one-dimensional orthogonal difference of consecutive flag spaces,
including the initial line, and acts by a sign on it.

In a strongly connected digraph any tree already directed toward
one root on a subset extends to a spanning tree with that root.
At each remaining vertex choose an edge decreasing the distance to
the given subtree. Thus all the preceding conclusions apply also to
labels forced by such partial trees.

## The possible letters

A letter cannot contain a directed path on three distinct vertices,
or two distinct nonloop arcs to the same target, since that would give
a repeated tree label. Its nonloop arcs therefore lie on disjoint
pairs, each supporting a single arrow or a transposition. If a
transposition occurs, no other pair can occur in this letter.
Indeed let $u\to v$ be an arc on another pair. Take a simple path
from the transposition pair to $\{u,v\}$, starting at its last visit
to the first pair and ending at its first visit to the second.
Orient the transposition toward the start of the path and include
$u\to v$. This gives a tree toward $v$ using the letter twice.

Thus each letter is either a single transposition or an idempotent.
The identity is dispensable. Two different transpositions sharing a
point could be oriented to form a tree on three points, contradicting
commutation. So the transpositions form a matching. On the sink $I$
of any tree alphabet every idempotent fixes all points, and the only
remaining moves are these disjoint transpositions. As $I$ is strongly
connected with at least two points, it consists exactly of one
matched pair. Taking each vertex as root shows that the matching
covers $Q$.

## The bridge at a leaf

For any matched pair $x,y$ write $c$ for its transposition. Every
tree toward $y$ uses $c$, since its sink must be $\{x,y\}$.
There is no path from $x$ to $y$ avoiding $c$. Such a simple path
would extend to a tree without $c$, whose only possible nonloop
arcs start at $x,y$, both already in the path. The same holds in
the other direction.

Consequently the undirected edge $xy$ is a bridge, including the
assertion that no other letter crosses it. To see this, remove $c$.
Every remaining nonloop arc belongs in the full digraph to a simple
directed cycle. A cycle using $c$ and a remaining arc would provide
a path between the matched points avoiding $c$. Hence every remaining
arc stays within a strong component after removal. There must be
exactly two components, connected in the original digraph by $c$.

Contract the connected components left after removing all matching
edges from the underlying graph. The result is a tree, since every
removed edge was a bridge. The degree of each contracted vertex is
the number of its states, since each state is matched exactly once.
A leaf therefore consists of a single state $x$. Only its transposition
$c$ moves $x$, say to $y$. There is a letter $a$ sending $y$ to a
state $z\notin\{x,y\}$ by strong connectivity and $n\ge3$.

Take a tree toward $x$ with label set $B$. Its unique minimum image
is $\{x,y\}$ and $c\in B$, so $a\notin B$. By nestedness and invariance,
$W(B\cup\{a\})$ contains the indicator rows of

$$
 \{x,y\},\qquad \{x,z\},\qquad \{y,z\},
$$

by applying $a$ and then $c$ to the first row. These three rows are
independent over the reals, contradicting the dimension bound two.
This excludes equality.
