---
id: T-CUT-ALPHABET
status: proved
statement: "For n≥3 the maximum size M(n) of an inclusion-minimal synchronizing alphabet satisfies n≤M(n)≤⌊(11n−13)/6⌋. In a strongly connected example with m>n letters, any stationary letter polytope of L-STATIONARY-CUTS with s facets in excess of dimension plus one satisfies 6m+4s≤11n−13."
requires: [D-DELETION-KERNELS, L-DELETION-SINK, T-MINIMAL-ALPHABET, L-STATIONARY-CUTS, L-CUT-CELLS, L-CUT-BLOCKS, L-CUT-BUDGET]
---

# A linear coefficient strictly below two

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-DELETION-SINK](lem-deletion-sink.md),
[T-MINIMAL-ALPHABET](thm-minimal-alphabet.md),
[L-STATIONARY-CUTS](lem-stationary-cuts.md),
[L-CUT-CELLS](lem-cut-cells.md),
[L-CUT-BLOCKS](lem-cut-blocks.md)
and [L-CUT-BUDGET](lem-cut-budget.md)

Let $m$ be the number of letters. First suppose the DFA is
strongly connected and $m>n$. The stationary cut lemma gives
at least $m-n+1+s$ binary cuts, where $s\ge0$ is the excess
of the facet count over dimension plus one in the polytope
of letter probabilities preserving the chosen stationary
row. Only letters in the corresponding disjoint group can
move states across each cut.
The two directions of change in stationary mass force an
identification at each isolated adjacency of singleton cells.

## Counting the vertices of the contracted tree

For any $p$ such cuts use the following counts from the
cell and block lemmas.

* The $t$ realized tuples leave $b=n-t$ extra states and
  $q=t-1-p$ extra spanning tree edges.
* At most $4q+b$ marked cells are contracted into $z\le q+b$
  core vertices. We have $z\ge1$.
* The unmarked cells are singletons. Group them along swaps
  into $u$ blocks with $e=\sum_X(|X|-1)$. Together they
  have $u+e$ points.
* Write $d$ for the number of blocks without a core neighbour,
  $d_1$ for the number of those blocks of degree one, and
  $l$ for the number of degree-one blocks with a core neighbour.
  The budget lemma gives $d+d_1+l+e\le2b+2s+1$.

Let $j$ be the number of edges between blocks in the tree
on $u+z$ vertices. At least $u-d$ different edges run from
a block to a core vertex. Hence $j\le d+z-1$.
The sum of degrees of blocks is at least $2u-l-d_1$, since
each degree-one block is counted by $l$ or $d_1$. It is at
most $u+z-1+j$, counting edges between blocks twice.
Thus
$$
 u\le l+d_1+d+2z-2 .
$$
Consequently
$$
 \begin{aligned}
 n &\le b+(4q+b)+u+e\\
   &\le 6q+4b+d+d_1+l+e-2\\
   &\le 6q+6b+2s-1 .
 \end{aligned}
$$
This proves the structural inequality.

## The alphabet bound

Use the cuts provided by the stationary lemma. Since
$b+q=n-1-p\le2n-2-m-s$, we obtain
$$
 n+1\le6(2n-2-m-s)+2s,\qquad
 6m+4s\le11n-13 .
$$
For $n\ge3$ the bound $\lfloor(11n-13)/6\rfloor$ is at
least $n$, covering $m\le n$. The
[transposition example](thm-minimal-alphabet.md)
gives the lower bound $n$.

For the general case apply the sink reduction to order
$h\le n$. The alphabet loses at most $n-h$ letters. If
$h=1$ or $2$, this gives at most $n-1$ letters originally.
For $h\ge3$ the bound at $h$ plus $n-h$ is at most the
bound at $n$ since the linear coefficient exceeds one.
This completes the proof without a connectivity assumption.

The proof is analytic. The [checks](calc-stationary-cuts.md)
test the stationary facets and the exceptional cells in
the tree conversion separately. The [shorter argument](thm-minimal-strict.md)
still gives $2n-3$ from rooted nesting alone.
