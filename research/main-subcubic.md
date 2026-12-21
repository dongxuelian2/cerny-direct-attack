# Merge graphs and the subcubic problem

[All topics](../main.md) · [Node index](index-subcubic.md)

## Target

Prove $R_n=o(n^3)$ without restricting the alphabet. By [sink reduction](def-reset-profile.md) one may work with strongly connected synchronizing DFAs. A uniform $o(n^2)$ first drop on every linear-size set would suffice.

## Current Result

The general target is open. [T-SMALL-CORANK](thm-small-corank.md) proves it if $D(L)=o(n)$ for every $L=o(n^2)$. Otherwise [L-STABLE-OBSTRUCTION](lem-stable-obstruction.md) confines a quadratic compression obstruction to a stable image of density $1-a$ with $0<a<1$ and an initial interval of vanishing fast degree. [T-RELAXED-TRANSIT](thm-relaxed-transit.md) gives a separate sufficient condition on low-corank routes and a supply of cheap edges. The general coefficient is below $1/9$ by [kernel averaging](thm-one-ninth.md), with a [draft improvement](thm-five-doublings.md) to $<0.111$. Under cubic delay [a protected point](thm-polynomial-relation.md) and [integer rank ratios](thm-integer-ratios.md) coexist on a suitable subsequence.

## Proof Routes

- **Transport.** [Compress a word image](lem-image-compression.md) → [phase cap](thm-phase-cap.md) and [fibre-degree deficit](lem-fibre-deficit.md) → [prefix sparsity](thm-prefix-sparsity.md). [Triangle transport](thm-triangle-transport.md) refines degree transport. [Multiscale matching](thm-small-corank.md) would finish from [early positive density](goal-fast-onset.md).
- **Returns.** [Small rank of bounded returns](thm-short-returns.md), [collapse of a fibre-congruence class](thm-fibre-collapse.md) and [random returns](thm-random-returns.md) are separate sufficient hypotheses.
- **Two filters.** [Track length and corank together](thm-filtered-doubling.md). [T-RELAXED-TRANSIT](thm-relaxed-transit.md) needs $L$ cheap edges at each relevant scale, allowing expensive edges elsewhere.
- **General obstruction.** [Protect an output](main-selectors.md) → [grow every separated pair orbit](thm-pair-fans.md) → [prescribe one coordinate](thm-prescribed-coordinate.md) → [many exceptions](cor-quadratic-exceptions.md). Compare [the rank profile](main-rank-ratios.md) and [the early drop for small diameter](cor-early-rank-drop.md).
- **Other methods.** [Disjoint inverse sets](main-inverse.md) give an equivalent avoidance target. [Cycle counts](main-cycles.md) give subcubic results for restricted alphabets.

## Obstructions

[Frankl–Pin](thm-corank-floor.md) limits uniform corank assumptions. [Simplicity](fail-simple-returns.md) and even [binary irreducibility](fail-irreducible-returns.md) fail to ensure cheap returns. [Transversals](fail-transversal-shortcut.md), [a leaky band graph](thm-band-barrier.md) and [small fibres](thm-small-fiber-stability.md) block three further shortcuts. [A cocycle cover](thm-cocycle-cover.md) and [a reset-preserving lift](thm-layer-lift.md) test whether a proposed restriction really simplifies the problem.

## Next Steps

First compare [the two exponents in (AG13)](note-orbit-gap.md) or combine [both orders of extension](note-extension-orders.md) for arbitrary diameter. Independently try to control the onset time in [Q-FAST-ONSET](goal-fast-onset.md) or obtain the low-corank edge supply in [T-RELAXED-TRANSIT](thm-relaxed-transit.md) from structural information. Distinguish the corank needed to move one state from the maximum corank of all short words.
