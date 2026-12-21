# Anchors and slow synchronization

<a id="anchors"></a>

[All topics](../main.md) · [Node index](index-anchors.md)

## Target

In the Černý automaton $C_n$, observe subset cardinality and membership of selected anchors. Measure distance from the full set to size one in the **existential quotient**. The representative of a vertex may change between consecutive edges. See [D-ANCHOR-WINDOW](def-anchor-window.md).

## Current Result

For consecutive anchors $0,n-1,\ldots,n-r+1$, $r\ge2$, $n\ge r+2$, put $L=\lfloor\log_2(r-1)\rfloor$. [T-ANCHOR-DISTANCE](thm-anchor-distance.md) proves $B_r(n)=3n+Lr-2^{L+1}-3$ analytically. [T-THREE-ANCHORS](thm-three-anchors.md) gives $B_1=n-1$ and $B_3=3n-4$ in their ranges. With only one hidden state the exact distance is $(n-1)^2$ by [R-ANCHOR-INCREMENTS](cor-anchor-increments.md).

## Proof Routes

- **Window formula.** [Reverse split genealogies](lem-genealogy-bound.md) and [latest schedules](lem-latest-schedule.md) supply the lower bound. [Realization](thm-anchor-distance.md) supplies the matching path. [Optimal spines](thm-optimal-spine.md) and [increments](cor-anchor-increments.md) follow.
- **Other layouts.** [Hidden-state orbits](lem-hidden-orbits.md) → [single anchors](thm-single-anchor.md), [interior intervals](thm-linear-layout.md) or [residue simulation](lem-residue-simulation.md). Each requires its own layout.
- **Controls.** [Affine certificates](thm-affine-certificates.md) cover $2\le r\le17$. [Concrete edges](calc-anchor-edges.md) and [reproduction checks](calc-anchor-reproduction.md) are optional for the analytic formula. See the [paper](../papers/anchors/main.tex).

## Obstructions

A quotient path can change representatives, so its word need not reset $C_n$. [Padding](lem-padding.md) controls distances but [fails to generate every optimal word](fail-language-padding.md). A formula for contiguous anchors does not classify arbitrary layouts.

## Next Steps

For word counts go to [Residues and the language of anchors](main-anchor-language.md). For arbitrary layouts, compare the hidden-orbit simulation with the residue lower bound and test which layouts can realize equality. [Priority notes](note-anchor-priority.md) record the separate literature question.
