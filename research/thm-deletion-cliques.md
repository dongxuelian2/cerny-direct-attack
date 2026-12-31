---
id: T-DELETION-CLIQUES
status: proved
statement: "In a synchronizing DFA take any collection of subalphabets whose mergeable pairs merge within h letters of their own alphabet. Let H be the intersection of their kernel graphs, complete for the empty collection. For e∈binom(Q,2) let k(e) be the largest H-clique size through e, or 1 for a nonedge. For any weighted pair cover (U,w_U,d_U) as in T-PAIR-RETURN-COVER, rt≤(n−1)h+∑_U w_U(d_U+1)(max_{e∈U} k(e)−1). Under strong connectivity one can cap each k(e) by the largest j for which the j-clique indicators of H span ℝⁿ, adding (n−1)² to the bound."
requires: [D-DELETION-KERNELS, L-DELETION-GRAPHS, T-PAIR-RETURN-COVER]
---

# Charging only pairs that belong to large common cliques

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-DELETION-GRAPHS](lem-deletion-graphs.md) and
[T-PAIR-RETURN-COVER](thm-pair-return-cover.md)

For each chosen subalphabet $B$ let $h_B$ be the largest finite
merging length in $B$, or zero if it merges no pair. One always has
$h_B\le\binom n2-|E(G(B))|$ by following a shortest finite merger.
Choose any $h\ge\max_B h_B$, with $h=0$ allowed for the empty collection.
The collection can consist of all eligible single-letter deletions,
or can include their intersections.

## A graph filtration

Let $J_i$ have edges $e$ with full merging length $\mu(e)\ge i$,
for $i\ge1$. Thus $J_1$ is complete. Every letter maps $J_i$
homomorphically into $J_{i-1}$ for $i\ge2$. In particular it maps
each clique injectively. For $i>h$ one has $J_i\subseteq H$ since
a finite merger under any chosen restriction is a full merger.

For $2\le j\le n$ put $t_j=\max\{i:\omega(J_i)\ge j\}$. Every $j$-set
can be compressed in at most $t_j$ letters, by merging its fastest
pair. Summing over decreasing sizes gives
$\operatorname{rt}\le\sum_{j=2}^n t_j$. For every $i\le t_j$ there is
a pair of distance **exactly** $i$ in a $j$-clique of $J_i$. Start
at $t_j$, where some edge of a $j$-clique has that distance by
maximality. Carry the clique along a shortest merger of this edge.
The homomorphisms preserve its size until the last step, and the
chosen edge has the required distance at each step.

For $i>h$ these pairs have $k(e)\ge j$. Each cover member $U$ accounts
for at most $d_U+1$ distinct distances. With $k_U=\max_{e\in U} k(e)$
this proves

$$
 t_j\le h+\sum_{U:k_U\ge j}w_U(d_U+1).
$$

Summation gives the claimed bound. In particular with $N=\binom n2$
and the singleton cover it suffices that $h=o(n^2)$ and
$\sum_e (k(e)-1)=o(n^3)$. This condition allows a quadratic number
of edges in $H$. With the cover by components from the
[incidence theorem](thm-pair-incidence.md), charge each component
only up to its largest common clique size.

## Spanning at every vertex

Assume strong connectivity. Let $s$ be the largest $j$ for which the
indicators of $j$-cliques of $H$ span $\mathbb R^n$. The singleton
indicators ensure $s\ge1$. If $t_j>h+n-1$, start at any $j$-clique
of $J_{t_j}$. By the homomorphisms every word through length $n-1$
takes its indicator row to the indicator of a $j$-clique of $H$.
These rows span $\mathbb R^n$. Indeed the full orbit span contains
$j$ times every coordinate row, by resetting and routing to each
target. The spans through successive lengths start at dimension one
and grow strictly until invariant. Hence $j\le s$. This proves the
capped estimate by charging $h+n-1$ for each size and using the cover
only for $j\le s$.

In particular, if a chosen $B$ has $r(B)\ge2$, then $s<r(B)$.
Each $r(B)$-clique would meet every class of one fixed minimum kernel
of $B$ exactly once. Its indicator satisfies the resulting nontrivial
class-difference equation. Larger cliques are excluded by the same
colouring. Thus every set of size at least $r(B)$ compresses within
$h+n-1$ letters in this setting.
