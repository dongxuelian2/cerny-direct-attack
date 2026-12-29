# Permutation letters and unitary defects

[All topics](../main.md)

## Target

Find reset and policy bounds using letters that are actual permutations, transpositions or unitary maps. Count only original letters, including the cost of moving an arc.

## Current Result

For permutations and semiconstants, a
[minimal synchronizing alphabet](thm-semiconstant-alphabet.md) has
at most $n$ letters. At equality [the square holds](cor-semiconstant-square.md).
Under strong connectivity and $n\ne4$ the extremizers are
[trees joined by a cycle of units](thm-semiconstant-equality.md).

For all synchronizing DFAs whose permutation letters act transitively,
[T-LOCAL-RETURNS](thm-local-returns.md) gives
$O(n^{8/3}(\log n)^3)$ with arbitrary singular ranks. With
directed state diameter $h$ in those letters
[T-TRANSITIVE-SUBCUBIC](thm-transitive-subcubic.md) gives
$O(n^2 h^{5/6}(\log n)^{1/3})$.
The [large orbit theorem](thm-orbit-residual.md) permits
$o(n^{2/3}/(\log n)^{20/3})$ states outside one orbit for subcubic reset.
With [bounded other orbit sizes and a primitive action](cor-orbit-stabilizers.md)
on the large orbit, $o(n/(\log n)^7)$ suffices.
With [bounded other orbit sizes alone](thm-orbit-stages.md),
$o(n/(\log n)^{12})$ suffices.

For strongly connected synchronizing DFAs with one permutation of $c$ cycles and at least one unitary letter, [T-UNITARY-POLICY](thm-unitary-policy.md) proves that every nonempty subset is reachable and both optimal and worst shortest-extension costs equal its exact reaching distance. [T-POSITIVE-POLYNOMIAL](thm-positive-polynomial.md) gives $\operatorname{rt}\le1+(n-2)(n-c+1)$. A separate square theorem [T-TRANSPOSITIONS](thm-transpositions.md) assumes original edge transpositions of a connected graph and any singular letter.

## Proof Routes

- **Semiconstants.** [Split each letter into units](lem-semiconstant-split.md)
  to compare times into targets. [Terminal components](lem-semiconstant-graph.md)
  encode each deletion kernel graph. Count the labels needed to
  [join them](thm-semiconstant-alphabet.md).
- **Transitive permutation letters.** Compare [two transports](lem-permutation-bands.md), [select intervals](lem-row-intervals.md) and use [integer extension](lem-permutation-extension.md) for the uniform result. A word of length $b$ with $k$ cycles also gives the [partition bound](thm-permutation-partitions.md) and the [cut bound](thm-permutation-cuts.md) of $O_{b,k}(n^2\log^3 n)$ for fixed $b,k$. Separately, [minimality](thm-transitive-alphabet.md) bounds the alphabet size by $n$.
- **One permutation.** [Policy equality](thm-unitary-policy.md) and [positive polynomials](thm-positive-polynomial.md) use different arguments. [T-BINARY-UNIT](thm-binary-unit.md) classifies the larger strongly connected binary class with one unit letter, including a nonpermutation companion.
- **Several permutations.** [Ordered-pair transport](thm-permutation-unit.md) computes local extension. [T-AVERAGING-COST](thm-averaging-cost.md) gives the exact minimum expected length $(n^2-1)/6$ of a uniformizing law for adjacent transpositions.
- **Virtual data.** [T-VIRTUAL-COMPLETIONS](thm-virtual-completions.md) says all nearest completions of a synchronizing alphabet generate $S_n$. Test original realizability separately.

## Obstructions

[F-SHORT-AVERAGING](fail-short-averaging.md) excludes uniform averaging within $n-1$ adjacent swaps for $n\ge6$. [Virtual completion](fail-virtual-group.md) cannot certify actual word length. [Two commuting permutations](fail-commuting-policy.md) already defeat the direct extension of the one-permutation policy.

## Next Steps

For multiple permutations, track joint ordered-pair transport costs along a compatible chain. Compare the local formula with [the global policy target](main-policy.md) before charging each step.
