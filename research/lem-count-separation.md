---
id: L-COUNT-SEPARATION
status: proved
statement: "For fixed d and bounded β∈ℝ^d with first entry bounded away from zero, along a subsequence some subspaces V and fixed γ>0 separate integral rows b of norm n^o(1). Uniformly, |bβ|≤n^(−γ) on V and ≥n^(−o(1)) off V. V annihilates a column with nonzero first entry."
requires: []
---

# Separating the phases of sparse periodic sums

[Route](main-phases.md)

<a id="global-phase-separation"></a>

We give a way to use dependent count rows. The residual row
may have growing mass. We transport it to cycles with few hits
per test and recover its contribution one group of periods at
a time. Small integer relations between the original densities
will be imposed exactly in a final change of coefficients.

**Lemma XXXIV.** Let $d$ be fixed and let $\beta\in\mathbb R^d$
vary with $n$, with bounded entries and first entry bounded away
from zero. After subsequence extraction there are subspaces
$V\subset\mathbb R^d$ and a fixed $\gamma>0$ with these properties.

* For integral rows $b$ of norm $n^{o(1)}$ in $V$,
  $|b\beta|\le n^{-\gamma}$.
* Outside $V$ such rows satisfy $|b\beta|\ge n^{-o(1)}$.
* There is a column $\beta'$ annihilated by $V$ whose first entry
  is nonzero.

The assertions apply uniformly to families with a common
$n^{o(1)}$ upper bound on their norms. Here and below such bounds
allow zero entries and zero vectors.

*Proof.* On a further subsequence maximize the number of
independent integral rows with norms $n^{o(1)}$ and pairings
bounded by $n^{-c}$ for some common fixed $c>0$. Use the zero
space if this number is zero. Take their span for $V$. A nonzero
square minor has absolute value at least one, so expressing any
row in the first assertion costs $n^{o(1)}$ by Cramer's rule.
Take $\gamma=c/2$, or any positive constant for the zero space.
Violation of the second assertion even on a subsequence would
enlarge the chosen list. The first coordinate row lies outside
$V$ for large $n$, proving the third assertion. $\square$
