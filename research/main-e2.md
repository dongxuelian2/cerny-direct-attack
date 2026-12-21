# Reducible and irreducible E₂ automata

[All topics](../main.md) · [Node index](index-e2.md)

## Target

Study RV26 Open Problem 8.1. Can a simple minimum-state counterexample be reducible? In the strongly connected simple synchronizing $\mathcal E_2$ case write $T=V\operatorname{Jac}(R)$, $h=\dim T\ge1$, $H=V/T$ and $d=n-1-h$ as in [D-RADICAL-HEAD](def-radical-head.md).

## Current Result

[T-SMALL-HEAD](thm-small-head.md) gives $\operatorname{rt}\le d^2-1$ for $d\le3$ over arbitrary finite alphabets by complete finite classification. [T-QUADRATIC-E2](thm-quadratic-e2.md) has reducible examples with $h=1$ and $\operatorname{rt}/d^2\to1$. [T-RADICAL-MORTALITY](thm-radical-mortality.md) kills the radical within $h2^h-\binom{h+1}{2}$ letters independently of $n$.

## Proof Routes

- **Algebra.** [Corank and cut duality](lem-core-algebra.md) → [head and radical](def-radical-head.md) → [mortality](thm-radical-mortality.md) and [support escape](thm-support-escape.md). [Opposite pairs](lem-mortality-excess.md) constrain fibre excess. [Transversal costs](thm-head-transversals.md) track the saved dimensions.
- **Cut geometry.** [Dense cube](thm-dense-cube.md) gives $d(d+1)/2$ above density $3/4$. [Rigidity](thm-cube-rigidity.md) shows why the density endpoint matters. [Projective directions](lem-projective-descent.md) and [the conditional diagonal argument](lem-head-diagonal.md) are separate tests.
- **Structured letters.** Use [one-cluster](thm-head-cluster.md), [circular](thm-head-circular.md) or [stationary](thm-head-stationarity.md) hypotheses as stated. [Prefix profiles](main-prefix.md) treat early rank loss.

## Obstructions

[The path lift](thm-rystsov-lift.md) shows that small $h$ permits quadratic delay. The sharp families in [T-QUADRATIC-E2](thm-quadratic-e2.md) preclude a fixed fractional improvement over $d^2$. Larger-head search leaders in [C-OPEN-EIGHT](calc-open-eight.md) lack an exhaustive classification.

## Next Steps

[Q-REDUCIBLE-HEAD](goal-reducible-head.md) asks whether $d^2$ can be attained or exceeded and whether radical mortality is polynomial in $h$. First test how much of the support-escape argument survives when the radical has full support.
