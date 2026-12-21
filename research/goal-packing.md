---
id: Q-PACKING
status: conjectured
statement: "For every fixed k≥1 and a>0, uniformly over complete synchronizing automata and disjoint families of ≥an k-sets, the maximum over nonempty words w of n² times the number of missed blocks divided by |w| tends to infinity."
requires: [T-PACKING, L-INVERSE-ANTICHAIN]
---

# The remaining inequality

[Route](main-inverse.md) · Uses [T-PACKING](thm-packing.md), [L-INVERSE-ANTICHAIN](lem-inverse-antichain.md)

<a id="target"></a>

For every fixed $k$ and $a>0$, prove that for every disjoint family
of at least $an$ sets of size $k$ there exists a word with
$$
 n^2 D_{\mathcal F}(w)/|w|\longrightarrow\infty
$$
uniformly over the automata and families as $n$ grows. By Theorem 1
this suffices and is necessary. Equivalently for each $k,a$ one may
seek a positive fraction of blocks avoided by one word of length
$o(n^3)$ along a subsequence of every proposed obstruction, by (4).

The outstanding case has simultaneous transversals up to $o(n)$
exceptions on minimizing images. At the least size, boundedly many
images can select almost all marks. Neither estimate prices the
individual exceptions on the $n^2$ scale. In particular a bound
$|A\setminus Ah|=o(n)$ controls the sum of the omission probabilities
for a fixed law. The lifting step of Theorem 3 needs small omission
probability on each vertex of edges at a prescribed destination.
A single repeatedly missed vertex can belong to all those edges.
