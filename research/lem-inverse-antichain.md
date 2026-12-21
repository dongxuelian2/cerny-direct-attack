---
id: L-INVERSE-ANTICHAIN
status: proved
statement: "Thin the weighted packing to a mass interval of width 1/8 with discrepancy <1/4 through H. For inverse sets U,V of retained blocks through h≤H−n, Ut⊆V implies t⁻¹V=U whenever |t|+h≤H−n."
requires: [T-WEIGHTED-PACKING, L-SINGLE-PARTITION]
---

# A common antichain of inverse sets

[Route](main-inverse.md) · Uses [T-WEIGHTED-PACKING](thm-weighted-packing.md), [L-SINGLE-PARTITION](lem-single-partition.md)

There is a useful discrete consequence of the mass estimate. In Theorem 2,
thin each family to one interval of width $1/8$ for $m_F$ by taking
the most populated interval of a fixed grid on $[0,B]$. A positive
density survives, and (7) persists because its terms are nonnegative.
The same thinning applies to the single partition on the prescribed
window. In either case let $H$ be the window length and take $n$
large enough that the discrepancy is below $1/4$. We may prescribe
$H_n\ge 2n$ in the shorter-window version.

For $h\le H-n$ put
$$
 \mathcal U_h=\{w^{-1}F: |w|\le h,\ F\text{ retained}\}.
$$
All these sets are nonempty and the distinct members form an antichain.
Indeed suppose $U=v^{-1}F\subsetneq w^{-1}G=V$. Route a point of
$x$-mass at least one to $V\setminus U$ by a word $p$ of length at
most $n-1$. Then
$$
 1\le xp(V)-xp(U)=xpw(G)-xpv(F)<1/8+2/4,
$$
a contradiction. Nonemptiness follows from $m_F\ge3/4$ and the
discrepancy bound. More generally for any $U,V\in\mathcal U_h$ and
$|t|+h\le H-n$ one has the implication
$$
 Ut\subseteq V \quad\Longrightarrow\quad t^{-1}V=U. \tag{12}
$$
Indeed $U\subseteq t^{-1}V$ and both sets belong to the larger family.
This conclusion prices mixed words, including the cost of entering
the inverse family.

In particular if $t$ is constant on $U$ and $|t|+h+2n\le H$, then
the full fibre of $t$ at that value is exactly $U$. Route the value
into a retained set $F$ by a word $p$ of length at most $n-1$ and
apply (12) to $tp$ and $V=F$. If $U=\{q\}$, this forbids every
merger involving $q$ in that time range. Also every word of length
at most $H-h$ has $q$ in its image, by nonemptiness applied to the
corresponding longer inverse set. Thus a singleton in this family
simultaneously incurs the avoidance and compress-with-another
obstructions of [Szykuła, Sections 2.2–2.3](https://arxiv.org/abs/2608.24245).

For the shorter window there is also a quantitative integer test.
Write $\theta=\sqrt{H_n}/n$ as above. If
$$
 b=\sum_i c_i({\bf1}_{v_i^{-1}F_i}-{\bf1}_{w_i^{-1}F_i})
 \ge0,\qquad b\ne0
$$
with integer coefficients and both word lengths at most $H_n-n$,
then $\sum_i|c_i|\ge1/(2\theta^{1/4})$. Route mass at least one to
a positive entry of $b$ and apply the discrepancy bound to each
pair. This is the positive-column test of PR 37 on the same partition
as (4).

Consequently, for any prescribed $2n\le H_n=o(n^2)$, one may require
(4), the common antichain, (12) and the integer test together in the
equivalence of Theorem 1, after allowing a new fixed block size.
Sufficiency of these conditions for cubic delay follows from (4)
alone. The least size used in Section 1 is minimized over (4) alone.
