---
id: T-OUTPUT-LIFETIMES
status: proved
statement: "On strongly connected synchronizing sequences of diameter Δ let x≥0 have mass n, ∅≠F⊊Q, xM_w b_F=c+o(1) uniformly through H, 0<c₀≤c≤M. Let y be a convex combination of xM_s/ρ with |s|≤L=o(H), 1≤ρ=O(1), with all positive entries off E uniformly o(1) from positive integers. Put h=1+|E|, b≥max{nΔ,|u|}, e₁=1, e₂=2, eⱼ=2j−7/3 for j≥3. For fixed j≥1, h^{eⱼ}b=o(H) forces |Qu∩F|>j eventually."
requires: [L-DIAMETER-PROTECTION, R-LINEAR-TWO-OUTPUTS, T-TWO-OUTPUT-EXCLUSION]
---

# Successive losses of outputs of a calibrated target

[Route](main-rank-ratios.md) · Uses [L-DIAMETER-PROTECTION](lem-diameter-protection.md), [R-LINEAR-TWO-OUTPUTS](cor-linear-two-outputs.md) and [T-TWO-OUTPUT-EXCLUSION](thm-two-output-exclusion.md)

The cost of using a particular output depends on the time for
which it is unavoidable. Either that time suffices for selection
or one can go on with fewer outputs.

*Proof.* We argue by induction on $j$. Routing into $F$ bounds
the atoms of $xM_w$ by $M+1$ through $H-n$. The row $y$ reads
$c/\rho+o(1)$ on $F$ through $H-L$. In particular $Qu$ meets
$F$. If it meets $F$ at one point, that point lies in every
$Qwu$ for $|w|\le H/2$. Apply
[L-DIAMETER-PROTECTION](lem-diameter-protection.md) with this
window to protect the point on $Qu$ through
$B=\lfloor H/(32(M+1))\rfloor$ eventually.
[R-LINEAR-TWO-OUTPUTS](cor-linear-two-outputs.md) with $v=u$
and $t$ empty gives a contradiction for $hb=o(H)$.
For $j=2$ use [T-TWO-OUTPUT-EXCLUSION](thm-two-output-exclusion.md)
with $t$ empty.

Suppose $j\ge3$ and $1\le |Qu\cap F|\le j$. Write
$\beta_3=5/3$, $\beta_j=2$ for $j>3$. Choose integers $D$
such that
$$
             h^{\beta_j}b=o(D),\qquad h^{e_{j-1}}D=o(H).
$$
This is possible since $e_j=e_{j-1}+\beta_j$.
If some $|w|\le D$ omits any $p\in Qu\cap F$ from $Qwu$,
apply the induction
hypothesis with $wu$ and $D+b$ in place of $u$ and $b$.
The number of outputs in $F$ has fallen by at least one.

In the remaining case
[L-DIAMETER-PROTECTION](lem-diameter-protection.md) protects every
$p\in Qu\cap F$ on $Qu$ through $B=\lfloor D/(16(M+1))\rfloor$
for large $n$. Apply
[R-LINEAR-TWO-OUTPUTS](cor-linear-two-outputs.md) with $v=u$
and empty $t$. For $j=3$ use the conclusion for three
protected outputs. For $j>3$ use its last conclusion,
requiring just one protected output. The cost is
$O_j(h^{\beta_j}b)=o(B)$, and $L+B\le H$ eventually.
Either conclusion contradicts the output bound. $\square$
