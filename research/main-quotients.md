# Congruences, local returns and quotient lifts

[All topics](../main.md) · [Node index](index-quotients.md)

## Target

When can a reset bound on a quotient be lifted to the original automaton? Track the cost of reaching, returning to and compressing individual congruence classes.

## Current Result

For a proper congruence class of size $h\ge2$ in a strongly connected synchronizing DFA, [T-SHORT-CLASS-RETURNS](thm-short-class-returns.md) gives synchronizing first returns of length at most $n-h+1$. [T-CUT-ALPHABET](thm-cut-alphabet.md) reduces their number from $h^2$ to at most $\lfloor(11h-13)/6\rfloor$ for $h\ge3$. [One letter suffices](thm-minimal-alphabet.md) for $h=2$. [T-SHARP-CUTOFF](thm-sharp-cutoff.md) gives sharpness of the length cutoff at $h=2$. [L-MINIMAL-COUNTEREXAMPLE](lem-minimal-counterexample.md) collects consequences for a state-minimal counterexample. A nontrivial congruence requires $n\ge23$, minimum class size at least $\max(7,\lceil(3+\sqrt{4n-3})/2\rceil)$ and, for $m$ uniform classes, size at least $6m$.

## Proof Routes

- **Returns through a word.** For $I=Qw$ use all $(vw)|_I$ with $|v|\le n-|I|+1$. [The invariant subspaces](thm-kernel-returns.md) retain minimum rank, maximum cliques and stability. Short transitive permutations on $I$ or on the kernel classes of $w$ give [reset estimates](thm-transitive-returns.md).
- **Returns.** [Charge the short returns](lem-short-return-lift.md) to get [the growing class floor](lem-growing-class-floor.md). With strongly connected bijective transport [T-RETURN-MONOID](thm-return-monoid.md) generates the full return monoid through $2m-1$. [Generators](lem-first-return-generators.md) and [confined components](lem-confined-monoids.md) distinguish the scopes.
- **Rank and profile.** [Truncate the lift](lem-truncated-lift.md) → [charge a local word](lem-local-profile.md) → [uniform restriction rank at most $2m+1$](thm-uniform-rank.md) or [rank at most three on any class](thm-rank-three-lift.md). Check the quotient square hypothesis. [T-MINIMUM-CLASS](thm-minimum-class.md) gives a sharper first drop in a minimum class.
- **Terminal pairs.** [Wedges](lem-terminal-wedge.md) → [kernel dimensions](lem-kernel-wedges.md) → [profile savings](lem-profile-savings.md) → [exclusion at 22 states](thm-no-congruence-twenty-two.md). See [L-WEDGE-AUDIT](lem-wedge-audit.md) and [L-PROFILE-AUDIT](lem-profile-audit.md) for quantifiers.
- **Stability.** [Intersect minimum-rank kernels](lem-kernel-intersection.md). [T-STABILITY-QUOTIENT](thm-stability-quotient.md) treats defect-one letters. [A single larger collision fibre](fail-single-collision-fiber.md) and [its exact minimum rank](thm-odd-minimum.md) identify the boundary.

## Obstructions

[An additive lift](fail-additive-lift.md) fails without return costs. [Ordinary reachable images](fail-arbitrary-first-return.md) need not have synchronizing first returns. [F-SHORT-BIJECTIVE-RETURN](fail-short-bijective-return.md) blocks the short bijective cutoff without its connectivity assumption.

## Next Steps

For nonuniform profiles compare [weighted two-class returns](thm-weighted-class-return.md) to [the bounded-fibre lift](lem-bounded-fiber-lift.md). For the remaining large classes test whether [radical descent](main-rv26.md) can reduce local restriction rank before the first return.
