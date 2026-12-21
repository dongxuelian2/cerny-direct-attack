# Odd cycles in short-pair layers

[All topics](../main.md) · [Node index](index-odd-cycles.md)

## Target

For $P_h=C_{2k+1}$ plus any number of isolated vertices, bound the compression length of an arbitrary $(n-k-1)$-set in a synchronizing DFA.

## Current Result

For every $k\ge3$, [T-ALL-ODD-CYCLES](thm-all-odd-cycles.md) proves $c(S)\le h+k+2$ analytically, without a corank restriction. [L-CERNY-CYCLE](lem-cerny-cycle.md) supplies the seven-cycle sharpness test. [T-CYCLE-EXIT](thm-cycle-exit.md) gives $h+k+3$ from $k=2$ onward.

## Proof Routes

1. [Count preserved rows](lem-cycle-preservation.md) and [exclude crossing kernels](lem-cycle-crossing.md). Equality forces [a single exit chain](lem-exit-rigidity.md). [Column generation](lem-cycle-columns.md) and [a path classification](lem-cycle-path.md) determine [row signatures](lem-cycle-signatures.md).
2. [Remove interior isolated rows](lem-cycle-interior.md). On contiguous domains [L-DISTANCE-ORDERS](lem-distance-orders.md) leaves two orders. [Linear](lem-linear-order.md) and [zigzag](lem-zigzag-order.md) exclusions eliminate both.
3. On a disconnected domain [the common reflection](lem-reflection-domain.md) gives [interlacing](lem-interlacing.md) for $k\ge4$. Use [L-SEVEN-CLOSURE](lem-seven-closure.md) separately at $k=3$.
- **Controls.** [Seven and nine](calc-c7-c9.md) and [eleven and thirteen](calc-c11-c13.md) supply independent small-cycle checks. [T-CYCLE-CORANK-ONE](thm-cycle-corank-one.md) isolates the corank-one shortcut.

## Obstructions

A signature may preserve many rows yet be incompatible with the other letters of the same alphabet. A disconnected preservation domain cannot be discarded by the contiguous-order argument.

## Next Steps

To extend the gain beyond cycles, compare [odd cycles in actual images](lem-odd-image.md) with [fully odd subdivisions](lem-subdivision-rank.md). Track which steps use a cyclic ordering of all maximum rows.
