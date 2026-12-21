# Exact bounds at codimension four

<a id="frontier"></a>

[All topics](../main.md) · [Node index](index-four.md)

## Target

For codimension four prove both reachable-image extrema equal $\min(q,11)$. For the upper bound work with arbitrary $(n-4)$-sets in strongly connected synchronizing DFAs.

## Current Result

[T-FOUR-EXACT](thm-four-exact.md) gives the exact formula and, for $n\ge11$, pure compression within eleven. The upper bound uses finite exclusions. The binary witnesses are analytic. [T-FOUR-COVER](thm-four-cover.md) gives $c(S)\le h+5$ for $n\ge8,\ h\ge3$ if $\tau(P_h)\ge4$.

## Proof Routes

1. [Translate compression into covers](lem-adjacent-defect.md). The [45-core argument](thm-four-thirteen.md) gives thirteen. [The eighth layer](thm-eighth-layer.md) and [the support reduction](thm-nine-star.md) leave [73 graphs and 1,988 common safe domains](calc-low-domains.md). [Named actions](lem-low-actions.md) lead to [twelve steps](thm-four-twelve.md).
2. For delay twelve, split at $P_7$. [T-SEVENTH-LAYER](thm-seventh-layer.md) excludes the high-cover case with 91 core types. The low-cover case has [117 types and 10,142 named domains](calc-four-domains.md). Apply [two-step consistency](lem-four-action.md) and the exclusions in [T-FOUR-EXACT](thm-four-exact.md). See [structural replacements](main-short-pairs.md) for cases now proved by hand.
3. Combine [avoidance at small orders](lem-universal-bounds.md) with [faces](thm-first-faces.md), [cofinal witnesses](thm-cofinal.md) and [two blocks](thm-two-block.md). The [entrance proof](main-entrances.md) gives independent results on the $q=12,13$ strips.

## Obstructions

The cover implication fails at $h=2$ by [T-FOUR-COVER](thm-four-cover.md). One-letter actions chosen independently on different rows can disagree on the identities of isolated states. This is why the two-step test and shared alphabet matter.

## Next Steps

For an analytic replacement, start at [common safety](lem-common-domain.md) and [persistent omissions](lem-short-holes.md). Compare the remaining domain counts in [T-FOUR-EXACT](thm-four-exact.md) against [the reductions already discharged](lem-prefix-reductions.md) before adding a case.
