---
id: L-CUT-CELLS
status: proved
statement: "For p cuts with disjoint letter groups as in L-STATIONARY-CUTS, partition Q by the p membership bits into t cells. Put b=n−t and q=t−1−p≥0. At most 4q+b cells can be marked, including all nonsingletons, so that contracting connected sets of marked cells to z≤q+b vertices leaves a tree. Every edge there is the only cell edge of its direction. Between singleton cells of such an edge some letter identifies its two points in one endpoint. If no letter swaps them then there are identifications in both directions."
requires: [D-DELETION-KERNELS, L-STATIONARY-CUTS]
---

# A tree of cell adjacencies

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and the cuts of [L-STATIONARY-CUTS](lem-stationary-cuts.md)

We use a strongly connected state graph. The vertices of the
cell graph are the different realized binary tuples of cut
memberships. Join two different cells by an undirected edge
when some letter sends a state of one into the other, in
either direction. Each edge changes exactly one bit. Indeed
each letter fixes all bits except possibly the one for its
group. Call that bit the direction of the edge. Only letters
of its group can cross it. A letter can also act within
arbitrary cells.

## Locating the repeated directions

Choose a spanning tree of the connected cell graph.
Each of the $p$ directions occurs in the tree since its
bit takes both values, so $q=t-1-p\ge0$. The tree edges
whose direction occurs at least twice in the tree number
at most $2q$. A direction with multiplicity $j\ge2$
accounts for $j-1$ units of the excess and $j\le2(j-1)$.
Mark all their endpoints. There are at most $4q$ of these,
in at most $2q$ connected sets in the tree.

For any edge outside the tree, the tree path joining its
endpoints changes exactly its direction an odd number of
times. Every other direction on this path occurs at least
twice. If the distinguished direction occurs only once
in the tree, its unique edge on the path has a nonempty
path segment on **each** side. Indeed the two segments
have the same net bit change. If one were empty the other
would have identical endpoints, so both would be empty,
contrary to a nontree edge of a simple graph. Thus even
the unique tree edge on this path in the distinguished
direction has both endpoints marked.

Consequently each nontree edge has its entire path in
the marked set. Any still unmarked endpoint of a tree
edge certifies that the edge is the only edge of its
direction in the whole cell graph. In particular it is
a bridge, since any alternate path would have to change
that bit too.

We can now count the connected sets more sharply. For any
direction, the vertices on each side are connected in the
cell graph. Project paths on that side of the original cut,
which is connected by the choice of cuts. Thus every edge
of a repeated direction lies on a cycle, by using another
crossing and paths on both sides. An edge of the spanning
tree on a cycle lies on the tree path for some nontree edge.
As shown above, that path is entirely marked. Each component
of the marked vertices therefore contains a cycle when the
nontree edges are included. A cycle uses at least four cells
since the graph is simple and bipartite by bit parity.
Hence the first $4q$ bound on marked vertices gives at most
$q$ components.

## The remaining tree

Mark also all cells with more than one state. There are
at most $b$ of these since $b$ counts states in excess of
one per cell. Contract each connected component of marked
cells in the tree into a vertex, called a core vertex here.
There are $z\le q+b$ core vertices. All nontree edges
disappear inside them. The remaining graph is a tree, and
every edge is the only edge of its direction. The original
adjacency represented by any such edge still specifies
two particular cells even if one is now in a core vertex.

Every bridge is crossed in both directions by strong
connectivity. For an edge between unmarked vertices $x,y$
these endpoints are singleton cells. Its letters can only
fix both points, swap them, or identify them at one endpoint.
On every other cell they act internally. If there were
only fixes and swaps, the changes in the mass of the cut
under the stationary row would all be zero or have the
same strict sign, since the two masses $\pi(x),\pi(y)$
are fixed. This contradicts the two opposite changes.
Thus there is an identification. If no swap is present,
the two directions of crossing require both identifications.

The [next step](lem-cut-blocks.md) groups the singleton
cells connected by swaps. All uses of a letter inside
a nonsingleton cell must still be counted.
