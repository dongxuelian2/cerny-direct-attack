---
id: T-PROTECTED-OUTPUT
status: proved
statement: "Under Lemma XLVI, if P=v⁻¹{p} meets every image through H, then for q∈Qv∖{p}, |v|+⌊2nM/T⌋(2|v|+2(n−1)+μ(p,q))>D. For v empty every merger involving p costs more than H²/(16n²M)−2(n−1)."
requires: [L-UNAVOIDABLE-MASS]
---

# Separation of an unavoidable selected output

[Route](main-selectors.md) · Uses [L-UNAVOIDABLE-MASS](lem-unavoidable-mass.md)

**Theorem XLVII.** In [Lemma XLVI](lem-unavoidable-mass.md) suppose $P=v^{-1}\{p\}$
belongs to $\mathcal P$. For every $q\in Qv\setminus\{p\}$,
$$
   |v|+G\big(2|v|+2(n-1)+\mu(p,q)\big)> D.                          \tag{AA12}
$$
Here an infinite merge time satisfies the inequality. In particular
for $v$ empty the minimum time to merge $p$ with another input
is greater than $H^2/(16 n^2 M)-2(n-1)$.

*Proof.* Take a word $t$ merging $p,q$, a point $b$ with $bv=q$,
a route $s$ taking $p$ to $b$, and a route $r$ taking $pt$ into
$P$, both routes of length at most $n-1$. Define
$$
                    g=v s v t r,\qquad E=(vs)^{-1}P .
$$
Since $b\notin P$, the sets $P,E$ are disjoint. Inputs in $P$
reach $q$ under $vsv$, while inputs in $E$ reach $p$. Thus
$Pg\subseteq P$ and $Eg\subseteq P$. It follows that
$$
                P,\ E,\ g^{-1}E,\ldots,(g^{G-1})^{-1}E
$$
are pairwise disjoint subsets of $(g^G)^{-1}P$. A point entering
$E$ at any of the indicated times stays in $P$ from the next
time onwards. If the left side of (AA12) were at most $D$, taking
$t$ shortest would give $G|g|+|v|\le D$. The displayed $G+1$
sets would then all be inverse images of $P$ by words of length
at most $D$, since $|vs|\le |g|$. All lie in one fibre of $g^Gv$,
contradicting [Lemma XLVI](lem-unavoidable-mass.md). For the final estimate use $D\ge H/2$
and $T\ge H/(4n)$. $\square$
