---
id: T-PART-CONFLICTS
status: proved
statement: "In a synchronizing n-state DFA let rooted B permute m≥2 parts transitively, let a nonempty B-closed set omit s states and have a fibre collapsible in g≥1 letters of B. Use the domains and incompatibility of L-PART-CONFLICTS with T=g+n−1, suffix length ℓ and L≥ℓ+2T. On the remaining large domains join labels admitting incompatible choices. If this graph has tree-depth d with ℓ+(d+1)T≤L then rt=O(m(s²+n+mg log m)+m²(n+L)^(3/4)(log m)^(5/4)). With s=o(n), g=o(n/log n), ℓ=o(n^(4/3)/(log n)^(5/3)) and rt≥εn³, for some c_ε>0 the graph at L=⌊c_ε n^(4/3)/(log n)^(5/3)⌋ has an induced subgraph requiring Ω_ε(n^(1/3)/(log n)^(8/3)) vertices in every balanced separator."
requires: [D-DELETION-KERNELS, L-PART-IMPLICATIONS, L-PART-CONFLICTS, T-LOCAL-RETURNS]
---

# Choosing representatives along a forest

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-PART-IMPLICATIONS](lem-part-implications.md),
[L-PART-CONFLICTS](lem-part-conflicts.md)
and [T-LOCAL-RETURNS](thm-local-returns.md)

Let $K$ be the sink of $B$. The nonempty closed set in the
statement contains $K$. Its given collapse therefore collapses
one fibre of $K$. With $T=g+n-1$ every point of $K$ can be
forced within $T$ letters. Fix any suffix $u$ over $B$ of
length $\ell$.

At budget $L\ge\ell+2T$ form the incompatibility tests in the
domains lemma. On the remaining domains with at least three
points form a simple graph $D_L$. Join $i,j$ when **some**
pair of their choices is incompatible. One can retain all
large domains, or use the removals in that lemma. In either case
a compatible assignment on the graph suffices.

## Only one branch incurs a length charge

Tree-depth is the least height of a rooted forest on the
vertices of the graph in which the endpoints of every edge
are comparable by ancestry. Height counts vertices on a longest
root path. The empty graph on zero vertices has height zero.

Take such a forest of height $d$ with $\ell+(d+1)T\le L$.
Give each root the initial suffix $u$. At a vertex $i$ at
depth $j$ starting with depth one, the incoming word $v$
ends in $u$ and has length at most $\ell+(j-1)T$. It forces
all choices on the strict ancestors. Choose any point
$x_i$ of $Kv$ in part $i$ and prepend a word through $T$
forcing a predecessor under $v$. The result forces $x_i$ and
retains all the ancestor choices. Pass this same resulting
word to every child.

Any two comparable vertices have their choices forced by
one word of length at most $\ell+dT\le L-T$ ending in $u$.
By the [implication test](lem-part-conflicts.md)
their closures are consistent together. Incomparable vertices
have no edge and thus no incompatible choices. Restoring
any removed domains and solving the two-point implications
gives a section of cost $L$. The
[local estimate](thm-local-returns.md) proves
$$
 \operatorname{rt}
 =O\!\left(m(s^2+n+mg\log m)
       +m^2(n+L)^{3/4}(\log m)^{5/4}\right).
$$
The global selection is used only to rule out an invariant
graph on pairs of labels. A different short word may realize
each pair. No step adds the costs of different branches.

For $s=0$, bounded $g$, $\ell=O(n)$ and bounded tree-depth
at $L=O(n)$ meeting the budget inequality, this gives
$O(n^{11/4}(\log n)^{5/4})$ independently of the domain
sizes. The [block construction](ex-part-conflicts.md) has
linearly many large domains and fails the small mean loss
hypothesis of the [coverage theorem](thm-part-coverage.md).

## A separator obstruction at cubic delay

A balanced separator in a graph with $v$ vertices is a set
whose removal leaves each connected component with at most
$v/2$ vertices. If every induced subgraph has such a separator
of size at most $w$, then tree-depth is at most
$w(1+\lfloor\log_2 v\rfloor)$ for $v\ge1$. Make the separator
a chain and hang the forests of the remaining components
below it. Each subsequent component has at most half as
many vertices.

Take a sequence with fixed $\varepsilon>0$ and
$\operatorname{rt}\ge\varepsilon n^3$. Suppose $s=o(n)$,
$g=o(n/\log n)$ and $\ell=o(n^{4/3}/(\log n)^{5/3})$.
Choose
$$
 L=\left\lfloor c_\varepsilon
        n^{4/3}/(\log n)^{5/3}\right\rfloor
$$
with $c_\varepsilon>0$ sufficiently small. The first term
of the bound would be $o(n^3)$ and the second less than
$\varepsilon n^3/2$ including its absolute constant.
Eventually $L\ge\ell+2T$ and therefore
$$
 d>(L-\ell)/T-1
    =\Omega_\varepsilon(n^{1/3}/(\log n)^{5/3}).
$$
The separator estimate gives the asserted induced subgraph.
This conclusion holds for every allowed suffix and sequence
of valid removals. The graph and its incompatibility tests
are computed at the specified length $L$ throughout.

In particular constant-size balanced separators in all
induced subgraphs give a subcubic bound by taking the height
budget of order $\log n$ when $\ell=O(n)$ and $g$ is bounded.
The [finite controls](calc-part-conflicts.md) compute exact
pair budgets and compare the reduced selections with all
choices on the original domains.
