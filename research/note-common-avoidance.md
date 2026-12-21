---
id: N-COMMON-AVOIDANCE
status: blocked
statement: "The fixed-target avoidance recursion and expected fibre discrepancy bounds do not yet give a common word with unbounded normalized avoidance efficiency on every linear packing of fixed-size disjoint blocks."
requires: [L-DIAMETER-AVOIDANCE, T-INTERVAL-AVOIDANCE, T-WEIGHTED-PACKING, L-SINGLE-PARTITION]
---

# A common word for many inverse sets

[Route](main-inverse.md) · Uses [L-DIAMETER-AVOIDANCE](lem-diameter-avoidance.md), [T-INTERVAL-AVOIDANCE](thm-interval-avoidance.md), [T-WEIGHTED-PACKING](thm-weighted-packing.md), [L-SINGLE-PARTITION](lem-single-partition.md)

For a family $\mathcal F$ of disjoint $k$-sets let $D_{\mathcal F}(w)$ count the sets missed by $Qw$. [The packing criterion](thm-packing.md) permits a word to miss many blocks at once, even when one specified target has quadratic avoidance cost. Start at [the least obstructing block size](lem-minimal-packing.md).

Suppose $F$ cannot be avoided within $Tn^2$ letters. For shorter $u$, whenever $u^{-1}F$ is nonempty and proper it cannot be avoided within the remaining budget. Otherwise concatenate the avoiding word and $u$. Bound the **pairwise merge diameters** of this whole inverse family to apply [the diameter lemma](lem-diameter-avoidance.md). In [the interval recursion](thm-interval-avoidance.md), try to charge the preimages actually exposed instead of paying for the previous worst word at every level. The missing step is a useful common word for many blocks.

Another possibility starts from the common law in [the mass argument](thm-overflow.md) or [weighted packing](thm-weighted-packing.md). Try to replace the real row by an approximately integral one with enough control for every test of length $O(n)$. If the input count to a proper target were forced to be one fixed integer strictly between zero and total mass for all words through $n-1$, row-space stabilization would extend it to every word. A reset contradicts that extension. The required implication from weighted discrepancy to this integer constraint is open.

A small mean square deviation for each word allows a different bad word for each fibre. Interchanging the maximum and the expectation needs an argument. The existing design estimate loses a dimension factor. A minimizing word of length $o(n^3)$ cannot be used as a free return in a quadratic budget.
