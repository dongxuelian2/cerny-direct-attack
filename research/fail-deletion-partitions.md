---
id: F-DELETION-PARTITIONS
status: proved
statement: "Some strongly connected minimal four-state alphabet has a strongly connected deletion with kernel graph 2K₂ and noninjective action on its two minimum partitions. Adding t transient states can add t indispensable letters and exactly t to reset time before taking the sink, while deleting an added letter leaves an isolated sink. For the Černý family n≥3 both deletion graphs are complete multipartite and merging distances run through 1,…,binom(n,2) exactly once despite a reset of length (n−1)²."
requires: [D-DELETION-KERNELS, L-DELETION-GRAPHS, L-CERNY-PAIR-POTENTIAL]
---

# Three tests for proposed reductions

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-DELETION-GRAPHS](lem-deletion-graphs.md) and
[L-CERNY-PAIR-POTENTIAL](lem-cerny-pair-potential.md)

## A transitive deletion with two colourings

On $0,1,2,3$ take the following output rows.

| letter | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| $a$ | 2 | 1 | 0 | 3 |
| $b$ | 2 | 3 | 1 | 0 |
| $c$ | 0 | 1 | 0 | 1 |

The cycle $b$ gives strong connectivity and $cabc$ resets.
Deleting $c$ leaves permutations. Deleting $b$ preserves the two
classes $02\mid13$ individually. After deleting $a$, the two edges
$01,23$ are preserved as a set of allowed edges by $b,c$. The map $c$
merges $02,13$, and $bc$ merges $03,12$. Thus $G_a=2K_2$ with
core $K_2$. It has just two unordered optimal colourings,
$02\mid13$ and $03\mid12$, both realized as minimum kernels.
Precomposition by $c$ sends both to $02\mid13$. This illustrates
precisely why the [general coordinate formula](lem-deletion-graphs.md)
uses a change of partition index as well as a permutation of labels.

## Transient padding

Take a strongly connected minimal alphabet on $h\ge2$ points. Adjoin
$t\ge1$ points $z_i$ fixed by all original letters, and letters
$f_i$ sending just $z_i$ to a chosen original point $q$. Every $f_i$
is necessary to empty its own singleton. Restricting any reset to
the old points and erasing the $f_i$ gives an old reset, so the old
letters remain necessary too. The threshold increases by exactly $t$,
by using all $f_i$ first and then an old shortest reset. The original
points form the unique sink. After deleting $f_i$, both that sink and
$\{z_i\}$ are closed. This realizes equality in the letter loss of
[the sink reduction](lem-deletion-sink.md).

For padding that retains strong connectivity and minimality together,
see the [deletion graphs of the Higgins lift](thm-deletion-lift.md).

## Slow merging under two partition actions

For $C_n$ let $a$ rotate and let $b$ send $n-1$ to $0$ while fixing
the other states. Deleting $b$ leaves a complete graph. Deleting $a$
gives the complete multipartite graph of the fibres of $b$. For
$n\ge3$ both are nonempty. The word $b(a^{n-1}b)^{n-2}$ resets.
The [exact potential](lem-cerny-pair-potential.md) takes each positive
value through $\binom n2$ once. Every radius-$t$ two-way ball thus
has size at most $2t+1$. Even the full collection of thin layers
in [the distance test](thm-pair-return-cover.md) can coexist with
a quadratic reset. A cubic obstruction needs further information on
the cost of merging many pairs.
