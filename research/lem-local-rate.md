---
id: L-LOCAL-RATE
status: proved
statement: "For transitive permutation letters on n≥2 points let a symmetric real array μ have μ(xa,ya)≥μ(x,y)−1 for each letter a and K≥1 values separated by ≥64n. Put p=n/K, J=1+⌊log₂ n⌋ and F=min(p³J⁴+p²J⁶,p²J⁸). For every real row y some word g of length 1 to n has ‖yM_g−y‖²≥c|g|(max y−min y)²/F, for an absolute c>0. For centered y one may use ‖y‖²/n in place of the squared range."
requires: [D-ACTIONS, L-LOCAL-TRANSPORTS, L-LOCAL-BANDS, L-SCALED-BANDS]
---

# A displacement rate using all neighbourhood sizes

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md),
[L-LOCAL-TRANSPORTS](lem-local-transports.md),
[L-LOCAL-BANDS](lem-local-bands.md)
and [L-SCALED-BANDS](lem-scaled-bands.md)

For nonconstant $y$ put
$$
 A=\max_{1\le |w|\le4n}\frac{\|yM_w-y\|^2}{|w|},
 \qquad r_1=2(J+2+\sqrt p)\sqrt A,\quad r_2=2(J+2)\sqrt A .
$$
Transitivity gives $A>0$. The local bands lemma gives $p\ge1$.
We relate the range of $y$ to $r$. This uses no bound on
representatives of inverses of arbitrary permutations.

## One transport scale for each size

For $r=r_1$ and $s_x=|\{v:|y(v)-y(x)|\le r\}|$ we claim
$$
 \sum_x 1/s_x=O(pJ).                                     \tag{1}
$$
For each power of two $S\le n$ consider $S\le s_x<2S$.
If $8pS>n$ their contribution is at most $n/S<8p$.
Otherwise use $L=\lceil8pS\rceil\le n$ in the local bands lemma.
The size bound $s_x\le L/(4p)$ holds throughout this class.
Outside the exceptional set the contribution is at most $256p$.
Inside it the contribution is at most
$$
 \frac{64pLA}{S r^2}\le\frac{576p^2 A}{r^2}\le144p ,
$$
as $L\le9pS$. There are at most $J$ classes, proving (1).

## Scales depending on the distance

At $r=r_2$ the [scaled comparison](lem-scaled-bands.md)
gives
$$
 \sum_x 1/s_x=O(pJ^2).                                   \tag{2}
$$
This trades one logarithm in the count for a radius independent
of $p$. The smaller radius will improve the power of $p$.

## Charging intervals of rapidly changing density

For either radius divide the real line into consecutive half-open intervals of
length $r$. The occupied intervals have consecutive indices.
Indeed along a directed path from a point of minimum value to
one of maximum value, each step changes the value by at most
$\sqrt A<r$.

Let $b_i$ count the points in interval $i$, with zero counts
outside the occupied range. All points in that interval have
$s_x\le b_{i-1}+b_i+b_{i+1}$. Call a positive count a peak
for this argument if neither neighbouring count is more than
twice as large. Each such interval contributes at least $1/5$
to the reciprocal sum. From any other occupied interval, repeatedly move to
a neighbour of more than twice the count. In at most $J$ steps
a peak is reached, since counts start at least one and stay at
most $n$. Each peak can be charged by at most $2J+1$ intervals.
Thus there are $O(pJ^2)$ occupied intervals in (1) and
$O(pJ^3)$ in (2). This last count
allows a large change of density across a single boundary.

It follows that
$$
 (\max y-\min y)^2=O\big(\min(p^2J^4 r_1^2,p^2J^6 r_2^2)\big)
                  =O(FA).
$$
Split a maximizing word into at most four nonempty segments of
length at most $n$. Its displacement norm is at most the sum of
the individual norms measured on $y$, by telescoping and
orthogonality of every suffix. By Cauchy–Schwarz the squared
displacement is at most four times the sum of the individual
squares. Thus at least one segment retains rate $A/4$.
For a constant row use any letter. A
centered row has range at least $\|y\|/\sqrt n$, which proves
the second assertion. The [reset estimate](thm-local-returns.md)
uses both forms. The [single-scale estimate](lem-permutation-rate.md)
can still be stronger when the directed diameter is small or
the separated values are few.
