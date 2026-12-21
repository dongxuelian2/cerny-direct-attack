---
id: L-HALF-PATH
status: proved
statement: "At the half-integral cut (FB11) with 2m−1 nonisolates and compatible (s+1)-set B at m+1, the forest at G=P_{2m−2} has m−1 edges on m vertices of B outside the isolated set. The last pairs share a path of length at least two."
requires: [L-COMMON-FOREST, L-TRANSPORT-EXPANSION, L-TWO-MASSES]
---

# The common path at the half-integral cut

[Route](main-budgets.md) · Uses [L-COMMON-FOREST](lem-common-forest.md), [L-TRANSPORT-EXPANSION](lem-transport-expansion.md), [L-TWO-MASSES](lem-two-masses.md)

Assume (FB11) in its stated setting, including $|X|=2m-1$,
and a compatible $(s+1)$-set $B$ at $t=m+1$. In (IC8) take
$i=0$ and $G=P_{2m-2}$. Thus $F=B$ and $H=Q\setminus B$.
All $J$ belong to $B$, since they are isolated in $G_{m+1}$ and
$B$ has maximum size there. They are also isolated in $G$.
The forest has $k=m-1$ edges on $k+1$ vertices $B\cap X$,
so it is a tree there. Fix this tree once and call it $\mathcal T$.
The vertices are states in $B\cap X$ and the edges are states
in $X\setminus B$. The incidences used in its construction are
pairs in $P_{2m-2}$.

For a row $Y$ through $m+1$ let $R_Y=(B\cap X)\setminus Y$.
By (FT1), whenever $Y$ contains $J$, $R_Y$ is a nonempty
connected vertex set and
$$
       Y=J\ \cup\ ((B\cap X)\setminus R_Y)
                \cup\ E(\mathcal T[R_Y]).                       \tag{FT2}
$$
A single missing vertex is a one-vertex subtree. All rows through
$m$ contain $J$ since $\alpha(G_m)=s$ and $J$ is isolated there.
For any original letter $f$, (IC9) and (FT1)'s fractional
consequence also make the edges in $Qf\setminus B$ a connected
subtree when nonempty. Thus the rows and all letter images
are constrained on the **same** tree.

Call a pair of vertices of $\mathcal T$ critical if it first
appears together at $m+1$. At least one such pair exists:
$B$ is unique at $m+1$ by (LB4), and every point of $J$
has already occurred with all other points at $m$. For each
critical pair take its tree path. Then
$$
 \boxed{\text{The intersection of all critical paths is a path }
          [a,b]\text{ of length at least two, with }a,b
          \text{ themselves critical.}}                         \tag{FT3}
$$

**Proof.** Every $R_Y$ through $m$ contains at least one end of
every critical path. Two disjoint paths would force the same
edge of the connecting path into every $R_Y$ as an internal
edge. Its endpoints would never occur in an ordinary row,
contrary to $U_m=Q$. Hence the paths intersect pairwise.
Pairwise intersecting subtrees of a tree have a common vertex:
root the tree and take the deepest of the vertices closest to
the root in each subtree. For any other subtree the two closest
vertices are ancestors of an intersection point, so the deeper
one belongs to both. Applying this also with any one $R_Y$
shows that each $R_Y$ meets the common intersection.

The intersection is a path. A singleton would be omitted in
every row through $m$. For a path $[a,b]$ of positive length,
each $R_Y$ contains an end of some critical path containing
$[a,b]$, and meets $[a,b]$. Hence it contains $a$ or $b$.
This makes $a,b$ critical. Length one would give a triangle
in $G_m$ consisting of $a,b$ and the state indexing their
tree edge, since its incidences are already in $P_{2m-2}$.
This proves (FT3).

**A rank consequence.** Let $l$ be the number of edges of $[a,b]$.
Orient every off-path edge away from this path and pair it with
its child vertex. On every ordinary row through $m$ these
$k-l$ pair sums are one because a child in $R_Y$ brings its parent
with it, and the edge belongs to $Y$ exactly in that case.
On the $2l+1$ path vertices and edge states the row selects
$l$ points, independent on the cycle formed by the incidence
path and the closing pair $a,b$. In particular
$$
   \operatorname{rank}\{\chi_{Su}:|u|\le m\}\le k+l+1.           \tag{FT4}
$$
Indeed the off-path choices use $k-l$ affine coordinates,
the path uses at most $2l$, and $J$ is fixed. The case $l=k$
also has the strict rank loss (FB9). These are equalities of
coordinates on actual rows. The path directions and branch
choices still have to be realized by one alphabet.

**The opposite rank uses the longest path.** Let $l^*$ be the
largest length of a critical path. For each such path of length
$r$, the incidence path and the closing edge form an odd cycle
on $2r+1$ states in $G_m$. The other $k-r$ edges of the tree
can each be paired with their child away from this path. These
pairs, the half-weight cycle edges and singleton labels on $J$
give a cover of cost $s+1/2$, optimal by (FB11). Its incidence
rank is $|J|+2r+1+k-r$, since the edge matrix of an odd cycle
is nonsingular. Thus $b_m\le k-l^*$, and, writing $R_m$ for
the ordinary rank in (FT4),
$
                 \boxed{R_m+b_m+(l^*-l)\le 2m-1.}               \tag{FT5}
$
This refines (IR3) by the spread of the critical path lengths.

At least one critical closing edge has merging distance exactly
$2m-1$. Indeed the matching of size $k$ in $P_k$ partitions
$Q$ into $s+1$ blocks including singletons. The rows from $B$
can stay transversals for at most $k$ steps, by strict affine
growth in dimension $k$. Exiting or colliding by step $k+1$
gives $c(B)\le2k+1$. Compatibility forces $c(B)\ge3m-(m+1)$,
the same number. The attaining pair must first appear at $m+1$
and therefore lies in $X$. Its odd cycle and child pairs already
give the preceding cover in $P_{2m-1}$. Consequently
$\beta_{2m-1}=s+1/2$, and $d_{2m-1}\le k-r$ for each critical
path of length $r$ with this merging distance.
