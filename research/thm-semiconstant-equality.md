---
id: T-SEMICONSTANT-EQUALITY
status: proved
statement: "A strongly connected minimal synchronizing alphabet of n permutations and semiconstants on n states has only units as singular letters. For n≥3, n≠4, these alphabets are exactly tree edge transpositions on each permutation orbit and one unit from each orbit to the next in a single directed cycle. All orbits have size ≥2. In each orbit the incoming target equals the outgoing source or is a nonleaf. With k≥2 orbits of sizes m_i the reset threshold is ≤n−1+∑ binom(m_i,2) for n≠4. With one orbit it is ≤(n−1)² for n≠4."
requires: [D-DELETION-KERNELS, L-SEMICONSTANT-SPLIT, L-SEMICONSTANT-GRAPH, T-SEMICONSTANT-ALPHABET, T-TRANSPOSITIONS]
---

# Trees joined in a directed cycle at equality

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-SEMICONSTANT-SPLIT](lem-semiconstant-split.md),
[L-SEMICONSTANT-GRAPH](lem-semiconstant-graph.md),
[T-SEMICONSTANT-ALPHABET](thm-semiconstant-alphabet.md) and
[T-TRANSPOSITIONS](thm-transpositions.md)

Let $O_i$ be the permutation orbits. A unit $x_i\to y_{i+1}$
goes from $O_i$ to $O_{i+1}$ in cyclic order. With one orbit
the one unit has $x_1\ne y_1$ as usual. The criterion in the
statement refers to the degree of $y_i$ in its own tree.

## One orbit

Take a minimal transitive set of permutation letters. If it has
$n-1$ elements, they are tree transpositions and there is one
semiconstant by the alphabet proof. Otherwise equality in the
one-orbit calculation of that proof requires $n=4$. With the
chosen permutations and **any** single semiconstant the conjugate
graph must then have two components of size two. Its moves stay
inside these components, so the semiconstant has just one source.

Suppose we have tree transpositions and one semiconstant $A\to y$.
If $|A|\ge2$, root the tree at $y$ and cut the parent edge of a
deepest source. There are sources on both sides. The permutations
left generate the independent symmetric groups on the two sides.
The side of $y$ has an internal move, whose translates connect
all its points, and the other side has a move into it. The graph
criterion gives synchronization after the deletion, a contradiction.
Thus there is only one source.

## Several orbits

By the alphabet proof there are $k$ singular letters and the full
permutation group acts as the product of symmetric groups on the
orbits. This includes the possible simultaneous flip at $n=4$.
Every cross-orbit move has the entire ordered product among its
translates. Every internal move has all ordered pairs of distinct
points of its orbit.

One semiconstant cannot have sources in two different orbits.
Indeed both moves go to the same target orbit $J$. Take a shortest
orbit path from $J$ to the nearer of the two source orbits, allowing
a path of length zero. Close a cycle with the corresponding move
and attach the other source orbit by its move into $J$. The path
avoids that other source orbit by shortestness. Complete this to
a cycle with a forest feeding into it. As in the alphabet proof
these $k$ moves suffice with the permutation letters, including
the case of a loop cycle by the internal move observation. They
use at most $k-1$ singular labels, a contradiction.

Every orbit needs a move leaving it by strong connectivity. With
$k$ labels there is exactly one per source orbit, so the orbit
digraph is a single directed cycle.

Assume first that all permutation letters are tree transpositions.
If two sources in one orbit have the same outgoing label, cut any
edge on the tree path between them. Both new orbits have a move
into the next orbit. The incoming move hits one of the two, giving
a cycle with the other new orbit feeding into it. Independent
symmetric groups still act on the new orbits. This would synchronize
after the cut. Every singular letter is therefore a unit.

In the remaining case $n=4$, $k=2$, there is a simultaneous flip
and an individual flip. If some semiconstant has two sources,
deleting the individual flip still leaves all four directed arcs
from its source orbit to the other one by simultaneous translation.
The cycle argument again gives synchronization. This proves the
unit assertion in all cases.

## Testing a cut of a permutation tree

For tree transpositions and one unit per orbit on the directed cycle,
strong connectivity and synchronization follow from the cycle
argument, including the single-orbit case. Removing the unit of an
orbit leaves that orbit closed with only permutations on it. Its
size is at least two.

Cut a tree edge in $O_i$. If $y_i$ and $x_i$ stay on the same
side then the other side is separated from the rest of the state
digraph in both directions. Otherwise the side of $y_i$ is closed
with only permutations acting inside it. This prevents a reset
unless that side is a singleton. In the singleton case all points
reach this vertex in the conjugate graph, following the broken
cycle from the side of $x_i$. Thus the deletion synchronizes exactly
in this last case. Such a cut exists precisely when $y_i$ is a leaf
different from $x_i$. This proves both necessity and sufficiency
of the degree condition. In particular a star with the target at
its centre attains $n$ letters for all $n\ge3$.

## Original word lengths

For one orbit use the transposition theorem. For $k\ge2$ start
with the singleton $\{y_1\}$ and work backwards, filling
$O_k,O_{k-1},\ldots,O_1$ in order. During the step for $O_i$ the
target $y_{i+1}$ is present. If $j<m_i$ points of $O_i$ are
currently present, make $x_i$ absent by bringing a nearest hole
to it along tree edges. This uses at most $j$ swaps since every
point on the path before the first hole was occupied. Take the
preimage under $x_i\to y_{i+1}$ to gain a point. Other orbits
are unchanged. There are $n-1$ gains and the swap counts in one
orbit sum to at most $\binom{m_i}{2}$. Thus

$$
 \operatorname{rt}\le n-1+\sum_i\binom{m_i}{2}\le(n-1)^2
$$

since $k\ge2$ and $m_i\le n-2$. This proof uses the actual edge
transpositions. The simultaneous flip and the other four-state
exceptions are covered separately by the
[finite checks](calc-semiconstant-alphabets.md).
