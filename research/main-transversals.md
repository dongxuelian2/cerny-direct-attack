# Safe families, transversals and exit words

[All topics](../main.md) · [Node index](index-transversals.md)

## Target

For a family $\mathcal D$ of equal-size sets, bound the shortest word leaving $\mathcal D$ from an actual row, counting compression as exit. Determine which letters and coordinates are essential.

## Current Result

For the full family of independent $s$-sets containing the required states, [T-QUADRATIC-EXIT](thm-quadratic-exit.md) preserves every shortest exit time with at most $\rho\le\min(|\mathcal D|,d(d+1)/2)$ original letters, where $d$ and $\rho$ are linear and quadratic row ranks. [T-PETAL-EXIT](thm-petal-exit.md) gives the sharp $\kappa+1$ exit cap for singleton petals, where $\kappa$ is maximum letter fibre size.

## Proof Routes

- **Rank.** [Descending row spaces](thm-descending-rows.md) and [component ranks](lem-component-ranks.md) constrain long survival. [Half-density matching](thm-full-matching.md) leads to [binary transversal equations](lem-xor-guards.md). For general blocks, [common activity](thm-block-activity.md) strengthens to [at most $2c-e$ active blocks](thm-forbidden-activity.md) using the actual safe affine hull.
- **Proper support.** [Saturated growth](lem-saturated-union.md) → [common neighbours](lem-common-neighbours.md) → [a unique exit](thm-single-exit.md) → [two-neighbour compression](lem-two-neighbours.md). [T-SMALL-SURPLUS](thm-small-surplus.md) handles support surplus at most three under its distance hypotheses.
- **Petals.** [The first face](thm-bounded-face.md) has exact value $\min(q,K+1,\delta+2)$ under the fibre and corank caps. [Full displacement](thm-common-displacement.md) handles larger petals.
- **Finite selection.** [Multiple holes](lem-multiple-holes.md) and [small support](lem-adjacent-support.md) lead to [the backward frame](lem-backward-frame.md). Use [T-QUADRATIC-EXIT](thm-quadratic-exit.md) to preserve all distances.

## Obstructions

The three-state example in [T-QUADRATIC-EXIT](thm-quadratic-exit.md) defeats sparsification from an arbitrary subfamily. The selected letters need not synchronize the DFA. [F-LONG-CYCLE](fail-long-cycle.md) explains why simply lengthening the cycle gives an early merger.

## Next Steps

For a surviving [codimension-five domain](main-five.md), check support saturation before invoking a unique exit. For general $m$ combine [exit preimages](lem-exit-preimages.md) with [the protected-cover reduction](thm-protected-cover.md) and track the exact rank of the full family.
