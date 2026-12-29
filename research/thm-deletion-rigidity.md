---
id: T-DELETION-RIGIDITY
status: proved
statement: "Let a minimal alphabet on n≥4 states have n−1 letters and all deletion graphs complete multipartite. If all letters are singular, they are the unit maps of a tree oriented toward a single root, with reset threshold n−1. Under strong connectivity there must be at least ⌈(n−2)/2⌉ permutation letters."
requires: [D-DELETION-KERNELS, T-DELETION-FOREST]
---

# Rigidity at equality in the forest bound

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and [T-DELETION-FOREST](thm-deletion-forest.md)

Let $S$ be the singular letters and $P$ the permutation letters, of
sizes $s$ and $p$. Write $P_a$ for the part partition of the deletion
graph at $a$. Every other letter permutes its classes. The common
refinement of all the partitions is discrete, and every singular letter
has rank $n-1$, by the forest theorem.

## The components determined by the singular letters

Each $a\in S$ merges just one unordered pair $e_a$. Its endpoints
agree in every coordinate except $P_a$, so this is a witness of
distance one. These edges form a forest $F$ with $n-s=p+1$ components.
On any component $D$ the coordinate of an edge $a$ of $D$ separates
the two sides of the cut $D-e_a$ and is constant on each side.
Coordinates of all other labels are constant on $D$. Two useful
facts follow.

* The coordinates indexed by $P$ are constant on each component and
  distinguish the components, since their joint partition has at
  least $p+1$ parts. Every singular letter permutes the components
  at the quotient level. A map into one component may have a proper
  subset of it as image.
* On a component $D$ the set of coordinates in $S$ distinguishing
  two vertices is exactly the edge set of their tree path. It
  determines their unordered pair uniquely. A permutation of a
  tree's vertices preserving those sets fixes all vertices if the
  tree has at least three vertices, by intersecting pairs.

A singular letter $b$ maps every component $D$ with at least two
vertices into itself unless $D$ consists just of $e_b$. Indeed a
surviving edge of $D$ still has distinct labels in its own coordinate,
which varies only on $D$. For $|D|\ge3$ and $b$ external to $D$, its
restriction is the identity by the path test. For $b$ internal and
$|D|\ge4$, contract $e_b$. The other coordinates of $D$ identify
the vertices of the contracted tree and $b$ induces a permutation of
them. The path test again gives the identity. Thus on $D$ the letter
moves one endpoint of $e_b$ to the other and fixes all other states.

If $P$ is empty, $F$ is a single tree and all letters are these unit
maps. Rootedness forces all edges to point toward a single root, since
each vertex has a path to a common target. Applying the edges from
the leaves inward resets in $n-1$ steps, and every letter is necessary.
Conversely such an oriented tree realizes equality, since deletion
of an edge gives its two cut sides as the mergeable classes.

## How a permutation letter can leave a component

Assume strong connectivity, so $p\ge1$. For $c\in P$ forget the
coordinate $P_c$ from the $P$-tuple. The remaining coordinates have
at least $p$ realized tuples. Thus either all $p+1$ components remain
distinct, or just two components $D,C$ have been identified. The
letter $c$ permutes the classes of this coarser partition.

For a component $D$ of size at least two, the image $Dc$ has distinct
projections in the coordinates of the edges of $D$. Every external
component has only one such projection. If $D$ is a class of the
coarser partition, $Dc$ is a whole class of it. Such a target must
contain $D$, unless it is the union of two other components and
$|D|=2$. For $|D|\ge3$ this gives $Dc=D$ whenever $D$ is a class
by itself, and $c$ fixes $D$ pointwise by the path test.

If $D$ belongs to the combined class $D\cup C$ with $|D|\ge3$, the
image of that class necessarily contains $D$ by the same projection
argument. Hence $c$ permutes $D\cup C$ and at most one point of $D$
goes to $C$. Also **every** singular letter permutes the classes of
the coarser partition and the individual components of $F$ at the
quotient level. The unique class containing two components is
therefore preserved. Since $D$ stays in $D$, $C$ stays in $C$ too.

