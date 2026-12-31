---
id: L-CUT-BLOCKS
status: proved
statement: "For m>n use the tree of L-CUT-CELLS from facets of L-STATIONARY-CUTS with excess s over m−r+1. Then z≥1. Group unmarked states into blocks along edges admitting a swap. Let d count blocks without core neighbours, l count leaf blocks with a core neighbour and e=∑_X (|X|−1). There is a rooted F omitting at least d+l+e−b−2s letters and retaining swaps transitive on each block. Omissions act inside cells except on one internal edge or one leaf attachment. For each leaf X with an omitted attachment letter a, deleting a alone leaves strong connectivity. Its complement Q∖X is rooted under F-letters preserving both sides and fixing either all of X, or one common point of X with X synchronizable under F."
requires: [D-DELETION-KERNELS, L-STATIONARY-CUTS, L-STATIONARY-FACES, L-CUT-CELLS]
---

# Choosing letters while retaining paths to one state

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-STATIONARY-CUTS](lem-stationary-cuts.md),
[L-STATIONARY-FACES](lem-stationary-faces.md)
and [L-CUT-CELLS](lem-cut-cells.md)

Use the tree with $z$ core vertices and all remaining vertices
single states. Among the latter, take the connected components
using edges that admit a swap. Call these blocks $X$ and
contract each in the tree. Include blocks with just one state.
An internal edge of a block has a swap and an identification
by the cell lemma. Its group acts on $X$ alone among the
unmarked vertices, and fixes every other such vertex.
It can also act inside nonsingleton cells.

The internal swaps generate every permutation of $X$ by
conjugating transpositions along paths. Retaining those swaps
and one internal identification suffices to synchronize $X$
while keeping its points in $X$. Move a chosen pair to the
identification and merge, then repeat. A singleton needs no
letter. An edge between two different blocks has no swap.
Both orientations are available as identifications there.

If there were no core, choose any one block as target.
On each edge between blocks keep just an identification
toward the target. Together with internal swaps this routes
every state into the target while keeping it closed. One
internal identification if needed then synchronizes it.
This costs at most $n-1$ tree edges plus one letter,
contrary to minimality and $m>n$. Hence $z\ge1$.

## Paths through the leaf blocks

Let $\mathcal L$ be the $l$ blocks of degree one whose
unique neighbour is a core vertex. Set
$Q_0=Q\setminus\bigcup_{X\in\mathcal L}X$, which is nonempty.
For each $X\in\mathcal L$ its attachment edge has a single
endpoint $x$ in $X$ and a single cell $Y$ on the core side.
These are the only places through which a path enters or
leaves $X$.

On $Q_0$ keep every original arc with both ends there.
Also allow a two-step path $v\to x\to w$ as one arc from
$v$ to $w$ for $v,w\in Y$. These additional arcs suffice for
strong connectivity. In any excursion into a deleted block
the first and last point there coincide at $x$, so one can
omit the intervening steps. Both letters of the resulting
two-step path belong to the group of its attachment.

Choose a directed spanning tree on $Q_0$ **toward** one state
$o$ in a core vertex. Fix representatives, including both letters
of any two-step path. The tree has at most $b$ arcs internal
to a cell, including all two-step arcs. Indeed within each
cell the arcs of the tree form an undirected forest, and the
deleted vertices were singleton cells.

## Accounting for internal uses of letters

Choose one swap and one identification at every internal
edge of a block. Initially propose to omit the chosen
identification at every such edge. This gives $e$ candidates.
Also propose to omit one attachment letter at each leaf
in $\mathcal L$, giving $l$ more candidates.

Apply the [simultaneous face lemma](lem-stationary-faces.md)
to the letter probability polytope. Flag every edge between
two different blocks whose facet is among the at most $2s$
protected facets. Each such group corresponds to only one
edge since the direction is unique.

Spend at most one mark for each internal arc of the directed
tree. Use the following rules in order.

1. For a two-step arc through $X\in\mathcal L$, cancel the
   attachment proposal at $X$.
2. For a direct internal arc using a proposed identification,
   cancel the omission of that identification.
3. For a direct internal arc using an attachment group or
   an internal edge group of $X\in\mathcal L$, cancel the
   attachment proposal at $X$ if rule 2 did not apply.
4. Otherwise, if the letter can have probability zero,
   take its designated facet from the face lemma. If that
   facet corresponds to an edge between blocks, flag that edge.

