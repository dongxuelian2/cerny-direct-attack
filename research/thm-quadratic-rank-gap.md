---
id: T-QUADRATIC-RANK-GAP
status: proved
statement: "For fixed a,c>0 in strongly connected synchronizing n-state DFAs write r for minimum rank by length and Δ for diameter. Let K=⌊cn³⌋, 0≤s≤K integral, r(K)≥an, r(s)≤(1+1/128)r(K) and t=⌈2(s+nΔ)log₂(2n)⌉. Then s+Δ(1+[r(s)−r(t)]₊)≥c' n²/log(2n) for all sufficiently large n with c'>0 depending only on a,c. In particular the bound holds on extracted cubic sequences with r(s)/n tending to the minimum subcubic density α and s=o(n³)."
requires: [T-FINITE-RANK-LOSS, R-RANK-GAP, D-RESET-SCALES]
---

# The rank loss required near the quadratic scale

[Route](main-subcubic.md) · Uses [T-FINITE-RANK-LOSS](thm-finite-rank-loss.md), [R-RANK-GAP](cor-rank-gap.md) and [D-RESET-SCALES](def-reset-scales.md)

The first application of the finite estimate uses a long
interval. A second application on a shorter interval can
then use a much smaller number of state routes.

*Proof.* We may assume $s\le n^2$ since larger $s$ already
gives the conclusion. Thus $s\le t\le K$ for all sufficiently
large $n$. Put $g=r(s)-r(t)$. With $T=n$ we have
$U\ge r(K)/2$ and the rank difference through $K$ is at
most $U/64$. For $t\le h\le K$ the
[finite estimate](thm-finite-rank-loss.md) gives
$$
                  r(t)-r(h)\le n^{-2}+C_c h/n^2.                  \tag{4}
$$
Take
$$
       H=\max\{t,\lfloor (c/4)(g+1)n^2\rfloor\}\le K.
$$
If $H=t$, then $r(s)-r(H)=g$. Otherwise (4) gives
$r(s)-r(H)=O_c(g+1)$. In either case $H\ge (c/8)(g+1)n^2$
for all sufficiently large $n$. Since $r(H)\ge r(K)$ and
$r(s)-r(H)\le r(H)/128$, the finite
[rank gap](cor-rank-gap.md) implies
$$
   (g+1)n^2\le C_{a,c}(g+1)\big(s+n+(g+1)\Delta\big)\log(2n).
$$
Cancel $g+1$ and absorb the term $n\log(2n)=o(n^2)$.
This proves the assertion.

On a cubic sequence with $r(s)/n\to\alpha>0$, choose $c>0$
small enough that $r(\lfloor cn^3\rfloor)/n$ has a limit
greater than $\alpha/(1+1/128)$, using the
[definition of $\alpha$](def-reset-scales.md). The hypotheses
hold eventually, with $a=\alpha/2$. $\square$

In particular, if $s=o(n^2/\log n)$ already attains density
$\alpha$, the state diameter must satisfy
$\Delta=\omega(n/\log n)$, since $t=o(n^3)$ and $g=o(n)$.
Even for linear diameter a further $\Omega(n/\log n)$ states
must disappear by $O(n^2\log n)$ letters. This is compatible
with equality of the limiting densities. The argument does
not assume a rate at which those densities converge.
