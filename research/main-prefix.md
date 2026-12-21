# Prefix costs and rank profiles

[All topics](../main.md)

## Target

Bound the cost $\lambda_k$ of first reaching corank at least $k$ and quantify the effect of an early rank drop on the sum of later gaps.

## Current Result

[T-CONDITIONED-SHITOV](thm-conditioned-shitov.md) improves the Shitov relaxation whenever corank at least $\kappa n$, $0<\kappa\le1/2$, is reached in $O(n)$ letters. [T-UNIFORM-PREFIX](thm-uniform-prefix.md) gives a uniform computer-assisted $0.1643n^3+O(n^2)$ via a prefix dichotomy. The stronger global coefficient comes from [reachable pairs](thm-reachable-coefficient.md). The prefix results retain their dependence on the early trajectory.

## Proof Routes

- **Examples.** [Transpositions with a unit](thm-quadratic-prefix.md) and [the reducible path lift](thm-lift-prefix.md) have quadratic prefixes. In contrast, [T-CIRCULAR-PREFIX](thm-circular-prefix.md) gives $\lambda_k=3k-2$ in $C_n$ up to $\lceil n/2\rceil$.
- **Gap optimization.** [The prefix relaxation](lem-prefix-relaxation.md) → [its unique extremal measure](thm-prefix-extremizer.md) → [rational certificates](thm-uniform-prefix.md). [Rank-two restrictions](lem-rank-two-frontier.md) test which core cuts can approach the relaxed extremum.
- **Fibre correction.** [L-FIBER-EXCESS](lem-fiber-excess.md) gives the exact singleton count $n-2r+\Delta(u)$. Combine it with [radical excess](lem-mortality-excess.md) when available.

## Obstructions

A global bound on the sum of gaps need not hold gap by gap. An extremizing measure of the relaxation need not arise from a DFA. The path examples block a universal linear-time cut to positive corank.

## Next Steps

For [rank two](main-e2.md), compare the minimum core cut in [L-SHORT-CUT](lem-short-cut.md) with the head obstruction in [L-RANK-TWO-FRONTIER](lem-rank-two-frontier.md). Test whether fibre excess removes mass near the extremizer of [T-PREFIX-EXTREMIZER](thm-prefix-extremizer.md).
