# Separated pair orbits and individual selection

[All topics](../main.md)

## Target

Can positive cubic delay coexist with the separated pair orbits forced by a protected output? For $p\in Qv$ assume $pw\notin(Qv\setminus\{p\})w$ through $B$ (AG1). Put $\ell=2n+|v|$.

## Current Result

[Theorem LXXIII](thm-prescribed-coordinate.md) sends $a$ to any prescribed $q$ while at most $h$ companions avoid $F$ at cost $L=(2hj+1)(\Delta+|t|+4hj\ell)$ if $|Ft|\le j$, $L+|t|\le H\le B$ and each companion stays separate from $a$ through $H$. They may merge with each other. With bounded $F$, $t$ empty, $B=n^{2-o(1)}$ and $|v|\le n^{2-\xi}$, [the calibrated row obstruction](cor-quadratic-exceptions.md) requires at least $n^{\xi/2-o(1)}$ exceptional points.

## Proof Routes

- **Common input.** [Polynomial-scale protection](thm-polynomial-relation.md) supplies (AG1). [The orbit theorem](thm-pair-fans.md) grows an independent neighbourhood by one for each block of $\ell$ letters.
- **Two selection arguments.** [Minimal transversals](lem-transversal-union.md) → [select one independent input](thm-select-one.md) → [growing forbidden sets](cor-prescribed-point.md). Alternatively [average with a prescribed coordinate](thm-prescribed-coordinate.md) for bounded outputs.
- **Applications.** [Many exceptions](thm-many-exceptions.md) → [a strict early rank drop](cor-early-rank-drop.md) for $\Delta=n^{o(1)}$. [The quadratic budget](cor-quadratic-exceptions.md) strengthens the exception bound.

## Obstructions

The last budget is quadratic in the number of companions. Integer rank plateaus allow an upper exponent $2-q_0$ near time exponent one, with $q_0$ the right endpoint of the first plateau. The current estimates permit $2-q_0\ge\xi/2$.

## Next Steps

Read [the exponent comparison](note-orbit-gap.md). Seek simultaneous spreading at several points per step, a shorter protected word, or fewer exceptional points from [the coupling](lem-stable-coupling.md). Check separation after every common suffix, including the equality case.
