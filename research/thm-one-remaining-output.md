---
id: T-ONE-REMAINING-OUTPUT
status: proved
statement: "In a strongly connected synchronizing n-state DFA of diameter Δ let p∈Qv stay separate from Qv∖{p} through B. For a,q∈Q, C⊆Q∖{a}, |C|=h, F⊆Q and d≥0 suppose all pairs in {z∈F:μ(q,z)>d} merge within d. If L=Δ+h(2n+|v|), L+d≤H≤B and {a}∪C is independent through H, some |w|≤L sends a to q with Cw disjoint from F. With only μ(a,b)>H for b∈C the same holds on increasing L by h(Δ+|v|)."
requires: [T-PAIR-FANS]
---

# Excluding companions when only one output remains

[Route](main-pair-orbits.md) · Uses the span argument of [T-PAIR-FANS](thm-pair-fans.md)

Here $\mu(q,q)=0$. The diameter condition uses a separate merger
for each pair. In particular it holds with $d=|t|$ if
$|Ft\setminus\{qt\}|\le1$. This includes prescribing a point of
$F$ when $|Ft|\le2$.

## Two prefixes with the same first image

Suppose $x$ and a nonempty set $S$ of other points are together
independent through $2n+|v|$. There exist $s_1,s_0$, both ending
in $v$ and of length at most $2n+|v|$, such that
$$
              xs_1=xs_0,\qquad p\in Ss_1,\qquad p\notin Ss_0.
$$
Indeed let $D$ be the set of first images $xuv$ with $|u|\le2n$
and $p\in Suv$. Independence gives $p\notin D$. If no two such
prefixes exist, then
$$
          \mathbf1_S M_u M_v b_{\{p\}}=e_x M_u M_v b_D
                          \qquad (|u|\le2n).
$$
As in [(AG3)](thm-pair-fans.md), the rows
$(\mathbf1_S M_u,e_x M_u)$ through $2n$ span the rows at all
lengths. At a reset to a preimage of $p$ under $v$, the two
sides are $|S|$ and zero. This proves the assertion.

## Removing a companion

*Proof of the theorem.* Set $\ell=2n+|v|$. Use induction on $h$
in the independent case. With no companion a route of length at
most $\Delta$ suffices. Otherwise use the two prefixes with
$x=a$, $S=C$. At the common first image apply the induction
hypothesis to $Cs_1\setminus\{p\}$, with $H-\ell$ in place of
$H$. This is a set of $h-1$ companions with the required
independence. We obtain a suffix $r$ of length at most $L-\ell$
taking the common image to $q$ and missing $F$ on that set.

If $pr\notin F$, use $s_1r$. Otherwise $\mu(q,pr)>d$ by
independence on the first prefix and the remaining budget.
Any $z\in Cs_0$ with $zr\in F$ also has $\mu(q,zr)>d$ by the
same argument on the second prefix. The diameter hypothesis
would give $\mu(pr,zr)\le d$. But $z\in Qv\setminus\{p\}$
and $|r|+d\le B$, contrary to protection. Hence $s_0r$ works.
The two choices share the entire suffix, so this step costs
only $\ell$ letters.

If only the pairs from $a$ are separated, first route each
successive companion position into $v^{-1}\{p\}$ and apply $v$.
This costs at most $h(\Delta+|v|)$. After its cut each routed
position stays separate from every different position present
there through the remaining budget. Earlier coincidences of
companions simply reduce their final number. No companion has
coincided with the first input. Apply the independent case on
the resulting set with the budget reduced by the prefix cost.
$\square$

The choice of prefix uses the answer on the smaller set. A
single path through the induction suffices for the length bound.
When two possible companion outputs can stay separate for more
than $d$ steps, a hit from the second prefix can coexist with
the hit from $p$. For that case see [averaging over prefix
laws](thm-prescribed-coordinate.md).
