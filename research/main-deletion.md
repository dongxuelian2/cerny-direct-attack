# Minimal synchronizing alphabets and deletion kernel graphs

[All topics](../main.md) · [Research draft and literature](../drafts/pr-44.md)
· [Node index](index-deletion.md) · [Finite checks](index-deletion.md#finite-checks)

## Target

Bound the largest size $M(n)$ of an inclusion-minimal synchronizing
alphabet and test the uniform $o(n^3)$ problem through actions on pairs.
The [conventions](def-deletion-kernels.md) include the empty deletion.
The [sink reduction](lem-deletion-sink.md) retains both strong connectivity
and alphabet minimality at cubic scale.

## Current Result

* **Alphabet size.** For $n\ge3$,
  [the general bound](thm-cut-alphabet.md) is
  $n\le M(n)\le\lfloor(11n-13)/6\rfloor$.
  [Full counts](calc-minimal-alphabets.md) and the
  [six-state search](calc-six-minimal-alphabet.md) give $1,3,4,5,6$
  at orders $2$ through $6$. With
  [transitive permutation letters](thm-transitive-alphabet.md)
  the sharp maximum is $n$ for every $n\ge3$. The same maximum
  holds for [permutations and semiconstants](thm-semiconstant-alphabet.md)
  with any number of orbits. At that maximum
  [the Černý bound holds](cor-semiconstant-square.md), including
  after loss of strong connectivity. Either a
  [rooted subalphabet of at most two letters](thm-rooted-two.md)
  or a [rank-two word using at most two letters](thm-rank-two-support.md)
  also forces $|\Sigma|\le n$, with arbitrary generator ranks. For
  [letter ranks at most three](thm-rank-three-alphabet.md),
  $|\Sigma|\le n$ and $\operatorname{rt}\le n+3$.
* **Partition actions.** If all deletion graphs are complete multipartite,
  [the sharp maximum](thm-deletion-forest.md) is $n-1$ and every
  generator has rank at least the alphabet size. For $n\ge4$,
  [equality under strong connectivity](thm-deletion-rigidity.md)
  requires at least $\lceil(n-2)/2\rceil$ permutation letters.
* **Rooted subalphabets.** Suppose some $B$ has a state reachable
  from all others and minimum rank $n-r$. The
  [moving clique bound](thm-rooted-subcubic.md) is
  $O(n^3((\sqrt n+r)\log(n)/n)^{1/3})$, even if every letter is
  singular. Thus $r=o(n/\log n)$ suffices. For
  [complete multipartite $G(B)$](thm-rooted-parts.md), $r=o(n)$
  suffices. Both statements apply to individual deletions.
* **Short returns.** A word of length $O(n)$ with a transitive
  permutation action by bounded-length words on its image or its
  kernel classes gives [uniform reset time](thm-local-returns.md)
  $O(n^{8/3}(\log n)^3)$. In particular this holds for a
  [rooted subalphabet](cor-rooted-returns.md) whose letters all have
  its minimum rank, with no restriction on that rank.
* **Two points per part.** For a rooted $B$ with complete multipartite
  kernel graph and parts of size at most two, the
  [pairwise choice theorem](thm-rooted-double.md) and
  [local comparison](thm-local-returns.md) give
  $O(n^{8/3}(\log n)^3)$ with no length assumption on a
  minimum word. If only the parts inside its sink have size at
  most two, $s=o(n)$ states outside the sink still permit
  subcubic reset.
* **Larger parts.** Let a rooted restriction permute parts of
  bounded size transitively. Suppose one fibre in its sink
  collapses in $g$ letters. For each fibre and destination
  in the sink list a bounded number of linear-length words
  sending that fibre to that point. If $d$ is the mean
  number of sink points missed by their combined images of
  the sink and $s$ states lie outside, the
  [coverage bound](thm-part-coverage.md) is
  $O(n^2(s+d+g\log n)+n^{14/5}(\log n)^{9/5})$.
  A version for unbounded sizes uses the largest fibres.
* **Conflicting representatives.** After a short suffix,
  [eliminate binary choices](lem-part-conflicts.md). On the
  remaining larger domains join labels admitting incompatible
  choices. [Bounded tree-depth](thm-part-conflicts.md) at a
  sufficient linear budget gives the two-point exponent when
  one whole part collapses in bounded length. This permits
  arbitrarily large parts and linear coverage losses.
* **Reset time.** At each $p$ count strong components $c_p$ on the
  other states using letters fixing $p$. The
  [stabilizer bound](thm-pair-stabilizers.md) is
  $\operatorname{rt}\le3(n-1)\sum_p c_p$. Hence mean $o(n)$ suffices.
  The [directed escape test](thm-deletion-escape.md) counts only
  components that survive repeated tests for short mergers.
  The [two-partition theorem](thm-pair-incidence.md) is an independent
  criterion for deletion actions whose strong components on pairs
  have small intersections. These tests allow unbounded defects.
* **Transitive permutation letters.** The [uniform bound](thm-local-returns.md)
  is $O(n^{8/3}(\log n)^3)$. For directed state diameter
  $h$ in the permutation letters, the [diameter bound](thm-transitive-subcubic.md)
  is $O(n^2h^{5/6}(\log n)^{1/3})$. All singular letters are allowed.
  [One large orbit](thm-orbit-residual.md) omitting $r$ states gives
  $O(n^{14/5}(r+1)^{3/10}(\log n)^2)$, subcubic for
  $r=o(n^{2/3}/(\log n)^{20/3})$.
  With [short transitive actions](thm-orbit-integer.md) fixing
  any bounded number of prescribed outside points,
  $r=o(n/(\log n)^7)$ suffices. This includes a
  [primitive action with bounded other orbit sizes](cor-orbit-stabilizers.md).
  For [bounded other orbit sizes alone](thm-orbit-stages.md),
  $r=o(n/(\log n)^{12})$ suffices. More generally use their
  sum of squares and least common multiple.
  For any permutation word of length $b\ge1$ with $k$ cycles, the
  [partition bound](thm-permutation-partitions.md) is
  $O((bn^2+\sqrt b\,k^{3/2}n^{5/2})\log n)$. Thus
  a short word with few cycles improves the estimate. The
  [cut bound](thm-permutation-cuts.md) gives $O_{b,k}(n^2\log^3 n)$
  for fixed $b,k$.
* **Cubic obstruction.** For $\operatorname{rt}\ge\varepsilon n^3$
  the [common clique theorem](thm-deletion-obstruction.md) forces
  $\Omega_\varepsilon(n^2)$ pairs of distinct merging lengths with
  only $O_\varepsilon(t+1)$ pairs at distance within $t$ of each
  length, simultaneously for all $t$. Every short continuation of
  each selected pair lies in a linear-size clique common to all
  restrictions with short finite mergers. Their clique indicators
  must span the full space under strong connectivity. At each retained
  pair one stabilizer component is small at every word budget, and for
  most choices of two deletions their pair components overlap in a
  positive fraction of the smaller component.

## Proof Routes

1. [Kernel graphs and changing colourings](lem-deletion-graphs.md)
   give the family preserved by each letter. Use
   [ordered witnesses](thm-deletion-forest.md) and
   [the equality case](thm-deletion-rigidity.md) for partition actions,
   or [transitive actions on minimum cliques](lem-rooted-cliques.md)
   for the [dimension count](thm-minimal-alphabet.md). The
   [graph span](lem-deletion-graph-span.md) counts pair components
   and tests partial alphabets during the six-state search. A
   [tree argument](thm-minimal-strict.md) excludes its last equality.
   For the [stronger coefficient](thm-cut-alphabet.md), vary
   the letter weights at a [fixed stationary row](lem-stationary-cuts.md).
   [Simultaneous zero coordinates](lem-stationary-faces.md) and
   [the graph of the cut memberships](lem-cut-cells.md) give
   a [rooted subalphabet](lem-cut-blocks.md) omitting many
   letters. Charge all but one to
   [differences inside cells](lem-cut-budget.md). The
   [checks](calc-stationary-cuts.md) test the facets, trees
   and leaf counts separately.
   With a disconnected restriction one can use
   [equal deletion ranks](lem-deletion-rank-ties.md), in particular
   for the [three-point action](thm-rank-three-alphabet.md).
   A sharp [rank-two test](thm-rank-two-anchor.md) would order the
   omitted deletions along [a spanning tree](lem-rank-two-tree.md).
   From each extra letter extract [a cut](lem-rank-two-switches.md).
   The [last two components](lem-rank-two-components.md) exclude
   [two such cuts](thm-rank-two-support.md).
   The [finite tests](calc-rank-two-tree.md) check the order and
   the individual letter conditions through seven states.
   For a [rooted subalphabet](thm-rooted-two.md) omitting $n-1$
   letters, [project a complete flag](lem-rooted-flag.md) to
   minimum cliques. Above rank two this forces a
   [step from four to two](lem-four-stage.md). A
   [chain of component joins](lem-rank-two-chain.md) then
   gives [four labels](lem-four-labels.md). Two noncommuting
   [returns on the quotient](lem-four-quotient.md) contradict the
   [flag on block differences](lem-quotient-flag.md). The
   [checks](calc-four-labels.md) include literal quotient resets.
   For a [transitive permutation subalphabet](thm-transitive-alphabet.md)
   compare the numbers of letters and irreducible summands. The
   remaining regular action uses [binary directions](thm-translation-directions.md),
   [period subgroups](lem-translation-periods.md) and
   [dimension descent](thm-binary-alphabet.md). The
   [small counts](calc-translation-alphabets.md) are independent checks.
   For [semiconstants](lem-semiconstant-split.md), splitting into
   units compares preimages and gives a [large fibre bound](cor-semiconstant-targets.md).
   Compute the kernel graph from [reachable terminal components](lem-semiconstant-graph.md).
   [Count permutation generators](thm-semiconstant-alphabet.md) on
   the common block partition and [test cuts of trees](thm-semiconstant-equality.md)
   at equality. The [four-state exceptions](calc-semiconstant-alphabets.md)
   need no enumeration for the [square](cor-semiconstant-square.md).
2. [Distance layers](thm-pair-return-cover.md) charge the cost of
   routing pairs within parts. [An incidence graph](thm-pair-incidence.md)
   bounds that cost across parts. Use either
   [point stabilizers](thm-pair-stabilizers.md) and
   [local walks](cor-local-moves.md), or
   [two translations](ex-deletion-slopes.md). A
   [minimal block family](ex-deletion-blocks.md) has all letter
   defects at least $n/8$ and growing alphabet size. The
   [directed example](ex-deletion-directed.md) passes the escape test
   with almost all point components singletons.
3. [Common cliques](thm-deletion-cliques.md) weight the distance cover
   by the sizes at which it can be needed. Combine the
   [escape estimate](thm-deletion-escape.md), the
   [local overlap lemma](lem-pair-overlap.md) and the distance layers
   for the
   [simultaneous necessary conditions](thm-deletion-obstruction.md).
4. For transitive permutation letters, [two transports](lem-permutation-bands.md)
   of each distance level and [interval selection](lem-row-intervals.md)
   approximate a slowly moving row by a row with few values.
   A [short path across a gap](lem-permutation-rate.md) then forces
   displacement per letter. The [integer extension test](lem-permutation-extension.md)
   gives [subcubic reset](thm-transitive-subcubic.md). The
   [finite controls](calc-permutation-bands.md)
   include inverses with no short word. Separately, [paths between levels](lem-permutation-displacement.md)
   give a bound from [one projection](thm-permutation-partitions.md).
   For few parts use [repeated crossings](lem-permutation-cuts.md)
   and [short word lists](thm-permutation-cuts.md). The
   [integer checks](calc-permutation-cuts.md) recover actual words.
5. For [one large orbit](thm-orbit-residual.md) use
   [simultaneous averaging](lem-permutation-averages.md) and the
   clique bound to limit each short fibre inside that orbit.
   [Two partial entries](lem-orbit-residual.md) produce a small
   system for [stationary weights](lem-orbit-weights.md).
   [Perturb the average](lem-orbit-gain.md) to get a strict surplus
   and [double it](lem-orbit-amplification.md) until the orbit
   itself gains a point. A [separate estimate](thm-permutation-orbit.md)
   uses [one clearing word](lem-permutation-entry.md) for
   [weighted extension](lem-permutation-clearing.md).
   Alternatively, [replace the entries on the large set by ones](lem-orbit-integer.md)
   at each step. Only a bounded number of outside units matter
   to a failed test. [Short loops](cor-orbit-stabilizers.md)
   check the action fixing their positions. The
   [finite controls](calc-orbit-integer.md) include singular actions.
   Without fixing points, [charge each remaining orbit in full](lem-orbit-stages.md).
   At some stage every outside path enters, even under arbitrary
   inserted permutations. [One passage](lem-orbit-stage-gain.md)
   then suffices per doubling. The
   [matrix checks](calc-orbit-stages.md) distinguish the outside
   row rank from the rank on all states.
6. For [rooted subalphabets](thm-rooted-subcubic.md), maximize
   [counts above a threshold](lem-rooted-bands.md) over the
   minimum images. [Displacement on common points](lem-rooted-rate.md)
   gives [contraction across changing cliques](lem-rooted-contraction.md).
   [Returning to one clique](lem-rooted-extension.md) converts the
   norm bound to strict growth. With a single kernel partition
   use the [maximum merging length between parts](thm-rooted-parts.md)
   instead. The [finite checks](calc-rooted-cliques.md) compare both
   orientations of the transport and verify the energy calculation.
7. [Restricting returns](thm-kernel-returns.md) to prefixes through
   $n-\operatorname{rank}(w)+1$ preserves the minimum rank, stability
   and all maximum cliques. In a [weighted action](thm-transitive-returns.md)
   the gaps between merging costs are controlled by the price of one
   return. For [a rooted restriction](cor-rooted-returns.md) use
   the distance to the sink points from one minimum clique or the
   permutation action on the kernel classes. The
   [two lift checks](calc-kernel-returns.md) expand actual reset words.
8. [Propagate binary implications](lem-part-implications.md)
   using one fixed suffix to choose representatives realizable
   in pairs. Short pair steps need only respect the two relevant
   input fibres. Apply the range estimate to
   [remove all marks](lem-permutation-sweep.md) at one designated
   position and use it again for [strict extension](thm-rooted-double.md).
   The [finite controls](calc-rooted-double.md) expand the
   pair paths and the removal sequences.
   With larger domains, retain [incompatibility through binary
   paths](lem-part-conflicts.md). Force one choice per vertex on
   [each branch](thm-part-conflicts.md) separately. The
   [selection checks](calc-part-conflicts.md) compare projected
   solutions before and after elimination.
9. [Link intersecting cycles](lem-local-transports.md) and
   average across [short threshold intervals](lem-local-bands.md).
   The number of transported targets may vary with the starting
   point. Choose it also by [the multiplicity of the distance](lem-scaled-bands.md).
   Applying the estimate at [every neighbourhood size](lem-local-rate.md)
   improves [both return bounds](thm-local-returns.md) at large
   diameter. [The checks](calc-local-transports.md) use unequal
   cycle lengths, level multiplicities and interval counts.
10. [Fix the two points separately](lem-fibre-gaps.md) to
    compare their merging length to the maximum in their two
    fibres. Signed row differences cancel after summation
    over labels. [Separated levels](lem-part-levels.md) and
    the sweep lemma then give [the reset bound](thm-part-coverage.md).
    [Two list choices](calc-part-coverage.md) test the effect
    of covering more points.

## Obstructions

The [two-edge matching](fail-deletion-partitions.md) requires changes of
colouring even in a strongly connected deletion.
[One exceptional graph](ex-deletion-one-exception.md) suffices to
remove the permutation lower bound at equality. The
[rank-two chain](thm-rank-two-anchor.md) has $n-1$ indispensable letters
including one of rank two. Even a
[chain of deletion graphs](ex-deletion-rank-four.md) allows $n$
indispensable letters all of ranks three and four.
[Transient padding](fail-deletion-partitions.md)
can account for every letter lost in the sink reduction. The
[Higgins lift](thm-deletion-lift.md) retains the general problem at half
rank. The [Černý family](fail-deletion-partitions.md) has a full sequence
of distinct pair distances and a quadratic reset.
The [four-layer family](ex-deletion-four-layers.md) has no permutation
word acting as a single cycle, a growing defect and a quadratic
threshold. Its one-letter stabilizers have quadratically many
components in total.
For a complement of size $r$ the
[outside chain](calc-orbit-residual.md) gives a surplus of
$2^{-r}$ with no immediate gain in orbit cardinality. A one-state
complement already defeats a direct sign reversal for two words.
In the [parity example](ex-orbit-integer.md) two outside points
defeat a direct replacement of the inside weights by ones.
The [minimal singular family](ex-orbit-integer.md) distinguishes
fixing a bounded number of points from fixing all of them.

The [five-state test](fail-rooted-counts.md) refutes equal counts
for the two transport directions on the intersection of minimum
images. In the [two-copy family](ex-rooted-copies.md), all three
letters are singular and indispensable. Deleting one leaves two
minimum images and two minimum kernels. The full threshold is
quadratic even with growing defects.
The full range of that example admits short transitive returns.
An [extra edge](fail-kernel-returns.md) outside every maximum
clique can survive a linear increase of the prefix length even
for a return word of defect one.
For the [adjacent exchanges](ex-rooted-sweep.md) with $m$ parts
of size two, a minimum word needs $\binom m2+m$ letters after
deletion. The full reset threshold is $\binom m2+2m-1$.
With [rotating layers](ex-part-layers.md) of size $k\ge3$
all letters are singular. The threshold is $\binom m2+3m-4$.
No word shorter than $\binom m2$ admits transitive permutation
actions on either its image or its kernel classes.
In the [common-layer examples](ex-part-conflicts.md) half
the blocks always receive a common layer. Coverage misses a
linear number of points even with unlimited lists. The
conflict graph is a disjoint union of cliques.

## Next Steps

Determine whether $M(n)>n$ is possible. A first such example must be
of order at least seven, be strongly connected, have at least three
letters in every rooted subalphabet, have no rank-two word over
any two letters, have
some letter of rank at least four, have intransitive permutation
letters and contain a singular letter other than a semiconstant.
For every positive mixture of its letters it would also give
at least two [stationary cuts](lem-stationary-cuts.md) with
disjoint groups. The current count still allows a positive
fraction of the states in repeated directions and nonsingleton
cells.
For reset time, the first
missing step is to exclude a linear clique persisting through a
quadratic interval of thin distance layers under the simultaneous
deletion constraints. Under cubic delay each rooted subalphabet
must lose $\Omega_\varepsilon(n/\log n)$ states at minimum rank,
or $\Omega_\varepsilon(n)$ for a multipartite kernel graph.
In the latter case each minimum word must have length
$\Omega_\varepsilon(n^{3/2}/(\log n)^{9/2})$, and if the sink
omits $o(n)$ states then some part contains at least three
sink points.
If all sink fibres have bounded size and one collapses in
$o(n/\log n)$ letters, the coverage test forces $\Omega(n)$
missed points on average for every bounded number of
linear-length choices when the sink omits $o(n)$ states.
In the same regime [the conflict graph](thm-part-conflicts.md)
at a suitable larger budget must also have an induced subgraph
requiring a polynomial number of vertices in any balanced
separator, even after the allowed domain removals.
Every permutation orbit
omits at least $\Omega_\varepsilon(n^{2/3}/(\log n)^{20/3})$ states.
If it omits $o(n/(\log n)^7)$ and the other orbits have bounded
sizes, the large orbit must have an invariant partition into
a bounded number of classes greater than one.
For outside orbit sizes $s_i$ of lcm $q$ the
[stage bound](thm-orbit-stages.md) requires
$\sum_i s_i^2+r\ln(nq)(1+\ln n)^{11}=\Omega_\varepsilon(n)$.
The [draft](../drafts/pr-44.md) records the cost of handling these
exceptions and the obstruction when they are numerous.
