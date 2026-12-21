---
id: L-DIAMETER-PROTECTION
status: proved
statement: "In a strongly connected n-state DFA of diameter Δ, let x≥0 have mass n and ‖xM_w‖∞≤M for |w|≤H, where H≥2nΔ and n≥2. If p∈Qv and p∈Qwv through H, then |v|+⌊2M⌋(2|v|+2Δ+μ(p,q))>H−nΔ for every q∈Qv∖{p}."
requires: [L-SUFFIX-DOMINATION, T-PROTECTED-OUTPUT]
---

# Protection above the diameter scale

[Route](main-selectors.md) · Uses [L-SUFFIX-DOMINATION](lem-suffix-domination.md) and [T-PROTECTED-OUTPUT](thm-protected-output.md)

For sublinear diameter the loss in passing from avoidance to
separation can be bounded by a constant even below quadratic
time.

*Proof.* Apply [(Q1)](lem-suffix-domination.md) to $x$ and the
all-ones row, with $T=n$. In its proof every route costs at most
$\Delta$, so every sampled word and suffix costs at most $n\Delta$.
Put $P=v^{-1}\{p\}$ and $D=H-n\Delta$. The averaged row $y$
on the longer words satisfies
$$
    \|yM_s\|_\infty\le M,\qquad yM_s b_P\ge 1/2
                                     \quad (|s|\le D).
$$
Indeed each suffix followed by $s$ sends at least one state
into $P$, and (Q1) loses a factor of at most two. Thus one
fibre of a word through $D$ contains at most $\lfloor 2M\rfloor$
disjoint inverse sets $s^{-1}P$ with $|s|\le D$.

Use the absorption argument of
[(AA12)](thm-protected-output.md), taking both routes there of
length at most $\Delta$. Explicitly, if $b v=q$, take $pr=b$,
a shortest merger $t$ of $p,q$ and a route $a$ with $pta\in P$.
Then $g=vrvta$ sends both $P$ and the disjoint set $E=(vr)^{-1}P$
into $P$. For $G=\lfloor2M\rfloor$, the sets
$P,E,g^{-1}E,\ldots,(g^{G-1})^{-1}E$ are pairwise disjoint
and lie in one fibre of $g^Gv$. If the claimed inequality fails,
all these costs are at most $D$, a contradiction. An infinite
merge time satisfies the inequality directly. $\square$
