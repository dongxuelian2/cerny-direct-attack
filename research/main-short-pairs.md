# Safe rows, Johnson adjacency and short-pair graphs

[All topics](../main.md) · [Node index](index-short-pairs.md)

## Target

Given a layer [$P_h$](def-short-pairs.md) and an initial $s$-set, prove a compression deadline from the geometry of the safe rows. Aim to replace enumerations by arguments that work over arbitrary finite alphabets.

## Current Result

Before compression, the family $R_d$ of actual images grows strictly by [L-PREFIX-GROWTH](lem-prefix-growth.md). For the complete family of $t\ge2$ independent $s$-sets of $P_H$, proper support, no isolated Johnson row and separation of the external $P_h$ boundary give $c(S)\le H+t-1$ under [T-JOHNSON-BOUNDARY](thm-johnson-boundary.md). [L-PREFIX-REDUCTIONS](lem-prefix-reductions.md) records where these mechanisms replace earlier local checks.

## Proof Routes

- **Actual images.** Combine [exit capacity](lem-prefix-capacity.md), [single-target entry](lem-prefix-target.md), [Johnson adjacency](lem-johnson-map.md), [boundary support](lem-johnson-prefix.md) and [connected propagation](lem-johnson-component.md). [Intersection capacity](lem-intersection-capacity.md) and [support closure](lem-support.md) work on common protected subsets.
- **Near-maximum rows.** [Maximum-family closure](thm-maximum-closure.md) → [one exchange](lem-one-exchange.md) → [two](thm-two-exceptions.md) or [three exceptional rows](thm-three-exceptions.md). For stars distinguish [disjoint holes](thm-disjoint-holes.md) from [common holes](thm-common-hole.md). The latter feed [the seven-layer core](thm-common-hole-core.md).
- **Named cores.** [A missing edge of K₅](thm-double-core.md) and [triangular exchange holes](def-triangle-holes.md) have different arguments. [C-TRIANGLE-DOMAINS](calc-triangle-domains.md) identifies the surviving computational dependencies.
- **Rank.** [Shared layer budgets](lem-global-layers.md) and [safe words](thm-safe-word-rank.md) feed [penultimate rank](lem-penultimate.md). For a tight layer, use [peeling](lem-peeling.md) and [clique exclusion](lem-tight-cliques.md) separately.

## Obstructions

[Four safe rows](fail-four-row-closure.md) alone do not enforce the common-hole conclusion. Testing rows independently loses actual reachability, common kernel and shared-word constraints. [Independent controls](calc-structural-controls.md) check the reductions on bounded domains.

## Next Steps

For [codimension four](main-four.md), treat shapes 2 and 4 in [C-TRIANGLE-DOMAINS](calc-triangle-domains.md). For [codimension five](main-five.md), try [distant exceptions](lem-far-exceptions.md) and [pointwise closure](lem-support-closure.md) beyond three exceptional rows. State where the support is proper and which letters act simultaneously.
