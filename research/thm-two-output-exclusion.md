---
id: T-TWO-OUTPUT-EXCLUSION
status: proved
statement: "On strongly connected synchronizing sequences of diameter Δ let x≥0 have mass n, ∅≠F⊊Q, xM_w b_F=c+o(1) uniformly through H, 0<c₀≤c≤M. Let y be a convex combination of xM_s/ρ for |s|≤L, 1≤ρ=O(1), with all positive entries off E uniformly o(1) from positive integers. For h=1+|E| and b≥max{n,|ut|}, if L+h nΔ+h²b=o(H) then |(Qu∩F)t|≥3 eventually."
requires: [L-DIAMETER-PROTECTION, R-LINEAR-TWO-OUTPUTS]
---

# Excluding two outputs without a given protected point

[Route](main-rank-ratios.md) · Uses [L-DIAMETER-PROTECTION](lem-diameter-protection.md) and [R-LINEAR-TWO-OUTPUTS](cor-linear-two-outputs.md)

*Proof.* Suppose $G=(Qu\cap F)t$ has at most two points on a
subsequence. Routing an atom to $F$ bounds $\|xM_w\|_\infty$
by $M+1$ through $H-n$. Choose integers $D$ with
$$
              n\Delta+hb=o(D),\qquad hD=o(H).
$$
The mass condition gives $Qzu\cap F\ne\varnothing$ whenever
$|z|+|u|\le H$. In particular $G$ is nonempty, and $Qzut$
must meet $G$ for every such $z$.

Pick $p\in G$. If $p\in Qwut$ for every $|w|\le D$, then
[L-DIAMETER-PROTECTION](lem-diameter-protection.md) protects $p$
on $Qut$ through $B=\lfloor D/(16(M+1))\rfloor$ for all large $n$.
The row $y$ reads $c/\rho+o(1)$ on $F$ through $B$, since
$L+B\le H$.
[R-LINEAR-TWO-OUTPUTS](cor-linear-two-outputs.md) with $v=ut$
contradicts $|G|\le2$ since $hb=o(B)$.

Otherwise for some $|w|\le D$ the image $Qwut$ misses $p$.
It meets $G$ in exactly one point $q$. Put $v=wut$. For
$|z|\le H/2$ we have $Qzwu\cap F\ne\varnothing$, so
$q\in Qzv$.
[L-DIAMETER-PROTECTION](lem-diameter-protection.md) protects
$q$ on $Qv$ through $B=\lfloor H/(32(M+1))\rfloor$ eventually.
Now $h(n+|v|)=o(B)$, and the same corollary with this $v$
and the original $u,t$ again gives a contradiction. $\square$

The first case pays for $h$ uses of $ut$ inside the shorter
horizon $D$. In the second case the new word may cost $D+b$
but its protected point survives for a fixed fraction of $H$.
Only the original target $F$ needs the mass estimate.
