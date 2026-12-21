# Protected outputs and exact inverse relations

[All topics](../main.md) · [Node index](index-selectors.md)

## Target

On a hypothetical strongly connected sequence with $\operatorname{rt}\ge\delta n^3$ for fixed $\delta>0$, how long does it take to isolate or avoid one output? Which inverse relations survive changes to the word order?

## Current Result

[Quadratic protection](cor-quadratic-protection.md) gives a word $v$ of length $o(n^2)$ selecting a protected point $p$. On another scale [Theorem XLIX](thm-polynomial-relation.md) gives $|v|\le n^{2-\xi}$ and protection through $B=n^{2-o(1)}$ on a subsequence. Through the joint budget $B/4$, every relation on at most $n^{\xi/2}$ inverse columns of its fibre on one image has coefficient sum zero over every field.

## Proof Routes

- **Protection.** [One common mass row](lem-unavoidable-mass.md) → [avoidance versus merging](thm-protected-output.md) → [two-sided protection](cor-quadratic-protection.md) → [a polynomial lower bound for relations](thm-polynomial-relation.md).
- **Delete inputs.** [Forward erasure](thm-forward-erasure.md) keeps the original ground set. [Prefix elimination](prop-column-elimination.md) restricts the image. The operations have different hypotheses and budgets.
- **Count hits.** [Stable coupling](lem-stable-coupling.md) → [integer capacity](thm-integer-capacity.md) → [selector exclusions](cor-capacity-selectors.md). A separate [common random prefix](thm-common-prefix.md) gives [two hits](cor-two-hits.md) or [one fewer output](thm-fewer-hits.md) under the corresponding mean bounds.

## Obstructions

The word in the first protection result may consume almost the full quadratic scale. In the second the horizon need not be a fixed positive multiple of $n^2$. A high-probability assertion for each test under a common law does not ensure all tests succeed simultaneously.

## Next Steps

Use [both orders of extension](note-extension-orders.md) on one image, then compare the resulting exceptional input sets with [individual selection](main-pair-orbits.md). For small state diameter the [integer rank restrictions](main-rank-ratios.md) give an independent bound on selector length.
