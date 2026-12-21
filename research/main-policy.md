# Shortest extension policies and ties

<a id="policy"></a>

[All topics](../main.md) · [Node index](index-policy.md)

## Target

Let a shortest extension of $S$ move to any larger reachable $T$ with $Tu\subseteq S$ and $|u|=e(S)$. Minimize the remaining cost $G$ over all such ties and put $P=\min_q G(\{q\})$. Does $P\le(n-1)^2$ hold for every strongly connected synchronizing DFA? See [Q-POLICY-SQUARE](goal-policy-square.md).

## Current Result

The global square is open. [T-FIBRE-ANCHOR](thm-fibre-anchor.md) bounds $\operatorname{rt}\le P\le1+\sum_{k=\kappa}^{n-1}E_k$ from the largest one-letter seed and rankwise extension maxima. [L-RESET-BUDGET](lem-reset-budget.md) gives the square if a reset of length $\ell\le(n+1)/2$ is known. [T-CERNY-POLICY](thm-cerny-policy.md) gives equality for $C_n$ at the best starting singleton.

## Proof Routes

- **Positive routes.** Use [one reset trajectory](lem-rank-trajectory.md) or [a reset-length budget](lem-reset-budget.md). The [binary](thm-binary-quadratic-policy.md) and [path-fold](thm-path-fold-policy.md) constructions show how a policy can bypass an expensive image.
- **Exact computation.** [Full-cube search](lem-full-cube-policy.md) requires complete reachability. [Sparse transport](lem-sparse-policy.md) uses the complete graph of reachable images. [Small covers](calc-seed-covers.md) record their finite scope.
- **Pressure tests.** [Binary](thm-binary-policy-penalty.md) and [ternary](thm-ternary-penalty.md) families have reset length three with growing policy costs. [T-CONSTANT-SHORTCUT](thm-constant-shortcut.md) changes the policy by adding a shortcut while preserving the reset threshold and monoid.

## Obstructions

[Largest seeds](thm-largest-seed.md) and even [all inclusion-maximal seeds](fail-maximal-seed.md) can lose the optimum. [Antitone tails](fail-antitone-tail.md), [singleton transport](fail-singleton-transport.md) and [alphabet monotonicity](fail-alphabet-monotonicity.md) fail. [F-LARGEST-TIES](fail-largest-ties.md) separates a best continuation from an arbitrary shortest tie.

## Next Steps

Look for a budget on **one compatible chain** from a well-chosen singleton. Compare it to [L-RANK-TRAJECTORY](lem-rank-trajectory.md) on the entire chain, retaining nonmaximal sources. [Rank area](fail-minimum-rank-area.md) alone is too expensive even on $C_n$.
