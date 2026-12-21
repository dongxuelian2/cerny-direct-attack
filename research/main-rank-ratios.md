# Rank densities, integer ratios and selector lengths

[All topics](../main.md)

## Target

For strongly connected synchronizing sequences with positive cubic delay, let $r(t)$ be the minimum rank within $t$ letters, $R(p)=\lim r(n^p)/n$, $\gamma=\lim\log_n\Delta$ for state diameter $\Delta$, and $\alpha$ the [minimum subcubic density](def-reset-scales.md). Which profiles remain possible?

## Current Result

At continuity points $1+\gamma<p<q<3$, [Theorem LIX](thm-integer-ratios.md) forces $R(p)/\alpha$ and $R(p)/R(q)$ to be positive integers. [Constant intervals](cor-width-one.md) have width at most one. For $p<2,3/2,6/5$ respectively, [Theorem LXVI](thm-fourth-hit.md) forces ratios at least $2,3,4$. With $\Delta=n^{o(1)}$, [a strict drop before exponent two](cor-early-rank-drop.md) makes $R(1+)/\alpha$ composite.

## Proof Routes

1. [Nearly equal fibre masses](lem-equal-fibre-mass.md) and [coupling](lem-stable-coupling.md) → [the two signed estimates](thm-integer-ratios.md) → divisibility and a bound on within-interval rank loss.
2. [Selector length from width](thm-selector-width.md) → [three hits for small diameter](cor-third-hit.md). Independently [the width bound](cor-width-one.md) excludes long plateaus.
3. [Simultaneous rounding](lem-half-integers.md) → [two exceptional groups](thm-two-group-rounding.md) → [four representatives](thm-fourth-hit.md). [Selection by pair orbits](main-pair-orbits.md) removes a fixed bound on outputs under a different budget.

## Obstructions

The theorem leaves values at discontinuities free. For linear diameter the coupling reaches only exponents above two. The rounding step handles tests on at most two exceptional groups. Its proof includes an obstruction for triples.

## Next Steps

Seek [a uniform comparison for arbitrary diameter](note-uniform-partitions.md). With small diameter compare the [first endpoint and protected-point exponent](note-orbit-gap.md) before applying another rank-ratio bound.
