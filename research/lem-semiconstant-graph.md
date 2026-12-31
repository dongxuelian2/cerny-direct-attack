---
id: L-SEMICONSTANT-GRAPH
status: proved
statement: "For permutations and semiconstants A→y let Γ have arcs xg→yg for every x∈A and every element g of the permutation group. Put F(x) equal to the set of terminal strong components reachable from x in Γ. A pair pq is a kernel edge iff F(p) and F(q) are disjoint. The minimum rank equals the number of terminal components. If the state digraph is strongly connected, every component of Γ is terminal."
requires: [D-DELETION-KERNELS, L-DELETION-GRAPHS, L-SEMICONSTANT-SPLIT]
---

# Reachable terminal components describe the whole kernel graph

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-DELETION-GRAPHS](lem-deletion-graphs.md) and
[L-SEMICONSTANT-SPLIT](lem-semiconstant-split.md)

This is the conjugate graph of the split units. For the classical
strongly connected criterion see [Rystsov and Szykuła, Section 4](https://arxiv.org/pdf/2307.01302)
and the repository's [unit extension theorem](thm-permutation-unit.md).
Here we need its edge information even after a deletion disconnects
the state digraph.

Every permutation acts by an automorphism of $\Gamma$. It therefore
applies the same permutation of terminal components to both reachable
sets $F(p),F(q)$. Every semiconstant moves a point along an arc or
fixes it, so its new reachable set is contained in its old one. Thus
disjointness persists, and such a pair cannot merge.

If two points reach the same terminal component, they reach a common
vertex $z$. After splitting, an arc $xg\to yg$ can be implemented
as a unit by conjugating $x\to y$ with $g$. Inverses exist as words
in the permutation letters. Move the first point along a path to $z$.
The other either merges with it or stays fixed. In the latter case
move the other to $z$ by a simple path, fixing $z$. The splitting
lemma transfers the merger. This argument gives no bound on the
length of a conjugation.

Representatives of the terminal components are a clique by the pair
test. Colour each state by any one terminal component it reaches.
The kernel graph identity for clique and chromatic numbers gives
the rank formula. In particular synchronization holds precisely when
$\Gamma$ has one terminal component. The graph is complete multipartite
exactly when each $F(x)$ is a singleton. If $x$ can reach two terminal
components, their representatives are adjacent but both can merge
with $x$.

The union of terminal components is closed under permutations and
semiconstants. Strong connectivity of the state digraph makes this
union all of $Q$. For a strongly connected synchronizing alphabet,
$\Gamma$ is therefore strongly connected. Its split automaton is
completely reachable. For any nonempty $S$ use arcs decreasing
distance to $S$ from all exterior points, applied as conjugated
units in decreasing order of distance. This sends the whole state
set onto $S$ while fixing $S$.

Every assertion applies afresh to any deletion, recomputing the
permutation group when a permutation is removed. The
[alphabet bound](thm-semiconstant-alphabet.md) counts labels of
arcs and generators of this group together.
