---
id: L-ORBIT-STAGES
status: proved
statement: "On n≥8 states let P be a permutation orbit of size m≥2, O its complement of size r≥1, sᵢ the other orbit sizes, q their lcm and J averaging within orbits. Every point reaches P. Assume 4H∑sᵢ²≤m, H≥1, and that each nonnegative row of mass ≤2 admits approximation of multiplication by J to Euclidean error n⁻⁵ by a convex combination of permutation words through L. Put T=⌈4r ln n⌉(L+r), K=1+⌊log₂ r⌋. If all fibres through K(T+L) contain ≤H points of P, there are k≤K words wᵢ through T such that every outside start enters P at some stage wᵢ even with arbitrary permutation words inserted between stages. The product W=∏(M_{wᵢ}J) has outside rows spanning dimension ≤k, sends at least half of each outside row into P, and its stationary row equal to one on P has a common denominator ≤2^k(mq)^(k(k+1))."
requires: [D-ACTIONS, L-ORBIT-RESIDUAL, L-ORBIT-WEIGHTS]
---

# A sequence of entries with a small matrix rank

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md),
[the first-entry calculation of L-ORBIT-RESIDUAL](lem-orbit-residual.md)
and [L-ORBIT-WEIGHTS](lem-orbit-weights.md)

The origin and the stage of first entry may vary. An entry means
being in $P$ at the end of a word $w_i$. A later stage may take
the same point out again. Put $C=\sum_i s_i^2$.

## Paying for the whole orbit of each remaining point

On $O$ give a point $x$ the cost $c(x)$ equal to the size of its
orbit. Give points of $P$ cost zero. Then $\|c\|_1=C$ and
$\|c\|_2\le n^{3/2}$. For every nonempty $R\subseteq O$ there
is a word $w$ through $T$ with
$$
 \sum_{x\in R} c(xw)<|R|/2.                              \tag{1}
$$

Indeed start with the probability row $[R]/|R|$ as remainder.
Take $j=\lceil4r\ln n\rceil$ steps. At each step choose a point
carrying at least $1/r$ of the remainder mass. Send it to $P$
by a path through $r$ letters. Split off the entire newly
entered row $v$ in $P$ and apply a combination of permutation
words through $L$ approximating $vJ$ on this row. Apply the
same word and combination to all earlier rows. The remainder
stays in $O$ after splitting. Stop early at zero remainder.

Each term of the suffix after an entry is a word $h$ through $T$.
For every such word
$$
 [P]M_h c\le H\sum_{x\in O}c(x)=HC
$$
by counting its fibres. The contribution of the entry is
at most $\|v\|_1 HC/m+n^{-7/2}$, since $\|M_h c\|_2\le n^{3/2}$.
The final remainder has mass at most $n^{-4}$. Summing costs
over all the terms of the convex combination gives a mean
at most
$$
 HC/m+j n^{-7/2}+n^{-3}
 \le 1/4+5n^{-3/2}+n^{-3}<1/2
$$
using $j\le5n^2$ and $n\ge8$. Some single word gives (1).

Start with $R_0=O$. Given nonempty $R_{i-1}$, choose $w_i$ by
(1) and take $R_i$ to be the union of all outside orbits meeting
$R_{i-1}w_i$. Then $|R_i|<|R_{i-1}|/2$. This gives $R_k=\varnothing$
within $K$ stages. After any insertions of permutation words
between these stages, a path still outside at every stage
through $i$ must lie in $R_i$. Thus every outside start enters.

## Rank and final entry probability

Expand $W=\prod_{i=1}^k(M_{w_i}J)$ by first entry, checking
the position just after $w_i$ and before $J$. This expansion
works for starts anywhere. For a start in $P$ which immediately
leaves, a path can stay outside at every stage. To avoid any
dependence on such paths, first restrict the starting rows to
$O$. Their outputs lie in the span of the $k$ rows
$$
 v_i=\frac{[P]}{m}\prod_{j=i+1}^k(M_{w_j}J).
$$
Indeed $J$ at the first entry sends the entered mass to a
multiple of $[P]$. This accounts for the whole mass by the
previous paragraph.

Each $v_i$ puts at most $rH/m+k\sqrt n\,n^{-5}<1/2$ on $O$.
To see this, successively approximate each $J$ of its suffix on
the current probability row by a combination through $L$. The
total $\ell^1$ error is at most $k\sqrt n\,n^{-5}$ by contraction
under stochastic matrices. The resulting combination uses words
through $K(T+L)$, each sending at most $rH$ points of $P$ into
$O$. Use $r\le C$, $k\le n$ and the hypothesis on $C$.
This proves the bound on each outside row.

## Denominator of the stationary row

Write $D_0$ for the $O$-by-$O$ block of $W$ and $a$ for
$([P]W)|_O$. Since $WJ=W$, the weights lemma gives the
outside row $x=a(I-D_0)^{-1}$, with the entries on $P$ equal
to one. Each entry of $W$ has denominator dividing
$N=(mq)^k$, by the formula for $J$.

The rows of $D_0$ span a space of dimension at most $k$ by
first entry. The determinant $\det(I-D_0)$ therefore has
denominator dividing $N^k$, by expanding in rows and taking
either an identity row or a row of $-D_0$ at each index.
The absolute determinant is at most $2^k$, since there are at
most $k$ nonzero eigenvalues with algebraic multiplicity and
their moduli are at most $1/2$ by the row sums.

The numerators in Cramer's rule replace one row of $I-D_0$
by $a$. Their denominators divide $N^{k+1}$ by the same
expansion, allowing one extra direction for $a$. Thus the
positive integer $N^{k+1}|\det(I-D_0)|$ clears the stationary
row. The [application](thm-orbit-stages.md) uses the logarithm
of this bound.
