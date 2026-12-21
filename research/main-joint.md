# Common inverse tests on many images

[All topics](../main.md)

## Target

Can the inverse tests of one proper target across many different word images be represented together without losing their input labels?

## Current Result

Under the [linear selector and priced-image hypotheses](prop-priced-incidence.md), the [joint matrix](thm-joint-dimension.md) has rank $O(n)$ over any field. The [letter representation](cor-joint-functional.md) preserves small relations and carries an invariant $\lambda$ that is nonzero on $\ker P_0$. Independently, [persistence](thm-persistent-tests.md) controls the loss of tests and rank across every cut of a single word.

## Proof Routes

1. [Common sparse coordinates](lem-sparse-coordinates.md) and [relations after coordinate deletions](lem-erasure-relations.md) lead to [linear dimension](thm-joint-dimension.md), then [the conserved functional](cor-joint-functional.md).
2. In parallel minimize the sum of rank and test count under two-sided extension. [Theorem XXII](thm-persistent-tests.md) keeps the same inputs outside a single exceptional set of size $O(|w|/n)$ throughout the prefixes of $w$.

## Obstructions

A surviving test has a continuation realizing its labels. Different tests may need different continuations. A linear extension of a finite matrix alone does not impose the required support identities.

## Next Steps

Study [the kernel of the projection](note-joint-kernel.md) using second moments and the exact support condition. Combine [both orders of extension](note-extension-orders.md) on the same image before invoking bounds from different selector regimes.
