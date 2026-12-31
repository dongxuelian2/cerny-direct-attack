---
id: L-STATIONARY-FACES
status: proved
statement: "For a positive-dimensional bounded polytope in an affine subspace cut out by nonnegative coordinates and containing a strictly positive point, put s=number of facets minus dimension minus one. One can protect at most 2s facets so every proper subset of the others is exactly the set of facets containing some point. For each coordinate which can vanish one can designate a facet whose avoidance guarantees its strict positivity, using its own facet when the zero face is a facet."
requires: []
---

# Simultaneous choices of zero coordinates

[Map](main-deletion.md) · Applied to [stationary weights](lem-stationary-cuts.md)

Let the dimension be $D>0$ and the number of facets
$f=D+1+s$. Use one defining coordinate per facet, scaled to
equal one at a fixed strictly positive point. These $f$ inequalities
suffice. Indeed a minimal description obtained by discarding
redundant inequalities has only facets, by intersecting a segment
from the strict point to one violating a single retained inequality
with the corresponding hyperplane. Inequalities defining the
same facet agree after scaling, since they have the same affine
zero hyperplane and sign. Every facet occurs since a relative
interior point of it must attain equality somewhere.

For a coordinate that can vanish, its zero face lies in some
facet. To see this, take a relative interior point of the face.
A defining inequality tight there stays tight on that face by
taking small steps in both directions. Designate such a facet.
When the zero face is already a facet this choice is forced.

## Homogeneous equations on the facet coordinates

Project onto the $f$ scaled coordinates. This is injective on
the affine hull, since any direction killed by all these
coordinates would contradict boundedness. Write the projected
affine hull as $\mathbf1+V$ with $\dim V=D$. No nonzero
nonnegative vector belongs to $V$, again by boundedness.
Consequently
$$
 L=\mathbb R\mathbf1+V
$$
has dimension $D+1$, and every nonzero nonnegative $y\in L$
is a positive multiple of a feasible vector of scaled
coordinates. In fact if $y=t\mathbf1+v$ then $t\le0$ would
make $v\in V$ nonnegative and nonzero. Hence we may divide by
$t>0$.

Write $L$ as the null space of a real $s$ by $f$ matrix
of rank $s$, with columns $c_i$. These columns sum to zero,
so their nonnegative combinations fill $\mathbb R^s$.
Each $-c_i$ is a sum of other columns.

## A small set of protected facets

In dimension $s$ a finite family whose nonnegative combinations
fill the space has a subfamily of at most $2s$ with the same
property. Here is a proof by induction. Dimension zero needs
no vectors. Otherwise discard zero vectors and take an
inclusion-minimal support of a nonzero nonnegative dependence,
which exists by expressing the negative of a vector.
On that support all coefficients are positive. Its relation
space is one-dimensional, since another independent relation
would allow a perturbation until one coefficient first vanished
with some others still positive. If the support spans dimension
$k\ge1$, its size is therefore $k+1\le2k$, and it generates
its entire span by nonnegative combinations. Project modulo
this span and apply induction in dimension $s-k$. Lifts of the
selected vectors together with the support suffice, by correcting
the error in the original span.

Protect the facets in this subfamily of columns. Let $H$ be any
proper set of facets avoiding the protected ones. Give all
coordinates outside $H$ weight one and those in $H$ zero.
Cancel the resulting column sum by adding nonnegative weights
on the protected coordinates. This gives a nonzero nonnegative
vector in $L$ with zeros exactly at $H$. The rescaling above
gives the required point of the polytope.

In the [application](lem-cut-blocks.md) the designated facets
matter even for letters that move no point between cells.
A coordinate that vanishes only on a smaller face could otherwise
disappear when several groups are removed together.
