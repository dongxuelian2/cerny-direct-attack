# Compression barriers and pair profiles

<a id="exploration"></a>

[All topics](../main.md) · [Node index](index-compression.md)

## Target

Bound the cost of reducing rank by controlling the actual sequence of compressed sets. Determine which pair statistics survive composition of successive phases.

## Current Result

For $C_n$ and $2\le k\le n$, write $g=\lfloor n/k\rfloor$, $e=n-gk$. [T-CERNY-RANK-MAX](thm-cerny-rank-max.md) gives maximum $k$-set compression time $g(n-k+e+1)$. [T-RANK-BUDGET-OBSTRUCTION](thm-rank-budget-obstruction.md) shows that summing independent worst-rank costs already gives $\Omega(n^2\log n)$ on this family, even with reachability imposed.

## Proof Routes

- **Pair geometry.** [A pair potential](lem-cerny-pair-potential.md) and [the full spectrum](lem-cerny-spectrum.md) → [rankwise maxima](thm-cerny-rank-max.md). Use [the Bellman direction](lem-bellman-direction.md) to distinguish a valid lower bound from construction of an upper witness.
- **Terminal windows.** [Terminal wedges](lem-terminal-wedge.md) save dimensions across congruence classes. [F-TERMINAL-WINDOW](fail-terminal-window.md) rules out an improvement from tuning only the single-class window on $C_n$.
- **Partition bridges.** [The equal-size bridge](lem-kernel-bridge.md) and [three points into two blocks](thm-three-point-bridge.md) have different source sizes. [T-EXCESS-BRIDGE](thm-excess-bridge.md) generalizes the excess-source obstruction to $k$ equal interval fibres.

## Obstructions

[Identical labelled pair distances](fail-pair-information.md) can give different reset thresholds. [Greedy orientation](fail-greedy-orientation.md), [linear phases](fail-linear-phases.md) and [shorter bridges](fail-shorter-bridge.md) all have explicit failures. [F-HARMONIC-TWO](fail-harmonic-two.md) forces a coefficient at least $9/4$ in the proposed unrounded harmonic bound.

## Next Steps

Couple the actual rank drops using [shared dimensions](main-budgets.md) or [early prefix costs](main-prefix.md). Compare an attempted greedy argument to [the finite extremal classes](calc-extremal-classes.md) before generalizing.
