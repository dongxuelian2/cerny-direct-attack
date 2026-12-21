# Exact small-codimension bounds

<a id="upper"></a>

[All topics](../main.md) · [Node index](index-low-defect.md)

## Target

Find the reachable-image extrema through $m=3$, and distinguish their quantifiers from compression of an arbitrary $(n-3)$-set. Use [D-AVOID-COMPRESS](def-avoid-compress.md) for conventions.

## Current Result

[T-ZERO-THROUGH-THREE](thm-zero-through-three.md) gives $\min(q,1),\min(q,3),\min(q,6),\min(q,9)$ for $m=0,1,2,3$. For $n\ge6$ every $(n-3)$-set compresses within nine original letters by [T-THREE-UPPER](thm-three-upper.md). The proof is analytic over every finite alphabet.

## Proof Routes

- **Upper bound.** Assume delay ten. [Three ordered pairs](lem-tight-types.md) reduce the possibilities to nine types. [Trajectory ranks](lem-three-domain-ranks.md), [B2 entry](lem-triangle-exit.md) and [literal exits](lem-closed-t-exit.md) feed the [nine-case proof](thm-three-upper.md). The [five-cycle](lem-five-cycle-hole.md) and [tight-core](lem-tight-core.md) arguments are independent checks.
- **Special cases.** [Triangle](lem-early-triangle.md), [first path](lem-early-path-two.md), [second path](lem-early-path-three.md), [mixed kernels](lem-early-kernel.md), [second-pair tail](lem-early-tail.md) and [matching](lem-three-matching.md) isolate the local arguments.
- **Lower bounds.** Use [T-DEFECT-TWO](thm-defect-two.md) at $m=2$, [T-TWO-BLOCK](thm-two-block.md) at $m=3,q=8$ and [T-THREE-LOWER](thm-three-lower.md) at $m=3,q\ge9$. Smaller gaps use [T-FIRST-FACES](thm-first-faces.md) and [T-COFINAL](thm-cofinal.md). [Binary enumeration](calc-binary-nine.md) is an independent check.

## Obstructions

At $n=5$ a [reachable pair](lem-early-path-three.md) can need ten steps to compress while avoidance succeeds within four. A universal cap of nine for pure compression needs $n\ge6$. The earlier computational controls do not enter the nine-step proof.

## Next Steps

To generalize the proof, compare [safe-word ranks](thm-safe-word-rank.md) with [the seven-layer split](main-four.md). Determine which common-image constraints survive after the first three short pairs cease to be forced.
