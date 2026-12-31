---
id: T-PERMUTATION-CUTS
status: proved
statement: "Let an n-state synchronizing DFA have transitive permutation letters and k cells satisfying the list hypothesis of L-PERMUTATION-CUTS with cost factor b. Then rt≤b n² (log n)³ exp(O(k log(k+1))), with absolute constants, arbitrary alphabet size and arbitrary singular letters. In particular a permutation word of length b with k cycles suffices, giving O_{b,k}(n² log³ n) for fixed b,k."
requires: [D-ACTIONS, L-PERMUTATION-CUTS, L-PERMUTATION-EXTENSION]
---

# A near-quadratic bound for a bounded number of cells

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md),
[L-PERMUTATION-CUTS](lem-permutation-cuts.md)
and [L-PERMUTATION-EXTENSION](lem-permutation-extension.md)

The permutation letters act transitively on the states. For the
$k$ cells we assume that for each $m\ge1$ there are $m$ words
preserving each cell, each of length at most $b(m-1)$, such that
the list sends any given point to any specified point in its
cell of size $s$ at most $\lceil m/s\rceil$ times.

## From crossing a cut to moving any vector

Let $L$ be the larger of $\lceil bn\rceil$ and the ceiling of the
length bound of the cut lemma. Each cut of the cells admits a
word through that length moving at least $1/64$ of the smaller
side across. The orthogonal projection $P$ onto rows constant on
each cell is in the convex hull through length $L$. Multiply
the list averages for the individual cell sizes. Each averages
its own cell exactly and the other factors preserve that average.
This costs at most $b(n-k)$.

Let $z$ be a nonconstant centered row constant on cells. Order
its distinct values and let $\delta_i$ be the successive gaps.
Write $s_i$ for the size of the smaller side of the cut at gap $i$.
Then

$$
 \|z\|^2=\frac1n\sum_{\{x,y\}\subseteq Q,\ x\ne y}
            (z(x)-z(y))^2
 \le k\sum_i s_i\delta_i^2 .
$$

Indeed the squared difference of a pair is at most $k$ times the
sum of squared gaps it crosses. A gap occurs in $s_i(n-s_i)$
unordered pairs. Some gap therefore has $s_i\delta_i^2\ge\|z\|^2/k^2$.
Its crossing word $g$ satisfies

$$
 \|zM_g-z\|^2\ge\|z\|^2/(64k^2).
$$

For an arbitrary centered unit row $y$, set $z=yP$ and
$D=\max_{|g|\le L}\|yM_g-y\|^2$ over permutation words.
Then $\|y-z\|^2\le D$ by convexity. If $D<1/2$ we have
$\|z\|^2>1/2$ and the chosen word satisfies
$\|zM_g-z\|\le3\sqrt D$. Hence in every case, including $k=1$,

$$
 \psi_L\ge 1/(1152k^2).
$$

The extension lemma now gives the asserted bound. The extra factor
$k^2$ is absorbed in the displayed exponential.

## Ways to supply the lists

* A permutation word of positive length $b$ gives the lists on its
  cycles by taking powers $0,\ldots,m-1$. This counts fixed points
  as cycles. The estimate applies even when the order of the
  permutation is much larger than the bound.
* Suppose the alphabet contains permutations acting on each cell
  regularly as the same abstract group, with its generators realized
  by common words of length at most $b$. Order the group by distance
  from the identity in its directed Cayley graph. Take this list
  cyclically, up to $m$ terms. The $i$-th element of the first
  traversal has distance at most $i-1$, and each full traversal
  sends each point to every member of its cell once. This gives
  the lists without requiring a single permutation of few cycles.

For $b=n^{o(1)}$ and $k\log(k+1)=o(\log n)$ this yields
$n^{2+o(1)}$. The [polynomial estimate](thm-permutation-partitions.md)
is preferable for larger $k$. Neither proof requires independence
of the letters on different cells.

For comparison, [Zhu, Theorem 1.4](https://arxiv.org/abs/2407.08135)
gives a quadratic bound under transitivity when all letters have
rank at least $n-1$. The cut argument allows arbitrary ranks under
the list hypothesis. The repository's
[cycle flow theorem](thm-cycle-flow.md) also allows some systems
without transitive permutation letters. The assumptions on the
permutation action here are essential to the proof.
