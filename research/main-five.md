# Exact bounds at codimension five

[All topics](../main.md) · [Node index](index-five.md)

## Target

Bound pure compression of arbitrary $(n-5)$-sets, then match the reachable-image extremum for all $n\ge7,\ 1\le r<n-5$ in strongly connected synchronizing DFAs.

## Current Result

[T-FIVE-EXACT](thm-five-exact.md) gives $F_{\rm bin}=F=\min(q,14)$ and $c(S)\le14$ for $n\ge16$. The upper bound combines analytic reductions and finite exclusions over all finite alphabets. The binary lower bound is analytic.

## Proof Routes

1. For delay at least fifteen, [split at layer nine](calc-nine-cover.md). Cover number five gives 2,294 core types. With cover number four, [the plateau](lem-eleven-plateau.md) and [the eleven-vertex test](calc-eleven-exclusion.md) handle 90 types and 3,595 domains.
2. On five to ten vertices, 4,568 types give 3,245,386 domains. After 38,398 static exclusions the run has 3,206,987 negative decisions and one $K_{4,4}$ survivor. [Intersecting covers](lem-multipartite-overlap.md) rule it out. Read [T-FIVE-EXACT](thm-five-exact.md) for the proof and [T-DENSE-EXTREMA](thm-dense-extrema.md) for evidence limits.
3. Use [L-UNIVERSAL-BOUNDS](lem-universal-bounds.md) below the compression threshold. [T-FIRST-FACES](thm-first-faces.md), [T-COFINAL](thm-cofinal.md) and [T-TWO-BLOCK](thm-two-block.md) match the upper bound.
- **Earlier, weaker bounds.** [Seventeen](thm-five-seventeen.md) → [sixteen](thm-five-sixteen.md) → [fifteen](thm-five-fifteen.md) retain useful tests such as [joint entrance budgets](lem-joint-entry.md), [partial maps](lem-partial-budget.md) and [joint distances](lem-joint-sat.md). The final split starts directly at delay fifteen.

## Obstructions

A feasible relaxation need not give a common synchronizing alphabet. The earlier 14-row capacity also fails in the five-cover case, where 17 rows occur. The final count uses the corrected domain. Earlier completion logs give coverage without per-domain UNSAT traces.

## Next Steps

Use [two exceptions](thm-two-exceptions.md) and [three exceptions](thm-three-exceptions.md) for the 7,519 domains now excluded analytically, including 20 on eleven vertices. Try [exit arguments](main-transversals.md) on the residual families. For the next codimension start with [T-SIX-INTERVAL](thm-six-interval.md).
