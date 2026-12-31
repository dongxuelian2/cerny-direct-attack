---
id: L-CUT-BUDGET
status: proved
statement: "Under L-CUT-BLOCKS with facet excess s, let b=n minus the cell count, e=∑_X(|X|−1), d count blocks with no core neighbour, d₁ count degree-one blocks among those d and l count leaf blocks with a core neighbour. Then d+d₁+l+e≤2b+2s+1. The constructed F omits at most b−d₁+1 letters. If an attachment letter is omitted, every proper extension of F within Σ including F itself has rank r(F)."
requires: [D-DELETION-KERNELS, L-DELETION-GRAPHS, L-ROOTED-CLIQUES, T-MINIMAL-ALPHABET, L-STATIONARY-CUTS, L-CUT-CELLS, L-CUT-BLOCKS]
---

# Charging omitted letters to differences within cells

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-DELETION-GRAPHS](lem-deletion-graphs.md),
[L-ROOTED-CLIQUES](lem-rooted-cliques.md),
[T-MINIMAL-ALPHABET](thm-minimal-alphabet.md),
[L-STATIONARY-CUTS](lem-stationary-cuts.md),
[L-CUT-CELLS](lem-cut-cells.md)
and [L-CUT-BLOCKS](lem-cut-blocks.md)

Let $\Pi$ project rows on $Q$ to rows on the $t$ cells by
summing coordinates within each cell. The nullity is $b=n-t$.
Work with $F$ of the block lemma and its extensions. All of
these are rooted at the same point $o$. Write $W(C)$ for the real span
of minimum-image indicators of $C$.

## Directions reserved by leaves without a core neighbour

For each of the $d_1$ degree-one blocks $X$ with no core
neighbour, let $J_X$ be the group of its unique attachment.
Its neighbour is another block. Thus no letter swaps the
endpoints $x,y$ of this edge. Every letter crossing into $X$
keeps $X$ closed. The $J_X$ are distinct since the tree
also has a core vertex.

The deletion of the **whole group** $J_X$ has no arcs between
strong components, by [the stationary construction](lem-stationary-cuts.md).
The block $X$ is one such component because its internal swaps
remain. The rest cannot be a single component. Otherwise
include just one entering letter from $J_X$. Every state
could reach the closed $X$, which synchronizes under its
internal letters. This would omit another letter of $J_X$.

