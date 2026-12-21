# Residues and the language of anchors

[All topics](../main.md)

## Target

For a contiguous window of $r$ anchors, describe all shortest quotient words as hidden capacity $m=n-r$ changes. Use [the quotient convention](def-anchor-window.md) and [the optimal distance](thm-anchor-distance.md).

## Current Result

Remove the forced prefix $(baa)^{m-2}$ for $m\ge2$. [T-LIMITING-LANGUAGE](thm-limiting-language.md) gives nested reduced languages $R_r(m)$ inside the relaxed clock language $W_r$. [T-LANGUAGE-THRESHOLD](thm-language-threshold.md) proves that equality begins at $M_2=2$ and $M_r=1+2^{\lfloor\log_2(r-1)\rfloor-1}$ for $r\ge3$.

## Proof Routes

1. Begin with [split clocks](lem-latest-schedule.md) and [optimal spines](thm-optimal-spine.md). [Realize the limiting language](thm-limiting-language.md) and then [optimize the capacity threshold](thm-language-threshold.md).
2. For $p=2^L,\ L\ge2$, [a common array model](thm-dyadic-language-count.md) gives equal counts for $W_{2p-2},W_{2p-1},W_{2p}$.

## Obstructions

The strict inclusion at $r=5$ from capacity two to three in [F-LANGUAGE-PADDING](fail-language-padding.md) shows why an exact three-letter distance increment is insufficient. Capacity below $M_r$ can exclude relaxed schedules.

## Next Steps

Use the arrays in [T-DYADIC-LANGUAGE-COUNT](thm-dyadic-language-count.md) to count distinct words away from the dyadic triples. For finite capacities enforce feasibility at each split, then compare against [the bounded controls](calc-anchor-reproduction.md).
