# Cycle cancellation and discrepancy

[All topics](../main.md)

## Target

Bound reset time when a short word, possibly with trees feeding its directed cycles, has two or three cycles. Count fixed points among the cycles.

## Current Result

For two cycles and word length at most $d$, [Theorem XXIII](thm-two-directed-cycles.md) gives $O(n^3(d^3\log^2(2n)/n)^{1/29})$ with absolute constant. [Three cycles](thm-three-directed-cycles.md) and bounded word length give $o(n^3)$. The [power saving](thm-small-gcd-power.md) covers at most three cycles with word length up to $n^\epsilon$. Other letters are unrestricted.

## Proof Routes

- **Two cycles.** [Quantitative fibre estimate](lem-quantitative-fibre.md) → compare two counts and cancel a cycle over the integers in [the two-cycle proof](thm-two-directed-cycles.md).
- **One light cycle.** [Finitely many exact readings](lem-light-reading.md) → [two criteria excluding a light cycle](thm-light-exclusion.md).
- **Three cycles.** [Moving truncation levels](thm-moving-levels.md) and [bounded remainder](lem-bounded-remainder.md) → [at least two vanishing densities](thm-vanishing-cycles.md) → [the three-cycle split](thm-three-directed-cycles.md). [A singleton image](lem-single-remainder.md) permits a larger remainder.

## Obstructions

A density tending to zero can still give unbounded mass. Cycle membership alone does not exclude additional predecessors in trees. A low-indegree permutation hypothesis belongs to the separate [cycle-count argument](main-cycles.md).

## Next Steps

For more cycles read [transport and periods](main-phases.md) or proceed directly to the [fixed-count draft](main-records.md). To remove all cycle hypotheses investigate [the return to a small cone](note-adaptive-averaging.md).
