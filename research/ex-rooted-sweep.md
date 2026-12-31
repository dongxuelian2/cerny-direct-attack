---
id: E-ROOTED-SWEEP
status: proved
statement: "For each m≥3 there is a strongly connected minimal synchronizing DFA on 2m states with m+1 letters and reset threshold binom(m,2)+2m−1. A strongly connected deletion has complete multipartite kernel graph with m parts of size two and requires exactly binom(m,2)+m letters to reach minimum rank m."
requires: [D-DELETION-KERNELS]
---

# Adjacent exchanges and a single place to merge

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)

Take the states $(i,\pm)$ for $1\le i\le m$. Call their first
coordinates positions. Use these letters.

* For $1\le i<m$, the permutation $s_i$ exchanges positions $i$
  and $i+1$, carrying the signs unchanged.
* The letter $b$ sends both states at position $1$ to $(1,+)$,
  and reverses signs at every other position.
* The letter $f$ moves $(1,+)$ to $(2,+)$ and fixes all other states.

Write $B$ for the deletion of $f$. Adjacent exchanges move any
state to any position with its sign. At position $2$ the letter
$b$ can change the sign. Thus $B$ already acts strongly
connectedly. Its letters permute positions and each pair in a
position can be brought to the first position and merged by $b$.
Hence its kernel graph is complete multipartite with the stated parts.

## A lower bound common to both lengths

Track each original position until its **first visit** to position
$1$, counting the initial occupancy. Before that visit both signs
are still present in its image. Only adjacent exchanges change the
position of such an unvisited pair. The unvisited pairs are in
distinct positions, since the exchanges permute positions and
neither $b$ nor $f$ changes any of them.

Every original pair must visit position $1$ both for a full reset
and for a rank-$m$ word over $B$. In the latter case the images
of different positions are disjoint. An adjacent exchange can
decrease the sum of the distances of unvisited pairs from position
$1$ by at most one. The distance of a pair is zero at removal
from the count. Therefore at least $\binom m2$ exchanges are needed.

Every occurrence of $b$ or $f$ decreases the current rank by at
most one. This gives lower bounds of $\binom m2+m$ for reaching
rank $m$ over $B$ and $\binom m2+2m-1$ for resetting.

## Attainment

Over $B$ use $b$ first. For $j=2,\ldots,m$ then use
$s_{j-1}s_{j-2}\cdots s_1 b$. The original pair at $j$ has
stayed there up to its turn. This gives the first equality.

For the full reset use $bf$ first, leaving exactly positions
$2,\ldots,m$ occupied. For $j=3,\ldots,m$ in order apply
$$
 s_1 s_{j-1}s_{j-2}\cdots s_2\, b f .
$$
Just before this step the occupied positions are $2,j,\ldots,m$.
The exchanges move the first two to $1,2$. Now $bf$ empties
position $1$ into $2$. At the end only position $2$ remains
occupied, so finish with $s_1 b$. The total number of exchanges
is $\sum_{j=3}^m(j-1)+1=\binom m2$ and there are $2m-1$ other
letters.

## Minimality

Deleting $b$ preserves the signs. Deleting $s_i$ for $i\ge2$
preserves the two sides of the cut after position $i$. Deleting
$s_1$ leaves positions $2,\ldots,m$ closed with the induced
actions permuting those positions, of which there are at least
two. Deleting $f$ was treated above. Thus all letters are
indispensable.

For this deletion the length assumption
$L=o(n^{5/4}/\sqrt{\log n})$ in the
[short return estimate](cor-rooted-returns.md) fails. The
[two-point theorem](thm-rooted-double.md) needs only the
one-step collapse at a single position. The lower bound here
also shows why constructing a simultaneous collapse unconditionally
within $o(n^2)$ letters would fail.
