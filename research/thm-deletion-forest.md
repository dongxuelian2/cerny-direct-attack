---
id: T-DELETION-FOREST
status: proved
statement: "In a minimal n-state alphabet choose an edge e_a of G_a with least full merging length d_a. Every shortest merger starts with a, and e_a∉G_b for b≠a with d_b≥d_a. Thus |Σ|≤binom(n,2). For any set T of complete multipartite deletions the e_a for a∈T form a forest, χ(⋃_{a∈T}G_a)≥|T|+1, and every word omitting T has rank ≥|T|+1. If all deletions qualify, |Σ|≤n−1 and every letter has rank ≥|Σ|."
requires: [D-DELETION-KERNELS, L-DELETION-GRAPHS]
---

# Witness edges and compatible partitions

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and [L-DELETION-GRAPHS](lem-deletion-graphs.md)

## Ordering the edges

Write $\mu(e)$ for the minimum length of a merger of a distinct pair
under the full alphabet. Each $G_a$ is nonempty. Choose $e_a$ to minimize
$\mu$ on its edges and set $d_a=\mu(e_a)$. If a shortest merger started
with $b\ne a$, the pair $e_ab$ would still be an edge of $G_a$ with
a shorter merger. Hence every shortest merger starts with $a$.

Suppose $b\ne a$ and $e_a\in E(G_b)$. Its first step by $a$ preserves
an edge of $G_b$, so $d_b\le d_a-1$. This strict comparison deals also
with ties. The $e_a$ are all distinct. In particular
$|\Sigma|\le\binom n2$, sharpened by the
[linear bound](thm-minimal-alphabet.md). Restricting the same
triangular test to missing labels gives a
[dimension bound for preserved graphs](lem-deletion-graph-span.md).

## The partition action

$G_a$ is complete multipartite precisely when $\mathcal P(B_a)$ is a
singleton. Indeed its parts must be the colour classes of every optimal
colouring, since vertices in different parts require disjoint palettes.
The converse follows from the edge test. Denote this partition by $P_a$.
Each $b\ne a$ permutes its parts. More generally this characterizes
the full endomorphism monoid of a complete multipartite graph. The images
of distinct parts occupy disjoint nonempty sets of parts, so each occupies
exactly one. A map inside each assigned target part can be arbitrary.

For a set $T$ of such indices let $P_T$ be their common refinement,
using the one-part partition for $T=\varnothing$. Its parts are the
realized tuples of labels $(P_a(x))_{a\in T}$. The union $H_T$ is complete
multipartite on these parts. Every word omitting $T$ acts on the realized
tuples by coordinate permutations. It therefore has rank at least
$|P_T|$. This description permits several states with one tuple.

## The forest and the equality case

Order $T$ by nondecreasing $d_a$, breaking ties arbitrarily. The endpoints
of $e_a$ lie in distinct $P_a$-parts, while every earlier edge lies
inside a part of $P_a$. Thus $e_a$ joins distinct components of the earlier
forest. The same proof works after identifying all vertices of each
$P_T$-part, since each $P_a$ descends to that quotient. Consequently

$$
  |T|+1\le |P_T|=\chi(H_T)\le r(\Sigma\setminus T).
$$

If equality holds at the left, the projected forest is a tree.
For the last index $a$, deleting its edge leaves two components each
contained in a single $P_a$-part. Hence $r_a=2$ and the parts are exactly
the two sides of that cut, lifted to $Q$. In particular at
$|\Sigma|=n-1$ with all graphs complete multipartite the tuple code
is injective, and each last index in a permitted ordering has two parts.

Taking $T=\Sigma$ and then $T=\Sigma\setminus\{b\}$ gives the two claimed
bounds when every graph qualifies. Both are sharp together. On
$\{0,\ldots,n-1\}$ use the $n-1$ letters $i\mapsto0$ fixing the other
states, one for each $i>0$. The product resets, and deleting $i$ leaves
parts $\{i\}$ and $Q\setminus\{i\}$. Each letter has rank $n-1$.
In the general case taking $T$ to be the qualifying letters absent
from $w$ gives the stated word bound.

At equality the [rigidity theorem](thm-deletion-rigidity.md) classifies
the all-singular case and counts necessary permutation letters under
strong connectivity. [One exceptional graph](ex-deletion-one-exception.md)
already invalidates that count.
