---
id: L-PERMUTATION-DISPLACEMENT
status: proved
statement: "Let permutation letters act transitively on n≥2 points. For a nonconstant real row y with at most k distinct coordinates (k≤n), let E be its squared Euclidean distance to the constant rows. For every integer L≥2n some positive word w of length ≤L in those letters satisfies ‖yM_w−y‖²≥E min(1/2,√L/(128 n k^(3/2))). For any cut with at least 4h points on both sides, h a positive integer, a word of length ≤256h² moves at least h points across in each direction."
requires: [D-ACTIONS]
---

# Moving a vector by short permutation words

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md)

All paths use the given directed permutation letters. We first give
the argument for a cut, then allow arbitrary gaps between coordinate
values. The length bound for the second argument depends on the
number of levels. It has no dependence on the sizes of the fibres
of the other letters of the automaton.

## A directed path through the middle values

Let $v$ be a real row. If there is an entry at most $a$ and another
at least $b>a$, a shortest directed path from the first set of
states to the second has length at most

$$
 1+|\{x:a<v(x)<b\}|.
$$

The internal vertices are distinct and in neither endpoint set.
Write $g$ for the word along this path. At the terminal point the
two rows $v$ and $vM_g$ differ by at least $b-a$. Replace $v$ by
$v'=(v+vM_g)/2$. Orthogonality gives

$$
 \|v\|^2-\|v'\|^2=\tfrac14\|v-vM_g\|^2\ge (b-a)^2/4.        \tag{1}
$$

Starting from a row $y$, track the sum of the chosen word lengths.
At cost $l$ every row obtained this way belongs to the convex hull
of $yM_w$ for words of length at most $l$. Indeed each replacement
just appends the new word to one copy of the current combination.
The final estimate will give a **single** word in such a hull.

## A cut at any scale

Take $y=\mathbf1_S$ with $|S|,n-|S|\ge4h$. Suppose every word of
length at most $256h^2$ moves fewer than $h$ points of $S$ outside.
At every intermediate cost within this bound, $0\le v\le1$,
the total deficit from one on $S$ is less than $h$, and the mass
off $S$ is less than $h$. In particular there are entries at most
$1/4$ and at least $3/4$, with fewer than $8h$ entries strictly
between. Each application of (1) costs at most $8h$ and reduces
squared norm by at least $1/16$. After $32h$ such steps the loss
would be at least $2h$. Yet

$$
 |S|-\|v\|^2\le \sum_{x\in S}2(1-v(x))<2h.
$$

This proves the cut assertion, since the two crossing counts of a
permutation are equal. The quadratic order in $h$ is necessary.
On a path with all adjacent swaps take an initial segment $S$.
Moving $h$ points out increases the sum of positions occupied by
$S$ by at least $h^2$. Each swap increases it by at most one.
One can exchange the last $h$ positions of $S$ with the next $h$
using exactly $h^2$ swaps.

## Real rows with few distinct values

Center $y$, so $E=\|y\|^2$. Write
$D=\max_{|w|\le L}\|yM_w-y\|^2$. Assume $D<E/2$, since otherwise
the result follows. For any row $v$ in the indicated hull through
length $L$ we have

$$
 \|v-y\|^2\le D,\qquad E-\|v\|^2\le D.                       \tag{2}
$$

The second inequality follows by averaging
$2\langle y,y-yM_w\rangle=\|y-yM_w\|^2$ and subtracting
$\|y-v\|^2$. In particular $v$ is centered with range of length
at least $\sqrt{E/(2n)}$.

Intersect the interval from the smallest to the largest entry of
$v$ with the gaps between consecutive distinct entries of $y$.
The resulting intervals of positive length $\ell_i$ cover that
range, up to endpoints, since $v$ is in the convex hull. Their
number is at most $k$. Put

$$
 F=\sum_i\ell_i^4\ge \frac{(\sum_i\ell_i)^4}{k^3}
 \ge F_0:=\frac{E^2}{4n^2k^3}.
$$

For each interval let $a_i,b_i$ be its first and third quartile
points and let $m_i$ count entries of $v$ strictly between them.
Each such entry differs from its original $y$-entry by at least
$\ell_i/4$. The middle intervals are disjoint, so
$\sum_i m_i\ell_i^2\le16D$. Consequently

$$
 \max_i\frac{\ell_i^2}{m_i+1}
 \ge\frac{F}{16D+\sqrt{kF}}
 \ge\frac{F_0}{16D+\sqrt{kF_0}}.
$$

For the first inequality multiply the ratios by
$(m_i+1)\ell_i^2$ and sum, using Cauchy–Schwarz. The last fraction
increases with its argument $F$.

Use a maximizing interval for (1). The loss per letter of cost is
at least $F_0/(16(16D+\sqrt{kF_0}))$. Continue while the accumulated
cost is at most $L-n$. A path always costs at most $n-1$, so the
final cost lies between $L/2$ and $L$. Summing and applying (2) gives

$$
 D(16D+\sqrt{kF_0})\ge LF_0/32.
$$

As $k\le L$, this implies $D\ge\sqrt{LF_0}/64$ by substitution,
which proves the stated estimate. The
[partition theorem](thm-permutation-partitions.md) uses it for the
row of averages on the parts of a partition.
