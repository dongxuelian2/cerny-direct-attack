# Merge graphs and the subcubic problem

[All topics](../main.md) · [Node index](index-subcubic.md)

## Target

Prove $R_n=o(n^3)$ without restricting the alphabet. By [sink reduction](def-reset-profile.md) one may work with strongly connected synchronizing DFAs. A uniform $o(n^2)$ first drop on every linear-size set would suffice.

## Current Result

The general target is open. [T-SMALL-CORANK](thm-small-corank.md) proves it if $D(L)=o(n)$ for every $L=o(n^2)$. Otherwise [L-STABLE-OBSTRUCTION](lem-stable-obstruction.md) confines a quadratic compression obstruction to a stable image of density $1-a$ with $0<a<1$ and an initial interval of vanishing fast degree. [T-RELAXED-TRANSIT](thm-relaxed-transit.md) gives a separate sufficient condition on low-corank routes and a supply of cheap edges. The general coefficient is below $1/9$ by [kernel averaging](thm-one-ninth.md), with a [draft improvement](thm-five-doublings.md) to $<0.111$. Under cubic delay [a protected point](thm-polynomial-relation.md) and [integer rank ratios](thm-integer-ratios.md) coexist on a suitable subsequence.

At arbitrary diameter the [product of two rank differences](lem-rank-product.md) gives a [finite rank estimate](thm-finite-rank-loss.md) and a [necessary loss near quadratic length](thm-quadratic-rank-gap.md). At cubic length the [initial slope is finite](thm-cubic-slope.md). A [fixed price](cor-cubic-price.md) then gives a strict gap between the [linear and subcubic minimum densities](cor-separated-densities.md) under positive cubic delay.

For arbitrary diameter [signed rank loss](thm-rank-loss.md) and [linear discrepancy](thm-linear-discrepancy.md) apply on each rank plateau above exponent two. For small diameter [a separate coefficient theorem](thm-diameter-coefficients.md) gives $7/128$ when $\limsup\log_n\Delta<1/10$.

### Restricted alphabets

