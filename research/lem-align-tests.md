---
id: L-ALIGN-TESTS
status: proved
statement: "Let a strongly connected synchronizing n-state DFA have a word t, a nonempty union P of fibres of t, and pw≠zw for all p∈Pt, z∈Qt∖{p}, |w|≤B. Take two coloured sets of ≤h companions of the same state x, each together with x independent through H≤B, and m₀ initially marked positions with different colours (absence allowed) separated from all other occupied positions and x through H. If 2h(n+|t|)≤H there is a common extension of length L≤(m−m₀)(n+|t|), m≤2h, after which the two sets admit representatives on a jointly independent union through H−L with x moved along the extension. They preserve each colour count and its reading on every inverse of P for all words, and differ in exactly m positions."
requires: [D-ACTIONS]
---

# Aligning two sets of labelled companions

[Route](main-pair-orbits.md) · Uses [D-ACTIONS](def-actions.md)

The two original sets can overlap and points of one set
may merge with points of the other. A colour is a member
of a finite list. Each occupied position has one colour
in its own set. An absent position has colour zero, outside
that list. The initial marks are positions in the union.
Independence through $H$ means injectivity under every word
of length at most $H$. The distinguished state $x$ is outside
both sets.

For clarity, the representatives give exactly the readings
of the **extended** sets. One common word $d$ moves $x$ and
both sets. For each colour $i$, each set $S$ with colour
class $S_i$, and its representative with class $S'_i$, we
require
$$
        |S'_i|=|S_i|,\qquad
        |S'_i\cap w^{-1}P|=|S_i d\cap w^{-1}P|
                                     \qquad(w\in\Sigma^*).         \tag{1}
$$
There is no claim that one word sends the original sets
onto both representatives.

## Marking discrepancies

*Proof.* Carry the colours forward in each set, keeping
marked positions marked. At all times the marks are
separated from each other, from the distinguished state
and from the unmarked points of **both** sets through
the remaining horizon.

For each colour let $z$ be the difference of the two
indicator rows on the unmarked positions of that colour.
If for some such $z$, some $p\in Pt$ and some word $w$,
$$
                      zM_{wt} b_{\{p\}}\ne0,                       \tag{2}
$$
there is a witness with $|w|\le n$. Indeed the span of the
rows $zM_w$ stabilizes by that length, since an equality
of consecutive spans makes the span invariant under every
letter. Append $wt$ and mark $p$. Each set is still
individually independent, so (2) gives different colours
at this position, including the possibility of absence in
one set. No previously marked position or distinguished
state is there by the maintained separation. All current
positions now lie in $Qt$, so the hypothesis on $Pt$
establishes the required separation for the new mark.

A mark uses at least one of the original at most $2h$
companions. Thus if another detection is possible the cost
of it still fits the budget. The final length is at most
$(m-m_0)(n+|t|)$ where $m$ is the final number of marks.

When (2) fails for all choices, each unmarked difference
row has total sum zero. Test with a reset to any preimage
under $t$ of a point in $Pt$, using strong connectivity.
More precisely the two residual colour classes have the
same count on every inverse of $t^{-1}\{p\}$, $p\in Pt$.

Since $P$ is a union of fibres of $t$, summing over $p\in Pt$
gives the same count on every inverse of $P$. Keep the marks
with their respective colours, and use the first residual
set with its colours in **both** representatives. This proves
(1). Its union with the marks and $xd$ is independent through
the remaining horizon by individual independence of the first
set and separation at the marks. Exactly the marked positions
differ. $\square$

In particular the length depends on the number of differences
left in the two representatives. A common position with equal
colours is counted only once in the union and contributes
nothing to the length bound. See [selection with two available
outputs](thm-two-remaining-outputs.md).
