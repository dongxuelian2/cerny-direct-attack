# Compression at successive ranks and codimensions

[All topics](../main.md) · [Node index](index-budgets.md)

## Target

Exclude a delay $c(S)\ge3m$ by charging the growth of compatible sets at successive depths in a strongly connected synchronizing DFA. Here $s=n-m$ and $G_t$ records pairs of seen states that have yet to occur together.

## Current Result

For $m\ge6,\ n\ge2m$, such a delay forces every $P_{2m-1}\subseteq H\subseteq G_m$ to have a compatible $(s+1)$-set or row rank at most $2m-2$ on its independent $s$-sets by [T-CRITICAL-RANK](thm-critical-rank.md). When a nonempty proper $R$ persists in every maximum compatible set, [T-ALL-SIZE-BUDGET](thm-all-size-budget.md) gives the exact accounting identity $c(S)=\varepsilon+N+v-1-F+I$ with unused dimensions $F$ and repeated dimensions $I$.

## Proof Routes

- **First gain.** [Fibre transport](lem-fibre-budget.md) and [integrated rank](thm-integrated-rank.md) give the [integral deadline](thm-integral-deadline.md). By $\lfloor3m/2\rfloor$ there is compression or an extra compatible point unless a triangle of $G_m$ contains a one-step collision. [Odd support](thm-odd-gap.md) leads to [a half-integral deadline](thm-half-deadline.md).
- **Pay for successive gains.** [Common labels](lem-common-labels.md) and [integral charges](thm-integral-charges.md) use [a common forest](lem-common-forest.md). [Paid flags](thm-paid-flag.md) and [a shortest fault basis](lem-fault-basis.md) track actual time. [Omission versus last arrival](thm-omission-race.md) handles uncovered points without a clique partition.
- **Across all sizes.** Compare [T-ALL-SIZE-BUDGET](thm-all-size-budget.md) with [the two-block calculation](thm-two-block-reuse.md), where $I=F=m-2$. [C-UNIFORM-CONTROLS](calc-uniform-controls.md) records finite controls.

## Obstructions

[Faster arrivals](fail-faster-arrivals.md) fail on actual families. [The nested scalar relaxation](fail-scalar-delay.md) still permits delay $3m$. [Rank gaps](fail-rank-gaps.md) alone also admit expensive abstract profiles.

## Next Steps

Control intersections of the actual fault spaces from different sizes. Check [common splits](lem-common-splits.md), [arrival slack](lem-arrival-slack.md) and [uncovered rank](lem-uncovered-rank.md) before imposing a new scalar condition. Preserve the equality examples in [T-TWO-BLOCK-REUSE](thm-two-block-reuse.md).
