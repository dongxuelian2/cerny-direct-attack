# Periodic sums, cycle density and reference targets

[All topics](../main.md)

## Target

Find which periods and mass distributions could support near-cubic delay for a fixed number of directed cycles of one word.

## Current Result

For fixed $k,\tau>0$, [Theorem XXXVIII and its corollary](thm-long-periods.md) give some $\epsilon>0$ and $\operatorname{rt}\le n^{3-\epsilon}$ for all large $n$ with a word of length $\le n^\epsilon$ having at most $k$ cycles if each pair of cycles of lengths at least $n^{1-\tau}$ has gcd $\le n^\epsilon$. [Three cycles](thm-small-gcd-power.md) require no gcd restriction.

## Proof Routes

1. [Compare two rows](lem-suffix-domination.md) → [attainable density exponents](thm-cycle-densities.md) → [cancellation at several scales](thm-weighted-cancellation.md).
2. [Separate integral readings](lem-count-separation.md) → [polynomial mass on exceptional cycles](thm-phase-mass.md) → [isolate periods](thm-period-isolation.md) → [a power saving](thm-small-gcd-power.md) → [only long periods matter](thm-long-periods.md).
3. On a hypothetical failure, [large atoms](thm-large-atoms.md) constrain the remaining mass. [Averaging after truncation](thm-positive-iteration.md) excludes a basis of sufficiently small signed references.

## Obstructions

Several long periods may have large common divisors. Independent count rows or rank one are special cases. The weighted mass on the exceptional cycles need not be bounded.

## Next Steps

For arbitrary periods, inspect the [fixed-count argument](thm-few-cycles.md) and the separate [small exceptional support theorem](thm-exceptional-cycles.md). In this route (R8) is a gcd condition. The reset coefficient with the same label belongs to [the reachable-pair argument](thm-reachable-coefficient.md).
