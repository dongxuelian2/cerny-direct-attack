# Extension from reachable images

<a id="extension"></a>

[All topics](../main.md) · [Node index](index-extension.md)

## Target

For a nonempty proper reachable image $S$, how soon can a **larger reachable image** be sent into it? [D-IMAGE-EXTENSION](def-image-extension.md) defines $\rho(X)=\max\{|Qv|:Qv\subseteq X\}$, with empty maximum zero, and $e(S)=\min\{|u|:\rho(u^{-1}S)>|S|\}$.

## Current Result

Every proposed bound $Cn+d$ on all such local costs fails by [F-LINEAR-EXTENSION](fail-linear-extension.md). Even for a strongly connected irreducibly synchronizing binary DFA on $2p+1$ states, $p\ge3$, [T-DIRECT-BINARY](thm-direct-binary.md) has a reachable $p$-set of cost $(p^2+2p+2-(p\bmod 2))/2$. The separate [global policy question](main-policy.md) survives.

## Proof Routes

- **Lower bounds.** [First-drop structure](lem-first-drop.md) supports the [fixed ternary construction](thm-fixed-alphabet.md). [The selector encoding](thm-selector-extension.md) and [a direct binary construction](thm-direct-binary.md) give two binary proofs. [T-TERNARY-EXTENSION](thm-ternary-extension.md) separates local cost from the reset threshold.
- **Exact subclasses.** [Permutation and unit letters](thm-permutation-unit.md) reduce the question to transporting an ordered pair. [Alternating images](thm-alternating-images.md), [one fixed point](thm-one-fixed.md) and [rank three](thm-rank-three-extension.md) have separate formulas.
- **Composition.** [The union identity](lem-union-losses.md) accounts for the loss $|X|-\rho(X)$. [Fibre anchors](thm-fibre-anchor.md) turn rankwise upper bounds into a reset budget.

## Obstructions

[Exact reaching](thm-rank-skip.md) may cost quadratically more than mapping into a target with a rank skip. [Union monotonicity](fail-union-extension.md), [hereditary transfer](fail-hereditary.md) and [capacity heuristics](fail-capacity-heuristics.md) fail. An inverse set of large cardinality need not contain a large reachable image.

## Next Steps

Seek compatibility of several steps under [Q-POLICY-SQUARE](goal-policy-square.md). For a proposed local bound first compare its reachable-source condition with [D-IMAGE-EXTENSION](def-image-extension.md) and test it on [T-DIRECT-BINARY](thm-direct-binary.md). Use [complete small covers](calc-binary-extension.md) separately from [sampled inputs](calc-sparse-extension.md).
