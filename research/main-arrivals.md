# Pair arrivals, first appearances and refill

[All topics](../main.md) · [Node index](index-arrivals.md)

## Target

Replace unbounded order at fixed codimension $m$ by a finite extremal problem. Work with strongly connected synchronizing DFAs. Keep reachable and arbitrary initial sets distinct.

## Current Result

Put $B=\binom{m+2}{2}$, $N=B-1+\max(m,2)$ and $T=N+B-2$ for $m\ge1$. [T-ARRIVAL-CUTOFF](thm-arrival-cutoff.md) stabilizes arbitrary-alphabet pure compression at $N$. The corresponding avoid-or-compress problem reduces to that value for $q\ge T$ and to $r\le q+m$ otherwise. At $m=6$, [T-SIX-CUTOFF](thm-six-cutoff.md) reduces the linear upper bound to testing reachable 15-sets on 21 states. For arbitrary sets the test uses 11-sets on 17 states.

## Proof Routes

- **Finite reduction.** [First-appearance support](lem-arrival-support.md) → [reservoir exchange](lem-reservoir-exchange.md) → [transfer back to marked images](lem-pure-transfer.md). [Pair tables](thm-pair-flags.md) give a finite decision formula. [L-GENERAL-OMISSION](lem-general-omission.md) changes the test for a different omissibility convention.
- **Dynamic argument.** [Refill](thm-refill.md) preserves the first collision. [Shortest cuts](lem-shortest-cuts.md) measure prefix and suffix ranks. [Two-sided polytopes](lem-two-sided.md) feed the [compatible-set method](main-budgets.md).
- **Restricted configurations.** [Matching overlap](thm-matching-overlap.md) and [permutation cycles](thm-rotation.md) improve local estimates. [The binary strip](thm-strugacz-strip.md) gives exactly 17 at $m=6,q=18$ for every positive mark count, even for arbitrary initial sets.

## Obstructions

A finite decision reduction does not decide its largest instance. Neither binary sharpness nor the arbitrary-set cutoff at order 17 proves the reachable arbitrary-alphabet upper bound at all orders.

## Next Steps

Attack the order-21 case by combining [matching gain](lem-matching-gain.md) with [the critical rank alternative](thm-critical-rank.md). Use [odd rotations](lem-dense-odd-rotation.md) only if the required letter actually occurs.