Choose a component off $X$ not containing $y$, with $x\in X$
and $y$ the outside endpoint. Write $f_X$ for its indicator
column. Every letter outside $J_X$ fixes this column.
By strong connectivity of the full alphabet some letter of
$J_X$ changes membership. It must do so on an arc inside one
cell since the only intercell edge of this group is $xy$.
The difference of the two endpoint rows of that arc belongs
to $\ker\Pi$, has nonzero evaluation on $f_X$, and annihilates
all the other $f_{X'}$ by disjointness. Hence
$$
 N=\ker\Pi\cap\bigcap_X f_X^\perp,\qquad
 \dim N=b-d_1 .                                            \tag{1}
$$
All omitted letters of either type and the retained internal
swaps are outside every $J_X$.

## Leaves with an omitted attachment letter

Take a leaf $X$ **with** a core neighbour whose attachment
group lost a letter $a$ in $F$. Put $A=\Sigma\setminus\{a\}$.
By the block lemma $A$ is strongly connected. It has minimum
rank at least two, and $X$ is synchronizable under $A$ by
its original internal letters.

Use the $F$-letters in the block lemma witnessing rootedness of
the complement. Write $K_0$ for their sink **on that complement**.
These letters send the entire complement into $K_0$ by one word
by routing points in succession. They fix a common point of $X$.

Here is a useful consequence for any proper extension
$F\subseteq C\subsetneq\Sigma$ with $X$ in its sink and
synchronizable under $C$, including $C=A$. Every minimum
image meets $X$ in exactly one point. Indeed it has at most
one by synchronization of $X$. Each point in the sink
belongs to a minimum image, by [rooted nesting](lem-rooted-cliques.md)
and paths within the sink. Thus the common fixed point has a
neighbour in $G(C)$ outside $X$. From that neighbour one
can reach every point of $K_0$ by letters fixing the common
point. Hence that point is adjacent to all of $K_0$. A
minimum image disjoint from $X$ could be sent into $K_0$
and then enlarged as a clique, a contradiction.

### The leaf already synchronizes in $F$

Suppose otherwise. By the block lemma $|X|\ge2$ and the
letters witnessing rootedness of the complement fix $X$
pointwise. In the preceding argument with $C=A$ we can
then use every point of $X$ as the common fixed point.
Thus $G(A)$ contains all edges between $X$ and $K_0$.

Take an $A$-minimum image containing the attachment point
$x$ in $X$. Send its remaining points into $K_0$, retaining
$x$. Apply the retained exit letter. As the resulting
minimum image must still meet $X$, some point $y\in K_0$
enters $X$ at $x$. But a second point $x'\in X$ remains
fixed by the exit letter. This sends the edge $x'y$ to
the pair $x'x$ inside the synchronizable $X$, contradicting
edge preservation.

### Constancy through all proper extensions

On $W(A)$ the mass in $X$ equals total mass divided by
$r(A)$. By nesting this holds for $F$-minimum images,
so each meets $X$. In particular the sink of $F$ contains
$X$ by transitivity of the retained swaps. Its points
remain in the sink of every extension, since each is
reachable from every state. We have just proved that $X$
synchronizes under $F$. The one-point count thus applies
to every $F\subseteq C\subsetneq\Sigma$. Testing the
corresponding identity on an $F$-minimum image gives
$$
 1=r(F)/r(C).
$$
Hence if there is any omitted attachment letter, no rank
drop occurs before the final step.

## Projecting the strict increases

Use the order of the alphabet theorem to grow $F$ up to
$\Sigma$. At each step from $C$ to $C'=C\cup\{a\}$ choose
a minimum-image indicator $v$ of $C$ with
$$
 u=vM_a-v\ \in W(C')\setminus W(C).
$$
Such a generator of $W(C)$ exists by strict growth under
the chosen letter, using nesting and invariance in $W(C')$.
Also $u f_X=0$ for all columns in (1).

If $a$ belongs to a leaf attachment and $C'$ is proper,
the count on that leaf is constant on minimum images
of $C'$. Thus on all of $W(C')$ the mass there is a fixed
multiple of total mass. In particular $u$ has zero mass
on that leaf. The only
possible intercell transfer would be across that attachment,
so $u\Pi=0$. This case allows one exception, at the last step.

If $a$ is an identification at an internal edge $xy$ of a
block $X$, write $h$ for the retained swap of that edge.
If some minimum image of $C$ separates $x$ and $y$, use
its indicator $w$. The vector
$$
 (wM_h-w)\Pi
$$
is the difference of the two corresponding coordinate rows
up to sign. Thus one can cancel $u\Pi$ by subtracting
a multiple of $wM_h-w\in W(C)$ from $u$. The correction
keeps all zero tests on $f_X$ from (1) since the swap
letter lies outside those groups. If $x,y$ occur in no
minimum image, $u\Pi$ is already zero.

## An inseparable pair can cost only the first rank drop

Suppose now that $x,y$ occur together in some minimum image
of $C$ and no minimum image separates them. Then each
minimum image contains all or none of $X$. Indeed the retained
swaps induce all permutations of $X$ while mapping the
complement into itself and preserving minimum images. A
nonempty proper intersection could be permuted to separate
the endpoints.

In fact every minimum image contains all of $X$. Any one
missing $X$ would continue to miss it after every letter
of $C$. From outside $X$ a single letter can enter at
most one of its points, by uniqueness of the direction
at each boundary edge. Since $|X|\ge2$ this cannot give
the full block. But the sink contains $x$, which every
state can reach.

Write $R=r(F)$ and $r=r(C)$. By rooted nesting each
minimum-image indicator of $F$ belongs to $W(C)$. On $W(C)$
the coordinate at $x$ equals total mass divided by $r$,
as every minimum image of $C$ contains $x$. Testing on
an indicator of $F$ gives $R/r\le1$, so $R=r$. Adjoining
$a$ merges $x,y$ in a minimum image, hence strictly drops
the rank. This exceptional case can occur at most once.

If there is an omitted attachment letter, the first drop is
the last step. Otherwise only the first drop could be
exceptional. At every other step the resulting vector belongs
to $W(C')\cap N$ and lies outside $W(C)$. Thus $W(C)\cap N$
increases strictly at all but at most one step. By (1) this gives
$$
 d+l+e-b-2s\le|\Sigma\setminus F|\le b-d_1+1 .
$$
This proves the budget used in the [tree count](thm-cut-alphabet.md).
