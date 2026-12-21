# Kernel averaging and the cubic coefficient

[All topics](../main.md) · [Node index](index-kernel.md)

## Target

Improve $\limsup R_n/n^3$ for complete synchronizing automata over arbitrary finite alphabets using the distribution of small cells of a minimizing partition. [Notation](def-reset-scales.md) distinguishes $b_*,m,\alpha$.

## Current Result

[Theorem VIII](thm-one-ninth.md) gives $<1/9$ by an analytic reduction and [exact rational arithmetic](calc-kernel-boxes.md). The strongest proposed bound is [Theorem XVII, $<111/1000$](thm-five-doublings.md). Its arithmetic has been reproduced. The author identifies the complete argument as a proof draft awaiting independent review. The [earlier mixing and reachable-pair bounds](main-reset.md) are separate results.

## Proof Routes

- **Prerequisites.** [Stable profile](thm-compression-profile.md) and [mixing](thm-stable-mixing.md) → [tuple gaps and $J_c$](lem-tuple-gaps.md) → [retaining a prescribed point](prop-prune-neighbours.md) and [the linear-length image](lem-linear-stable-image.md).
- **Middle range.** [Average degrees](lem-kernel-averaging.md) → [degree tails](thm-kernel-tail.md) → [internal incidence and maximal degree](cor-middle-density.md) when $m/3<\alpha\le m/2$ → [integration with repeated removal](thm-one-ninth.md).
- **Further improvement.** [Two-budget integral](thm-two-time-integral.md) and the refined removal estimates → [five time doublings](thm-five-doublings.md). Separately [interpolation](thm-rank-interpolation.md) uses the full size distribution of any subcubic word.

## Obstructions

A rational enclosure validates the finite inequalities. It cannot justify polynomial smoothing in (T10), the common suffix in (T4) or the order of limits in (T18). A bound on the price of one merged tuple gives no guarantee that one word handles other batches.

## Next Steps

For review, check those three steps and the two one-sided estimates in [the mixing argument](thm-stable-mixing.md). For the exponent problem try to force [$\liminf_j\kappa_j/j=0$](note-tuple-rate.md).
