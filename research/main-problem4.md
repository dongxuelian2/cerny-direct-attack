# Avoid or compress a reachable image

<a id="constructions"></a>

[All topics](../main.md) · [Node index](index-problem4.md)

## Target

Determine the maximum shortest word that compresses a reachable image $S=Qv$ or loses a protected member of $\varnothing\ne A\subsetneq S$. Use [D-AVOID-COMPRESS](def-avoid-compress.md) for the quantifiers. Put $m=n-|S|$ and $q=n-|A|$. Compare binary and arbitrary finite alphabets in strongly connected synchronizing DFAs.

## Current Result

Both extrema equal $\min(q,B_m)$ for $m=0,\ldots,5$, with $B_m=1,3,6,9,11,14$. [The first four cases](thm-zero-through-three.md) are analytic. The [fourth](main-four.md) and [fifth](main-five.md) codimension upper bounds are computer-assisted. For $m\ge6$ the value is $q$ through $q=3m-1$. For $m=6$, [T-SIX-INTERVAL](thm-six-interval.md) places both extrema between $\min(q,17)$ and $\min(q,24)$.

## Proof Routes

- **Upper bounds.** Start with [L-UNIVERSAL-BOUNDS](lem-universal-bounds.md). To improve pure compression pass to [short pairs](def-short-pairs.md) and [rank budgets](main-budgets.md), then choose the [small-codimension](main-low-defect.md), [eleven-step](main-four.md) or [fourteen-step](main-five.md) proof.
- **Matching examples.** Use [T-FIRST-FACES](thm-first-faces.md) on the first two faces, [T-COFINAL](thm-cofinal.md) through $2m+1$, and [T-TWO-BLOCK](thm-two-block.md) beyond. For $m\ge4$ this gives $\min(q,3m-1)$ from below. [L-TRACK-RIGIDITY](lem-track-rigidity.md) and [L-CYCLE-RIGIDITY](lem-cycle-rigidity.md) test rigidity of this construction.
- **Parallel restrictions.** [A full-cycle letter](thm-full-cycle.md) gives $\min(|S|-|A|+1,2m+1)$. [Marked families](main-marked.md), [contractions](main-protection.md) and [finite cutoffs](main-arrivals.md) have their own hypotheses.

## Obstructions

The old binomial equality fails already at $m=3,q\ge10$. An instance-wise three-step induction fails by [F-THREE-STEP](fail-three-step.md). The sharp binary construction supplies no upper bound for all alphabets.

## Next Steps

The gap is $m\ge6,\ q\ge3m$. Test [the linear conjecture](goal-linear.md) first at $m=6$. [One mark](lem-single-mark.md) suffices for the unrestricted upper bound at fixed $m$. Read [cover improvements](main-cover.md) and [exit arguments](main-transversals.md) for two ways to reduce the remaining cases.
