# Cycle constraints and reset time

[All topics](../main.md)

## Target

Obtain subcubic reset bounds from a permutation letter with a fixed number $k$ of cycles, counting fixed points. Work in strongly connected synchronizing complete DFAs. Write $D$ for the largest one-letter indegree.

## Current Result

For a word with arbitrary incoming trees, see [two and three directed cycles](main-cancellation.md), [long periods](main-phases.md) and [the fixed-count proof draft](main-records.md). The explicit estimates here apply to permutation letters. For two cycles [T-TWO-CYCLES](thm-two-cycles.md) gives $O(n^{20/7}D^{2/7})$. For fixed $k$ and $D=n^{o(1)}$, [T-CYCLE-GROWTH](thm-cycle-growth.md) gives $n^{3-1/(2^{k+1}-1)+o(1)}$. Independently, for fixed $k\ge2$ and a single letter law with uniformly positive forward flow and comparable reverse flow across every cycle cut, [T-CYCLE-FLOW](thm-cycle-flow.md) gives $O_{k,\kappa,C}(n^{3-1/(12(k-1)^2)}(\log n)^{1/3})$.

## Proof Routes

- **Shared input.** [Cycle and fibre data](def-cycle-data.md) → [pricing a rank drop](lem-fibre-price.md) → [an integer cycle-count certificate](lem-cycle-count.md).
- **Alternative controls.** Bound growth of preimages in [T-TWO-CYCLES](thm-two-cycles.md) or [T-CYCLE-GROWTH](thm-cycle-growth.md), or control flow imbalance in [T-CYCLE-FLOW](thm-cycle-flow.md). The flow proof uses its own hypothesis.
- **Inverse direction.** Under cubic delay [slow fibres](lem-slow-fibres.md) exist without a cycle hypothesis. [A size gap and integral invariant](thm-cycle-gap.md) add the bounded-cycle structure.

## Obstructions

Strong connectivity alone need not give one law with comparable flow across every cut. Different fibres can require different words for their first jump. The integer coefficient cost grows rapidly with $k$.

## Next Steps

Under [T-CYCLE-GAP](thm-cycle-gap.md) test whether the exact small-inverse law can constrain many first jumps at once. For growing $k$, seek a nonnegative unit column of total coefficient cost $o(\sqrt n)$ through words of length $O(n)$ as in (12).
