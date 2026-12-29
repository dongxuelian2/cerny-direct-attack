---
id: L-STATIONARY-CUTS
status: proved
statement: "Let a strongly connected minimal synchronizing alphabet have m letters, π be a stationary row for a positive mixture of them, R=span{π M_a} have dimension r<m and the polytope of letter probabilities preserving π have m−r+1+s facets. Then s≥0 and at least m−n+1+s facets give binary state cuts with pairwise disjoint letter groups, the coordinates vanishing on those facets. Each cut has two nonempty connected sides in the underlying undirected graph. Only its group can change membership, and two letters give opposite changes of mass under π. After deleting any one whole group there are no arcs between distinct strong components."
requires: [D-DELETION-KERNELS, L-ROOTED-CLIQUES]
---

# Vary the letter weights at a fixed stationary row

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and [the two spaces of L-ROOTED-CLIQUES](lem-rooted-cliques.md)

Write $p_a>0$ for the initial probabilities, $M_a$ for the
letter matrices and $\pi$ for the stationary probability row
of $P=\sum_a p_aM_a$. It exists, is strictly positive and is
unique since the state graph is strongly connected. For
completeness, a limit point of Cesàro averages of iterates of
a probability row is stationary. Its support is closed. If
two positive stationary rows existed, subtracting the largest
possible multiple of one from the other would give either zero
or a nonzero stationary nonnegative row of smaller support.
This proof also applies to the strongly connected restrictions
used below.

## Disjoint sets of vanishing coordinates

Put $R=\operatorname{span}\{\pi M_a:a\in\Sigma\}$ and
$r=\dim R$. Consider the polytope
$$
 \mathcal P=\{x\in\mathbb R^{\Sigma}: x_a\ge0,\quad
                  \sum_a x_a\pi M_a=\pi\}.
$$
Every point has coordinate sum one by looking at row sums.
The affine equations have rank $r$ and the point $(p_a)$
satisfies all inequalities strictly. Thus the dimension is
$m-r>0$, and the polytope is bounded.

There are at least $m-r+1$ facets, that is, faces of codimension
one in the affine hull. Indeed, discard redundant inequalities.
Each remaining inequality gives a facet by taking a segment
from the strict interior point to a point violating just
that inequality. At the crossing all other retained inequalities
are strict. In dimension $d$ at most $d$ inequalities would
leave a nonzero unbounded direction. Take a common null
direction of the linear parts if possible, or solve for all
$d$ directional derivatives to be positive if they are independent.

At a relative interior point of a facet, let $J$ be the set
of zero coordinates. These coordinates vanish on the whole
facet, since the point can move a little in both directions
within the facet. Each such set is nonempty. No coordinate
can vanish on two different facets since its zero face is
proper. Thus all the $J$ are disjoint.

## Two ways to get an invariant space

At a facet with zero set $J$, the stationary row $\pi$ is
realized by strictly positive weights on $B=\Sigma\setminus J$.
Its state graph is a disjoint union of strong components with
no arcs between them. A source component would otherwise have
positive flow out and none in. Remove source components in
turn to see the assertion.

If $B$ is strongly connected, $\pi\in W(B)$, the span of
its minimum-image indicators. Start the Cesàro averages with
a uniform row on a minimum image. Each letter maps this set
bijectively to another minimum image, so each average belongs
to $W(B)$. By uniqueness this gives the claim.
Choose any $a\in J$. By rooted nesting
$\pi\in W(B)\subseteq W(\Sigma\setminus\{a\})$.
The latter space contains every $\pi M_b$ with $b\ne a$
by invariance. It contains $\pi M_a$ as well, using
$\pi P=\pi$ with $p_a>0$. Hence the space
$$
 U_J=D(\Sigma\setminus\{a\})
$$
of minimum kernel class differences lies in $R^\perp$.
It is nonzero by minimality, and is invariant on columns
under $B$ by prefixing words defining the kernels.

If $B$ has several components, contract them in the full
undirected state graph and choose a leaf of a spanning tree.
Take the indicator column $f$ of that component. Its complement
is connected as well since removing a leaf keeps the other
components connected in the tree. We have $M_b f=f$ for $b\in B$.
If all $\pi M_a f=\pi f$, then
$U_J=\mathbb R(f-(\pi f)\mathbf1)$ again gives a nonzero
$B$-invariant column space in $R^\perp$. Otherwise this
component supplies the desired cut. Because
$\sum_a p_a(\pi M_a f-\pi f)=0$, at least two letters of
$J$ change its mass, in opposite directions.

## Counting the spaces

Consider the facets that supply no cut and take their
spaces $U_J$. In any nonempty subfamily at least one
summand is necessary in the sum. Indeed, if every summand
could be omitted, for each letter we could express the sum
by summands invariant under that letter, since the $J$ are
disjoint. This gives a nonzero full invariant space in
$R^\perp$. A reset to a nonzero coordinate of one of its
columns takes that column to a nonzero constant. Such a
reset exists by strong connectivity, while $\pi\in R$
excludes the constants.

Removing one necessary summand at a time bounds the number
of these facets by $n-r$. With $m-r+1+s$ facets the remaining
ones therefore give at least $(m-r+1+s)-(n-r)=m-n+1+s$ cuts. The
[tree construction](lem-cut-cells.md) uses the disjoint
groups and the change in mass. No genericity or independence
of the initial probabilities is required.
