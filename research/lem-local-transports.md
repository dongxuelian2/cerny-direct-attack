---
id: L-LOCAL-TRANSPORTS
status: proved
statement: "For transitive permutation letters on n≥2 labels put J=1+⌊log₂ n⌋, A=max ‖yM_w−y‖²/|w| over positive words of length 1 to 4n for a real row y. Given u and 1≤L≤n integral there are l≥L targets z and two permutations P,N taking u to each z. P and N⁻¹ have words of length ≤4l. Each of P,N factors as F followed by a permutation moving every y-entry by at most (J+2)√A, where F or F⁻¹ has length ≤4L. In particular the sum over x of squared changes under F is ≤4LA."
requires: [D-ACTIONS]
---

# Local transports with a separate charge for one long cycle

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md)

Use right actions. The $l$ targets are distinct and may include $u$.
We can use different $l$ for different $u$. One comparison in the
[application](lem-local-bands.md) needs **both** directions of
transport. Only the stated direction has to have a short positive
representative. We first give a pointwise estimate for an entire
cycle of one of the letters.

## Doubling consecutive segments

Let $a$ be a letter and $x$ a point on a cycle of length $c$.
For $d\le c$ let
$$
 Y_d(x)=\frac1d\sum_{i=0}^{d-1} y(xa^i).
$$
For $2d\le c$,
$$
 |Y_d(x)-Y_{2d}(x)|^2
 \le\frac{1}{4d}\sum_{i=0}^{d-1}|y(xa^{i+d})-y(xa^i)|^2
 \le A/4 .
$$
Indeed the input points of the sum are distinct, and $a^d$
has squared displacement at most $dA$. For a permutation $w$
the squared displacement is $\sum_x|y(xw)-y(x)|^2$ by reindexing.
Take $d$ to be the largest power of two at most $c$. At $x$ and
at $xa^j$ for $0\le j<c$, compare the original values to their
respective means of length $d$ by successive doubling. Each
comparison costs at most $(J-1)\sqrt A/2$. The two means themselves
differ by at most $\sqrt{jA/d}\le\sqrt{2A}$, using the distinct
inputs again with $a^j$. Thus
$$
 |y(xa^j)-y(x)|\le(J+2)\sqrt A.
$$
This applies to every integral power of $a$, by reducing the
exponent separately on each cycle. This argument uses no
representative of a common inverse of $a$.

## Reaching enough distinct targets

Treat the cycles of individual letters as sets. Their intersection
structure connects all points by transitivity. A connected
union on $r$ points is strongly connected using the forward arcs
of those cycles. Thus two of its points can be linked in either
direction by positive words of length at most $r-1$, by taking
simple directed paths.

For $L=1$ use the identity and $l=1$. Otherwise start at $\{u\}$
and adjoin one cycle at a time, each meeting the current set
and strictly enlarging it, until its size reaches $L$. Such
cycles exist as long as the set is proper.

* If the last cycle has size less than $L$, the final union
  has fewer than $2L$ points. Take any $l=L$ points of it.
  For each $z$ take a positive path from $u$ to $z$ as $P$,
  and the inverse of a positive path back as $N$. These paths
  cost at most $4L$. Use the identity as the last factor in
  both cases.
* Otherwise take the whole last cycle as targets, of size $l$.
  Let $v$ be a point of it in the previous set. The paths
  $u\to v$ and $v\to u$ in that set cost at most $2L$ each,
  with empty paths allowed. For $P$ follow the first path by
  a forward power of the last letter taking $v$ to $z$. For
  $N$ follow the inverse of the second path by the inverse of
  a forward power taking $z$ to $v$. The positive words for
  $P,N^{-1}$ have length at most $2L+l\le4l$.
  Both final factors satisfy the pointwise bound just proved.

In both cases the first factors have squared displacement at most
$4LA$ because a permutation and its inverse have equal squared
displacements. The pointwise cost of the last factor is independent
of the size of its cycle.
