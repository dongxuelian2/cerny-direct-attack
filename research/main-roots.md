# Moving roots and weighted growth

<a id="rank"></a>

[All topics](../main.md) · [Node index](index-roots.md)

## Target

Let $b$ rotate $\mathbb Z_M$ and fix the root $r$. In the base model $a(r)=0$, $a(0)=a(L)=r$, $0<L<M$, and $a$ permutes the other core states. Determine synchronization, reset cost and the scope of extensions to other kernels.

## Current Result

Put $t=M/\gcd(M,L)$. [T-CORE-SYNCHRONIZATION](thm-core-synchronization.md) characterizes synchronization by $t\ge3$ or $t=2$ with a split opposite pair. [T-HIGH-ORDER-CORE](thm-high-order-core.md) gives $\operatorname{rt}\le M^2$ for $t\ge3$. For $M=2L\ge6$, [T-RESIDUE-SQUARE](thm-residue-square.md) gives $\operatorname{rt}\le M^2-(L-d)$ if the paired-difference gcd $d<L$, and no synchronization for $d=L$.

## Proof Routes

- **Higher order.** [Coprime](thm-coprime-core.md) and [coset-preserving](thm-coset-payment.md) arguments isolate the harder cases handled by [T-HIGH-ORDER-CORE](thm-high-order-core.md). Read [T-EXACT-AVOIDANCE](thm-exact-avoidance.md) separately for exact avoidance when the remaining points are fixed.
- **Order two.** [Double root weight](lem-weighted-extension.md) → [period and rank](thm-period-rank.md) → [the residue argument](thm-residue-square.md). The weighted-growth condition in the first reduction is now proved for the synchronizing base model.
- **Different kernel.** Choose [primitive opposite differences](thm-primitive-opposite.md), [paired root and tail](thm-paired-root-cycle.md), [tail reordering](thm-tail-order.md), [positive kernel](thm-positive-kernel.md) or [a long tail](thm-long-tail.md) only after checking the actual cycle, kernel and omitted state.

## Obstructions

[Root exclusion](fail-core-exclusion.md) can cost eleven at order ten. [Three singular occurrences](thm-period-three-barrier.md) and [a residual graph shortcut](fail-residual-graph.md) fail in broader models. [F-FIXED-CORE-METRIC](fail-fixed-core-metric.md) invalidates direct transfer of the fixed-core metric.

## Next Steps

[Truncated proportional growth](goal-truncated-growth.md) remains a separate local question. It is unnecessary for the base-model square. For unmatched short tails compare [finite costs](calc-short-tail.md) with [the eight-occurrence obstruction](fail-short-tail-eight.md). Account for the root in every inverse step.