- **Small defects, under review.** [Theorem 11](../drafts/pr-43.md#11-counting-inverse-images-instead-of-recovering-a-vector) gives uniform $o(n^3)$ if every letter has rank at least $n-2$. For rank at least $n-1$, [Theorem 10](../drafts/pr-43.md#10-a-rate-from-finite-rank-intervals) gives $O(n^3\log\log n/\log n)$.
- **Transitive permutation letters.** [Local returns](thm-local-returns.md) give $O(n^{8/3}(\log n)^3)$ with arbitrary singular letters.
- **Rooted subalphabets.** [Moving cliques](thm-rooted-subcubic.md) give $o(n^3)$ when the minimum rank is $n-o(n/\log n)$. See the [deletion map](main-deletion.md) for variants and the independent alphabet-size question.

## Proof Routes

### Drafts under review

- [An integer or a signed matrix](../drafts/pr-47.md#482-an-integer-or-a-signed-matrix). A [comparison by entropy](../drafts/pr-47.md#481-a-comparison-independent-of-support-size) keeps positive and negative masses separate under all future words. It supplies a comparison at every fixed power separation, with either a common integer count or signed equations on marked traces.
- [A matrix recording all the cuts](../drafts/pr-47.md#47-a-matrix-recording-all-the-cuts-of-a-word). At the last rank density, [Theorem 83](../drafts/pr-47.md#473-the-simultaneous-estimate) gives simultaneous one-hit tests for every bounded part size through $n^{1+c-o(1)}$, where $c$ is the width of a final constant interval in the rank profile.
- [Matching through two word extensions](../drafts/pr-47.md#46-matching-through-two-word-extensions). One set supplies representatives on every linear continuation. [Theorem 80](../drafts/pr-47.md#463-expansion-with-one-forbidden-output) treats overlapping requests and permits one forbidden output after any continuation of positive quadratic length up to the given horizon.
- [A function on ordered pairs](../drafts/pr-47.md#45-a-function-on-ordered-pairs). Fixing one input in the [comparison by random signs](../drafts/pr-47.md#442-comparisons-with-a-common-endpoint) gives readings independent of the history of a marked pair. Without the fixed input the comparison now works up to $a<1/2$ in the integer argument.
- [Detection of signed rows](../drafts/pr-47.md#42-detecting-a-signed-row). The average and the normalized difference of two images give a lower bound on the largest reading. [Sampling at different rates](../drafts/pr-47.md#432-sampling-at-different-rates) improves the exponent in the protection bound to $1+\min(c/2,1/5)-o(1)$.
- [A power lower bound for protection](../drafts/pr-47.md#41-a-power-interval-with-no-protected-output). Under cubic delay, [every pair on every linear image](../drafts/pr-47.md#411-omitting-any-pair-on-a-linear-image) can be omitted by a subquadratic prepend. Charge for the [joint record of inverse counts](../drafts/pr-47.md#39-charging-for-the-entire-record-of-one-target) and use [one assignment](../drafts/pr-47.md#40-one-solution-outside-a-small-set) for all tests outside a small set.
- [A common mass at isolated outputs](../drafts/pr-47.md#37-comparing-all-isolated-outputs-by-random-signs). Reveal random choices of tests in reverse order. The [integer obtained from the common reading](../drafts/pr-47.md#38-an-integer-from-the-common-reading) counts surviving representatives.
- [A common set of exceptions](../drafts/pr-47.md#36-isolating-a-coordinate-on-an-entire-tree). On a continuation of the reference image, short observations recover all but $O(1+b|u|)$ original labels over every abelian group. The exceptions are fixed on a tree of depth $\Omega(n^2/(1+b|u|))$ before choosing the target.
- [Simultaneous injections](../drafts/pr-47.md#31-one-actual-image-for-many-prescribed-injections). Choose one actual image on which every word of a prescribed list is injective. A positive power of the state count is allowed for the list length at linear word lengths. [Strict expansion](../drafts/pr-47.md#313-simultaneous-representatives-and-strict-expansion) compares every subset of a linear image with its minimum count under quadratic prepends.
- [Pairs with a guaranteed hit](../drafts/pr-47.md#30-a-graph-of-pairs-with-a-guaranteed-hit). A single such pair under a law of separated sets gives larger sets with at most one miss at high probability. One can force the position of the miss by a prepend.
- [Matching entire fibres](../drafts/pr-47.md#29-matching-entire-fibres-at-once). An [integer optimum face](../drafts/pr-47.md#28-a-facet-on-every-intermediate-graph) gives a permutation of the outputs of each linear word. Each neighbouring pair of fibres merges by one subquadratic word. A rank drop of $D$ gives at least $\lceil D/3\rceil$ disjoint triples, each with a common merging word.
- [A finite rank comparison](../drafts/pr-47.md#25-a-comparison-of-minimum-ranks-at-two-finite-scales). For strongly connected synchronizing automata, $r(Cn)\ge2r(K)-o(n)$ when $K/(n^{8/3}(\log n)^{1/3})\to\infty$. Under cubic delay with $b_*<4\alpha$, [Corollary 33](../drafts/pr-47.md#254-a-bound-for-the-fixed-price) locates the last rank plateau.
- [One hit on bounded parts of any size](../drafts/pr-47.md#26-one-hit-on-bounded-parts-of-any-size). The joint entropy of noisy counts controls a common law on word images, uniformly over short words chosen separately for each test. [Short integer relations](../drafts/pr-47.md#33-short-integer-relations-between-observations) give time $n^{3/2-o(1)}$ for three-point traces. A [spectral estimate](../drafts/pr-47.md#34-choosing-the-summands-from-pair-frequencies) trades the length of the reference word for the size of the traces.
- [A common law of separated sets](../drafts/pr-47.md#21-a-common-law-of-separated-sets-for-two-ranks). Realize the higher mass readings by actual sets of the lower rank. [Equal marginals](../drafts/pr-47.md#221-one-experiment-for-different-continuations) constrain simultaneous choices across different words.
- [One majority expression](../drafts/pr-47.md#14-one-majority-expression-for-all-short-fibres). Under cubic delay the same separated set gives a realizable pattern on any two short fibre tests. [Theorem 20](../drafts/pr-47.md#15-the-possible-stopping-points-are-all-attained) applies this simultaneously at every node of a binary tree.
- [Two fixed words](../drafts/pr-47.md#13-two-fixed-words-and-the-inverse-sets-of-all-their-products). A compulsory pair on a linear image gives a binary tree of inverse sets. On each independent set of the conflict graph the bad prefixes lie on one path.
- [Graphs of separated states](../drafts/pr-47.md#8-keeping-the-separation-requirements-as-a-graph). Price a finite list of graph invariants together. [Changing the assignments](../drafts/pr-47.md#9-changing-simultaneous-assignments-for-free) costs no letters. [Theorem 15](../drafts/pr-47.md#12-a-gap-on-the-two-sides-of-a-single-cut) bounds the gap between the two optimizations.
- [Cuts of an odd relation](../drafts/pr-47.md#6-cutting-the-list-and-choosing-states). Combine [polynomial protection](thm-polynomial-relation.md) and [suffix domination](lem-suffix-domination.md) to get a [binary space](../drafts/pr-47.md#7-a-space-that-survives-all-the-deletions) that survives deletions on every short image. [Three lists](../drafts/pr-47.md#5-three-lists-in-a-synchronizing-automaton) show a limit of pairwise matching.
- [Two-scale comparison](../drafts/pr-45.md#44-one-row-for-two-different-prices). Compare the readings of two families of tests using a common row. Check [returns to a single image](../drafts/pr-45.md#46-the-comparison-needs-only-returns-to-one-image) before using the resulting restriction on density.
- [Draft index](index-subcubic-drafts.md). Follow the inverse set, pricing and trajectory arguments by topic. The [handoff](../HANDOFF.md) records dependencies and unresolved estimates.

### General methods

- **Rank comparisons.** [A reference word](lem-rank-product.md) or [a fractional cover](lem-capacity-product.md) → [rank loss](thm-finite-rank-loss.md) → [a finite gap](cor-rank-gap.md). See the [integer comparison on each partition](lem-rank-intersections.md) and [finite controls](calc-rank-product.md).
- **Three outputs.** [Separate one signature](lem-separate-signature.md) and [limit single hits](thm-singleton-partners.md) → [nearly linear residue cost](thm-three-residues.md).
- **Transport.** [Compress a word image](lem-image-compression.md) → [phase cap](thm-phase-cap.md) and [fibre-degree deficit](lem-fibre-deficit.md) → [prefix sparsity](thm-prefix-sparsity.md). [Triangle transport](thm-triangle-transport.md) refines degree transport. [Multiscale matching](thm-small-corank.md) would finish from [early positive density](goal-fast-onset.md).
- **Returns.** [Small rank of bounded returns](thm-short-returns.md), [collapse of a fibre-congruence class](thm-fibre-collapse.md) and [random returns](thm-random-returns.md) are separate sufficient hypotheses.
- **Two filters.** [Track length and corank together](thm-filtered-doubling.md). [T-RELAXED-TRANSIT](thm-relaxed-transit.md) needs $L$ cheap edges at each relevant scale, allowing expensive edges elsewhere.
- **General obstruction.** [Protect an output](main-selectors.md) → [grow every separated pair orbit](thm-pair-fans.md) → [prescribe one coordinate](thm-prescribed-coordinate.md) → [many exceptions](cor-quadratic-exceptions.md). Compare [the rank profile](main-rank-ratios.md) and [the early drop for small diameter](cor-early-rank-drop.md).
- **Capacity and residues.** [Thinning](thm-simultaneous-thinning.md) → [third-capacity bound](thm-third-capacity.md) → [output counts](thm-output-capacity.md). [Two budgets for residues](thm-residue-selection.md) → [improved exponent](thm-residue-windows.md) → [diameter bounds](thm-diameter-coefficients.md).
- **Other methods.** [Disjoint inverse sets](main-inverse.md) give an equivalent avoidance target. [Cycle counts](main-cycles.md) give subcubic results for restricted alphabets.

### Deletions and group actions

- **Deletion kernel graphs.** [Minimal alphabets](main-deletion.md) have linear size. Independently [two partitions of pairs](thm-pair-incidence.md) give subcubic reset for small overlaps and [point stabilizers](thm-pair-stabilizers.md) suffice when their mean component count is sublinear. The [common clique obstruction](thm-deletion-obstruction.md) allows arbitrary defects.
- **Rooted subalphabets.** [Moving minimum cliques](thm-rooted-subcubic.md) give subcubic reset from a rooted subalphabet of minimum rank $n-o(n/\log n)$. With a [complete multipartite kernel graph](thm-rooted-parts.md), $n-o(n)$ suffices. This allows all-singular alphabets.
- **Short returns.** [Transitive actions](thm-local-returns.md) on an image or on kernel classes give $O(n^{8/3}(\log n)^3)$ for bounded generator lengths and a return word of length $O(n)$. This covers [rooted restrictions](cor-rooted-returns.md) in which all letters attain the minimum rank, whatever its size. For [parts of size at most two](thm-rooted-double.md) pairwise choices also allow a quadratic return length.
- **Transitive permutation letters.** [Local transports](lem-local-bands.md) give [uniform subcubic reset](thm-local-returns.md) in $O(n^{8/3}(\log n)^3)$ with arbitrary singular letters. A permutation word of bounded length with boundedly many cycles also gives the [cut bound](thm-permutation-cuts.md) of $O(n^2\log^3 n)$.
- **Outside one orbit.** [Stationary weights](lem-orbit-weights.md) and [amplification](lem-orbit-amplification.md) give [subcubic reset](thm-orbit-residual.md) for $o(n^{2/3}/(\log n)^{20/3})$ exceptional states with arbitrary other orbit sizes.
- **Prescribed fixed points.** If for each fixed $h$ words of bounded length fixing any $h$ or fewer outside points still permute the large set transitively, [integer transfer](thm-orbit-integer.md) allows $o(n/(\log n)^7)$ outside states.
- **Other orbit sizes.** If those sizes have sum $r$, sum of squares $o(n)$ and lcm $q$ with $r\log(nq)(\log n)^{11}=o(n)$, [successive entries](thm-orbit-stages.md) give subcubic reset without fixing any outside points.

## Obstructions

[Frankl–Pin](thm-corank-floor.md) limits uniform corank assumptions. [Simplicity](fail-simple-returns.md) and even [binary irreducibility](fail-irreducible-returns.md) fail to ensure cheap returns. [Transversals](fail-transversal-shortcut.md), [a leaky band graph](thm-band-barrier.md) and [small fibres](thm-small-fiber-stability.md) block three further shortcuts. [A cocycle cover](thm-cocycle-cover.md) and [a reset-preserving lift](thm-layer-lift.md) test whether a proposed restriction really simplifies the problem.

## Next Steps

### Two rank scales under cubic delay

Start with the [two-scale research draft](../drafts/pr-45.md#44-one-row-for-two-different-prices).
On a sequence with positive limiting cubic reset ratio, let $\alpha$
be the minimum subcubic rank density and $b_*$ the infimum at fixed
linear multiples. For $b_*<4\alpha$, the
[return comparison](../drafts/pr-45.md#46-the-comparison-needs-only-returns-to-one-image)
excludes $2\alpha$ for the intermediate density in
[PR 42, Section 39](../drafts/pr-42.md#39-the-intermediate-integer-when-a-short-rank-is-below-three).
The remaining values are $\alpha$ and $3\alpha$. In the latter
case, the [clique parameter is three](../drafts/pr-47.md#223-the-three-point-case-at-the-intermediate-rank).
Determine whether the [transport rule for triples](../drafts/pr-45.md#45-a-three-point-relation-on-the-same-image)
and the common event constraints can persist under all linear continuations. The draft also leaves
$b_*\ge4\alpha$ open.

### Other sufficient steps

- [Inverse sets](../drafts/pr-43.md#35-where-an-upper-bound-is-still-needed). Find a short image meeting exactly one sign of the difference in (40).
- [Trajectory covers](../drafts/pr-42.md#8-restarting-the-same-image-on-equal-length-blocks). Prove an $n^{1+o(1)}$ bound on protected additions for every sufficiently small fixed $\eta>0$.

First examine [the three-output case](note-orbit-gap.md) or combine [both orders of extension](note-extension-orders.md) for arbitrary diameter. Independently try to control the onset time in [Q-FAST-ONSET](goal-fast-onset.md) or obtain the low-corank edge supply in [T-RELAXED-TRANSIT](thm-relaxed-transit.md) from structural information. Distinguish the corank needed to move one state from the maximum corank of all short words.
