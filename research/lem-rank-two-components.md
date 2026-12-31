---
id: L-RANK-TWO-COMPONENTS
status: proved
statement: "For the ordered tree of L-RANK-TWO-TREE with k=n−1, let h count the initial pairwise disjoint edges. If h=1 every edge after E₀ joins a new vertex to an endpoint of E₀. If h≥2 the forest before E_{k−1} has E₀ and E₁ in different components. On one of the two components aₖ preserves signs, and on the other it interchanges signs."
requires: [D-DELETION-KERNELS, L-RANK-TWO-TREE]
---

# Which components are joined last?

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and [L-RANK-TWO-TREE](lem-rank-two-tree.md)

Call a vertex new at the first edge where it occurs. Its first
index is the index of that edge. When $a_i$ takes $E_{i-1}$ to
$E_i$ for $1\le i<k$, any old endpoint of $E_{i-1}$ has first
index $j<i-1$. Its image has first index at most $j$, since
$a_i$ preserves $H_j$ and that endpoint lies on an edge of
$H_j$. Thus the number of new vertices per tree edge never
increases. It starts with two for $h$ edges, then equals one
for a possibly empty interval and ends with zero for exactly
$h-1$ edges. This count uses $n=k+1$ vertices.

If $h=1$, the old endpoint of $E_1$ lies on $E_0$ and the old
endpoint of each next edge is its image under the next letter.
These letters preserve $E_0$. This proves the first assertion.

## The last joins

Suppose $h\ge2$. Just before the $h-1$ final joins there are
$h$ components, each containing one initial edge. Label each
component by the minimum first index among its vertices. These
labels are $0,\ldots,h-1$. At each join the smaller label of
the two components survives.

Consider a join by $E_i$ and the next one by $E_{i+1}$.
The letter $a_{i+1}$ preserves $H_{i-1}$, so takes each component
just before $E_i$ into a single component of that same forest.
The target label is at most the source label, since $a_{i+1}$
preserves $H_j$ for every $j<i$ and one can use a vertex of
least first index. The target label can only decrease further
upon adding $E_i$.

It follows that the larger label in the next join is at most
the larger label in the current join. In fact it is strictly
smaller since the current larger label has just disappeared.
There are $h-1$ joins and only $h-1$ positive labels. Hence
the final join has labels zero and one. In particular $E_0$
and $E_1$ belong to different components just before that join.

## The last letter

For either value range of $h$, the forest $F_{k-2}$ before
$E_{k-1}$ has two components. The letter $a_k$ preserves the
opposite-sign condition on each edge of this forest. Thus
on each component separately it either preserves the sign
of every vertex or changes the sign of every vertex. This
also applies to a singleton. Since the last tree edge is taken
to $E_k$ with equal signs, precisely one component changes
signs. The [support theorem](thm-rank-two-support.md) uses this
distinction even when the two components have different sizes.