Repeated uses of the same chosen identification always
take rule 2. On a leaf with a surviving attachment proposal,
the only internal edge letters of that leaf used by the
directed tree are among the chosen identifications. At most
one orientation per edge occurs.

## Why at least $d$ different edges are flagged

We claim that each connected component on the blocks using
only flagged edges includes a block with a core neighbour.
Suppose a component violates this, and let $U$ be the union
of its blocks. This includes the possibility of an isolated
block. All boundary edges of $U$ go to other blocks.
Their groups are unflagged. They have no swaps and admit
identifications in both directions.

The set $H$ of their facets is proper since some edge
runs from a block to a core vertex, and it avoids the
protected facets. Take a point of the stationary polytope
attaining equality on just $H$ among the facets. Let $B$
be its support. This may omit other coordinates vanishing
on the intersection. Nevertheless it contains the letters
of **every internal arc** of the directed tree. In rules
1 to 3 their own facets lie outside $H$, and rule 4
ensures positivity for the remaining letters. Also every
arc between cells away from the boundary has its letter in
$B$, since a letter crossing cells belongs to the group of
its direction, with zero face that very facet.

Delete from the full alphabet just the letters that cross
out of $U$. None can cross in as well. The set $U$ is now
closed and synchronizable. To see the latter, route all
its blocks toward one of them by internal swaps and the
identifications between blocks, then synchronize the last
block. We show that $U$ is reachable from every state.

Follow the directed tree to $o$, stopping at $U$ if reached.
Every internal representative is available, as are intercell
arcs outside $U$ and arcs entering it. The removed leaves
can first leave for $Q_0$. It remains to route $o$ to $U$.
In the contracted undirected tree take the edge from $U$
toward the core vertex containing $o$, with outside endpoint
$y$ and inside endpoint $x$ in the original states. The
directed tree path from $y$ to $o$ avoids $U$. Indeed, to
enter it this path would have to traverse $yx$ and then
return through $y$, since the edge is a bridge with two
singleton endpoints and $o$ lies on the $y$ side.

This path uses only $B$-letters. The graph of $B$ has no
arcs between distinct strong components by positivity of
its stationary row. Thus $o$ can reach $y$ by $B$-letters,
which never cross out of $U$. Append an entering identification
from $y$ to $x$. This proves reachability, contradicting
minimality since at least one exiting letter was deleted.

This proves the claim. In the forest of flagged edges on the
blocks, each component therefore has at least as many edges
as it has blocks with no core neighbour. At least $d$ edges
are flagged in total. Since each flag or cancellation costs
one of at most $2s+b$ choices, at most $b+2s-d$ proposals
were cancelled.

## Retaining an entrance and an exit

Fix a leaf $X$ with a surviving attachment proposal. The
directed tree on $Q_0$ uses no letter of its attachment
group. All points outside $X$ reach $o$ without that group
by also using the other leaves' internal swaps and attachment
paths. After this group is deleted there are no arcs between
distinct strong components by stationarity at its facet.
Thus the complement of $X$ is strongly connected without
that group.

If an entering letter had no exit from $X$, keeping just
that letter of the attachment group would give a closed,
reachable, synchronizable $X$ using all its original internal
letters. This would omit a letter since the group has size
at least two. Thus an entering letter must cross in both
directions. Keep one such letter and omit one other letter
of the group. **Deleting only this omitted letter from
the full alphabet leaves strong connectivity**, by using
the complement, the internal swaps and both directions of
the retained crossing.

Carry out those omissions and all surviving omissions of
chosen identifications to obtain $F$. At least $d+l+e-b-2s$
letters are omitted. The two types of omissions use disjoint
groups.

## Paths after the omissions

All internal arc representatives survive. A direct tree arc
between cells that lost its letter can only be along an
internal edge of a block. The retained swap supplies the
same arc. Every removed leaf can still be left using
its attachment, and all blocks remain internally
transitive. Thus $F$ is rooted at $o$.

For a leaf $X$ with an omitted attachment letter, the same
paths to $o$ on its complement use only letters preserving
both $X$ and the complement. The only ones possibly moving
its points are the particular internal identifications in
rule 2. If none occur, all paths fix $X$ pointwise. Otherwise
those identifications have a common fixed point in $X$.
Each moves just one point there, and at most $|X|-1$ such
letters occur. Since at least one internal identification is
retained along with all the internal swaps, $X$ is synchronizable
under $F$. This proves the two alternatives used in the
[span argument](lem-cut-budget.md).