When $|D|\ge4$, at least three vertices go from $D$ to $D$. Their
pairs retain the same path labels, so all these vertices are fixed.
For every edge $e_a$ of $D$, choose the larger cut side, either in a
tie, and call its full $P_a$-class $U_a$. It contains at least two
vertices of $D$. Each permutation letter fixes some point on this
side, hence preserves $U_a$. Each singular letter other than $a$ also
preserves it by the unit map description.

## Three-vertex components

Use the two-point side for each edge of a three-vertex component $D$
and again let $U_a$ be its full class. Say that $D$ is exceptional if
some $U_a$ is moved to a different class by a letter other than $a$.
We show that each exceptional $D$ has its own singleton component
$\{z\}$ of $F$ fixed by every singular letter.

If a permutation letter $c$ moves $U_a$, it must exchange a point of
$D$ with another component $C$ as above. The two points on the chosen
side go to the one point of the other side and to a point of $C$.
Consequently the constant $P_a$-class $W$ of $C$ is moved by $c$,
since $c$ sends a different class onto $W$.

Otherwise suppose a singular letter moves $U_a$. Only the other edge
letter of $D$ can do this. On $D$ it interchanges the two $P_a$-classes,
since it preserves the separation across $e_a$. By strong connectivity
some permutation letter $c$ exchanges a point of $D$ with a component
$C$. The singular letter in question preserves $C$, so the constant
$P_a$-class $W$ of $C$ is fixed by it and distinct from both classes
on $D$. Thus $c$ also moves $W$, since it sends a class from $D$ onto it.

In both cases $C$ must be a singleton. Indeed at most one point leaves
$C$ under $c$, and any point remaining there would fix $W$. This gives
the claimed $z$. No other three-vertex component $D'$ can exchange a
point with $\{z\}$ by a permutation letter $c'$. If it could, the
constant $P_a$-class on $D'$ would equal $W$, since $c'$ sends some
points of $D'$ into $D'$ and one to $z$. But $c$ fixes $D'$ pointwise
because its only combined class is $D\cup\{z\}$. That would fix $W$.
Thus exceptional components require distinct singletons.

In a nonexceptional three-vertex component each of its two edge letters
acts as a unit map. After contracting its merged edge, the two remaining
vertices are distinguished by the other cut, whose chosen class is
preserved. This rules out interchanging the two contracted vertices.

## Charging the remaining directed cuts

Let $I$ be the set of singleton components, identified with their
states, and let $j$ count exceptional components. Consider all edge
letters $a$ from components of size at least four or nonexceptional
components of size three. Each acts as a unit map in its own component
and preserves every other nonsingleton component. On each such other
component membership in $U_a$ is constant. The letter permutes $I$,
fixing the $j$ assigned singletons.

Every other letter maps $U_a$ and its complement into themselves.
Strong connectivity requires transitions in both directions across
this cut, whereas the unit map supplies only one direction. Thus
$a$ must send some state of the remaining $|I|-j$ singletons across
the cut. Choose one such pair of source and target for each $a$.
Its endpoints agree in membership in every other chosen class $U_b$
and differ for $U_a$. These pairs form a forest, since a cycle could
never change membership in one class exactly once. Consequently
there are at most $\max(0,|I|-j-1)$ such letters.

Write $q_2$ for the number of two-vertex components. Counting all
singular letters yields

$$
 s\le q_2+2j+\max(0,|I|-j-1)
    \le q_2+j+|I|\le p+1 .
$$

Using $s+p=n-1$ proves the claimed lower bound on permutation letters.
The assumption $n\ge4$ enters in the all-singular case. On three
states the two rows $221,200$ give a strongly connected all-singular
example. Their product in the displayed order resets and each single
letter has a two-cycle, with kernel partition retained by its powers.
