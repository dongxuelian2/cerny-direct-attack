---
id: L-RANK-INTERSECTIONS
status: proved
statement: "In a strongly connected n-state DFA with minimum rank r and diameter Δ, take X=Qa, Z=Qu of sizes m,R, integer T≥1, and d=max_{|v|≤TΔ}(m−|Xva|). For any word w put e=R−r(2|u|+TΔ+|a|+|w|). The sum of positive parts, for either sign, of |X∩w⁻¹F|−m/R over fibres F of u is ≤d+m(1−1/n)^T+me/R."
requires: [L-STABLE-COUPLING]
---

# An integer comparison on every later partition

[Route](main-rank-ratios.md) · Uses [L-STABLE-COUPLING](lem-stable-coupling.md)

The test partition can be chosen after both $X$ and $w$.
There is no distribution on test partitions in this estimate.

*Proof.* Apply [the coupling](lem-stable-coupling.md) with row
$n\mathbf1_Z/R$ and image $X$. Scale the result by $m/n$.
This gives a convex combination $y$ of $(m/R)\mathbf1_Z M_{va}$
for $|v|\le T\Delta$ with
$$
          \tfrac12\|y-\mathbf1_X\|_1\le d+m(1-1/n)^T .
$$
For every such $v$, $Z v a w u\subseteq Z$ misses at most
$e$ points. Consequently $yM_{wu}$ is within $2me/R$ in
$\ell^1$ of $(m/R)\mathbf1_Z$. Pushforward contracts this
norm. The two compared rows have equal total mass, so the
sum for either sign is at most
$$
                  D=d+m(1-1/n)^T+me/R.                             \tag{5}
$$
This proves the assertion. $\square$

## The remainder modulo the later rank

Write $m=kR+j$ with $0\le j<R$. For integral counts on
$R$ cells of total $m$, the sum of excesses above the mean
is at least $j(1-j/R)$. Transferring one unit from a largest
count to a smallest one while they differ by at least two
never increases the sum, and the final counts are $k,k+1$.
It follows that
$$
                      j(1-j/R)\le D .
$$
In particular $m$ is within $2D$ of a multiple of $R$.
If $D=o(R)$ and $m/R$ is bounded, let $k_0$ be the nearest
integer to $m/R$. All but $O(D)$ counts equal $k_0$, since
the sum of absolute errors from $k_0$ is at most $4D$.

This gives another proof of the [integer rank
ratios](thm-integer-ratios.md) without optimizing a mass row.
Take $a$ minimizing at a continuity point $p>1+\gamma$,
$T=\lceil 4n\log(2n)\rceil$, and $u$ minimizing at a later
continuity point $q$ with positive limiting rank density.
Then $d,e=o(n)$ uniformly for $|w|\le C n^q$ with any
fixed $C$. This also works with $u$ any subcubic sequence
attaining $\alpha>0$ and $|w|$ in any prescribed subcubic
window. In the latter case the lower rank bound follows
directly from the definition of $\alpha$. The exceptional
cells may depend on $w$. For a bound on the size of $d$
at finite scales see [T-FINITE-RANK-LOSS](thm-finite-rank-loss.md).
