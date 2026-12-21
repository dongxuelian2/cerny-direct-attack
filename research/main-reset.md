# Cubic coefficients for the reset threshold

[All topics](../main.md) · [Node index](index-reset.md)

## Target

For the maximum shortest reset length $R_n$ among complete synchronizing automata over arbitrary finite alphabets, reduce the leading cubic coefficient. Use [stable profile notation](def-reset-profile.md). The distinct objective $R_n=o(n^3)$ has its own [route map](main-subcubic.md).

## Current Result

[Theorem VIII](thm-one-ninth.md) gives $<1/9$ computer-assisted. The [later draft](thm-five-doublings.md) aims at $<0.111$ via the [kernel and time comparison route](main-kernel.md). In the reachable-pair route [Corollary 13, (R8)](thm-reachable-coefficient.md) gives $\limsup R_n/n^3\le17128546621619/144000000000000<0.119$. The directed integer enclosure is computer-assisted. This is an upper bound on the limsup. No matching automaton is known. The analytic [nine-step argument](thm-skew-coefficient.md) independently gives a coefficient below $0.12499$.

## Proof Routes

1. [Recover missing skew forms](lem-skew-recovery.md) → [close all reachable fast pairs](thm-fast-closure.md) → [bound compression at a given density](thm-compression-profile.md). Use the summation and prefix argument of [T-SKEW-COEFFICIENT](thm-skew-coefficient.md).
2. [Stable-image mixing](thm-stable-mixing.md) → [rooted thinning](lem-rooted-thinning.md) → [the first enclosure (M8)](thm-mixing-coefficient.md), giving $5786025327509/48000000000000<0.121$.
3. [Remove unreachable pairs](thm-reachable-cut.md) and [charge closure growth](thm-reachable-growth.md). Feed the improved envelope into [(R8)](thm-reachable-coefficient.md). The [integer checker](../scripts/direct_attack/check_mixing_bound.py) verifies both enclosures.
- **Parallel routes.** [Overflow](thm-overflow.md) and [interval avoidance](thm-interval-avoidance.md) bypass the mixing integral. [Rectangular mixing](thm-rectangular-mixing.md) → [tuple neighbourhoods](thm-tuple-neighbours.md) → [batch thresholds](thm-batch-thresholds.md) controls several drops together.

## Obstructions

Uniform row error is needed to pass from approximately permuted sets to an exact partition. Different edges can require different merging words. At zero internal density the mixing lower bound degenerates. [Late pair arrivals](thm-late-pairs.md) needs a uniform incidence hypothesis.

## Next Steps

The next structural target is [early positive fast-edge density](goal-fast-onset.md). Try bounding pairs that occur together on one slow trajectory. For a numerical revision, first check the analytic envelope and then rerun the directed roundings in the [handoff](../HANDOFF.md).
