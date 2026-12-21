---
id: L-ARRIVAL-SUPPORT
status: proved
statement: "If every state is reachable from S, |S|=n−m and c(S)≥L≥m+2, a support W of size ≤binom(m+2,2)−1 suffices. For x outside W and y≠x first joint appearance equals first arrival of y."
requires: [D-AVOID-COMPRESS]
---

# A small support for the first appearances of all pairs

[Route](main-arrivals.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

Suppose $c(S)\ge L\ge m+2$. For now assume each point is reachable
from some point of $S$. Let $a(x)$ be its first arrival time and
$p(x,y)$ the first time a single word from $S$ covers both distinct
points, capped at $L$ (use $L$ for absence). Each $a(x)\le m$ by
a shortest path. Put $p(x,x)=L$. With the diagonal understood this way,
the inequalities for **distinct** inputs are
$$
                p(xf,yf)\le p(x,y)+1                         \tag{FA3}
$$
for each letter $f$. At a collision the right side must be at least
$L$, since a shorter prefix followed by $f$ would compress. For
distinct outputs append $f$ to a witnessing prefix. Conversely, any
table with diagonal $L$, zero on distinct pairs of $S$, and (FA3)
certifies $c(S)\ge L$ by following a first colliding pair.

Write $H=Q\setminus S$. Start with $U=S$. Choose an uncovered
$y\in H$ minimizing $a(y)$ and take an actual image $D$ at time
$a(y)$ containing $y$. Charge $S\setminus D$ and replace $U$ by
$U\cup D$. All newly covered points have that same first arrival
time. If $i$ points of $H$ are now covered, the charge is
$|D\cap H|\le i$. The successive values of $i$ strictly increase.
Thus $W$, the union of $H$ and all charges, satisfies
$$
 |W|\le m+\sum_{i=1}^m i=K,\qquad
 p(x,y)=a(y)\quad(x\in R=Q\setminus W,\ y\ne x).             \tag{FA4}
$$
Indeed every point of $R$ belongs to every selected image.
In particular $R\subseteq S$, pairs within $R$ have time zero,
and every input in $R$ has a singleton letter fibre by (FA3).
This uses selected **actual** images. A basis of their span alone
can lose co-occurrences.
