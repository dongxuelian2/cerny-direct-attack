---
id: L-FIBRE-CAPACITY
status: proved
statement: "In a strongly connected synchronizing n-state DFA of diameter Δ let I(h) be the largest size of a set independent through h and C(h) the maximum mass of z≥0 with ‖zM_w‖∞≤1 through h. For minimum rank r, r((n−1)h)≤I(h)≤C(h)≤r(h). If T≥1 is integral, TΔ+|ut|≤h, x≥0 has mass n and xM_{wu} b_F≥c>0 through |w|≤TΔ, then C(h)c(1−(1−1/n)^T)≤n|(Qu∩F)t|."
requires: [L-SUFFIX-DOMINATION, D-RESET-PROFILE]
---

# Occupancy bounds from the opposite order of the two rows

[Route](main-rank-ratios.md) · Uses [L-SUFFIX-DOMINATION](lem-suffix-domination.md) and [D-RESET-PROFILE](def-reset-profile.md)

All horizons here are nonnegative integers. Charges on initial
states are nonnegative. Their maximum total subject to unit
capacity on every fibre of every word through $h$ is $C(h)$.
Restricting to integer charges gives $I(h)$ since the empty
word bounds each charge by one. This linear program uses
actual fibres. Its reciprocal is the synchronizing probability
function in the row-player formulation of
[Gonze and Jungers](https://arxiv.org/abs/1410.4034).
Normalize a nonzero feasible row by its total mass, or divide a
probability row by its largest fibre reading. One may also impose all the
[clique inequalities](lem-fractional-cliques.md) for the graph
of pairs mergeable through $h$.

*Proof.* Compress $Q$ as long as the current set admits a
strict drop within $h$ letters. There are at most $n-1$ drops.
The final set is independent through $h$ and has size at
least $r((n-1)h)$. Summing the capacity constraints on a
partition of minimum rank through $h$ proves the upper
bound $C(h)\le r(h)$.

Take a maximizing row $z$, and apply
[(Q1)](lem-suffix-domination.md) with starting row $nz/C(h)$
and comparison row $x$. With $d_T=1-(1-1/n)^T$, this gives
a random word $a$ and suffix $b$ of length at most $T\Delta$
such that
$$
               \mathbb E zM_a\ge (C(h)/n)d_T\mathbb E xM_b.
$$
The construction uses routes of length at most $\Delta$ and
works for every $T$, since the unused mass is $n$ times the
next parcel size. Append $u$ and test $F$. The left hand side
is at most $|(Qu\cap F)t|$ by the unit bounds after $aut$.
The right hand side is at least $(C(h)/n)d_T c$. This proves
the assertion. $\square$

The same law works for all $u,F,t$ within budget with that
comparison row. The final word $t$ is charged only to the
capacity constraint. No estimate of $x$ after $t$ is used.
For a feasible row of mass $m>0$ one may replace $C(h)$ by
$m$ throughout. In particular with an independent set as
its support and unit weights, the expected deficit from
occupying all $j=|(Qu\cap F)t|$ outputs using inputs sent
into $F$ is at most $j-md_Tc/n$.
