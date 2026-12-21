# Representations and simple cores

[All topics](../main.md)

## Target

Use the residual-core decomposition of Rodaro and Venturi to bound reset time by former rank, congruence profile and local group. Isolate the contribution from simple rank-two automata.

## Current Result

For simple strongly connected synchronizing automata of former rank $r\ge3$, [T-SIMPLE-HYBRID](thm-simple-hybrid.md) gives coefficient at most $1/q-2\sqrt2/(3q^{3/2})$ with $q=r(r-1)^2$. The unrestricted reduction is $\max(c_{\mathcal E_2},1/12-\sqrt6/108)$. [R-NONSIMPLE-HEAD](cor-nonsimple-head.md) improves the nonsimple-head case to the same expression in $q$ at $q=80$.

## Proof Routes

- **Congruence.** [The fibre envelope](thm-fiber-envelope.md) bounds the Fiber–Frankl sum by $5n^3/96$ before the quotient cost. [Vertical descent](thm-vertical-head.md) handles the radical. With uniform classes and bijective transport, apply [the conditional square lift](cor-balanced-cuts.md).
- **Packing.** [Cyclic entropy](lem-cyclic-entropy.md) → [a packing bound](thm-cyclic-packing.md) for residual local group $C_p$ with $p$ an odd prime → [eliminate the cubic term from $C_3$](cor-nonsimple-head.md).
- **Simple core.** [The hybrid bound](thm-simple-hybrid.md) leaves [the rank-two case](main-e2.md). Keep the cost of returning to a class in the [quotient calculation](main-quotients.md).

## Obstructions

A square on the quotient does not pay for its fibres. The cyclic packing argument needs the specified local group. It gives no automatic saving on the general rank-two head.

## Next Steps

For Open Problem 8.1 first separate [irreducibility tests](lem-core-algebra.md) from [radical support](def-radical-head.md). For other profiles test the return cost in [R-BALANCED-CUTS](cor-balanced-cuts.md) against the more general [nonuniform lifts](main-quotients.md).
