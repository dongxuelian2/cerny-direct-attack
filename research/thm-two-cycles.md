---
id: T-TWO-CYCLES
status: proved
statement: "Every strongly connected synchronizing complete DFA with a permutation letter having two cycles and maximum letter indegree D has reset length O(n^(20/7)D^(2/7))."
requires: [L-FIBRE-PRICE, L-CYCLE-COUNT]
---

# Two cycles and the first change of count

[Route](main-cycles.md) · Uses [L-FIBRE-PRICE](lem-fibre-price.md), [L-CYCLE-COUNT](lem-cycle-count.md)

**Other hypotheses.** See [two cycles of a short word](thm-two-directed-cycles.md) for arbitrary incoming trees and other letters. The estimate here retains its explicit indegree dependence.

<a id="cycle-two"></a>

Fix any nonnegative row $x$ of mass $n$. For $1\le |F|\le A$,
$F\ne Q$, we claim a discrepancy of at least
$\epsilon=1/(128DA^2)$ through length $2n$. Order the densities of
$xP$ on the two cycles as $p\ge q$, so $p\ge1$, and put $\beta=q/p$.
Write $H_w,J_w$ for the two counts of $w^{-1}F$, with subscript zero
for the empty word. If all discrepancies are smaller than $\epsilon$,
comparing $xPw(F)$ and $xP(F)$ gives for $|w|\le n$
$$
       |H_w-H_0+\beta(J_w-J_0)|<e,\qquad e=2\epsilon .
$$
Some $H_w$ differs from $H_0$ by the span argument. Take a shortest
such $w=fv$. Since $H_v=H_0$, we have $\beta J_v\le\beta J_0+e$, so
$$
       \beta J_w\le D\beta|v^{-1}F|\le D(\beta A+e).
$$
The integer change in $H$ has magnitude at least one. Hence
$1\le(D+1)(e+\beta A)$, giving $\beta\ge1/(4DA)$.

Now $J_w\le(A+e)/\beta$. If two count differences are independent,
their determinant has absolute value at least one. Adding $\beta$
times the second coordinate to the first in both vectors bounds that
determinant by $4Ae/\beta<1$. In dimension one the span is the line of
$(c_1,c_2)$, where every nonzero integer vector has same-sign entries
and first coordinate of magnitude at least one. This also contradicts
the discrepancy inequality.

Apply (1) with $A=8s$, $H=2n$ and $\gamma=\epsilon/\sqrt H$.
The two costs are $O(n^2D^2s^6)$ and $O(n^3/s)$.
Taking $r=\lceil n(D^2/n)^{1/7}\rceil$ for $D^2<n$ gives
$O(n^{20/7}D^{2/7})$. For $D^2\ge n$ the pair bound suffices.
