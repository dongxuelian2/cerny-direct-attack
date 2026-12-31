# Subcubic reset time · Research handoff

## Research status · 31 December 2026

The unrestricted bound $R_n=o(n^3)$ remains open. See the [subcubic map](research/main-subcubic.md), [draft directory](drafts/README.md) and [deletion graph index](research/index-deletion.md).

### Cut one odd relation

[PR 47, Sections 6–7](drafts/pr-47.md#6-cutting-the-list-and-choosing-states)
use [polynomial protection](research/thm-polynomial-relation.md).
For a fixed list of inverse sets, any sufficiently balanced cut
must be crossed in odd numbers by many states of every short image.
The states can be chosen to stay distinct through a long continuation.
One possible route is to find a cut whose odd crossings on a short
image are covered by few cliques of rapidly mergeable pairs.
The [three-list example](drafts/pr-47.md#5-three-lists-in-a-synchronizing-automaton)
has a long constant minimum but lacks a short word collapsing its target.

### Keep the graph of required separations

[PR 47, Sections 8–10](drafts/pr-47.md#8-keeping-the-separation-requirements-as-a-graph)
transport all previously required edges and insert new ones at every cut.
[Theorem 15](drafts/pr-47.md#12-a-gap-on-the-two-sides-of-a-single-cut)
gives a finite test for graph invariants. Seek an integer invariant
with sublinear total variation and vanishing mean gap in (32)
on a fixed quadratic interval. For the two simplest choices the
gap is the difference between chromatic number and clique number.

### Compare hit patterns on actual images

[Theorem 19](drafts/pr-47.md#14-one-majority-expression-for-all-short-fibres)
gives a separated set whose hit bits agree with some actual image
on any two short fibre tests. The image can depend on the pair.
For a compulsory pair on a linear image,
[Theorem 20](drafts/pr-47.md#15-the-possible-stopping-points-are-all-attained)
gives an exact count of disjoint indicators on one orbit.
The available depth need not exceed the logarithmic bound in (43).

[PR 47, Theorem 29](drafts/pr-47.md#23-charging-a-miss-separately-from-the-mean-count)
controls the miss probabilities on a law of full word images.
[Theorem 31](drafts/pr-47.md#24-from-the-mean-to-simultaneous-choices-on-triples)
gives one hit with high probability on the retained three-point
traces of any prescribed linear image. Each request can use its
own short word. The argument uses (87) before choosing one witness
per pair and the triangle removal lemma after this choice.

### Compare two rank scales

[PR 47, Theorem 32](drafts/pr-47.md#25-a-comparison-of-minimum-ranks-at-two-finite-scales)
uses the reciprocal of a variable price for both inserting and
moving points. Check the two factors in (89).
[Corollary 33](drafts/pr-47.md#254-a-bound-for-the-fixed-price)
bounds the original fixed price cost when $b_*<4\alpha$.

Read [PR 45, (2)](drafts/pr-45.md#1-the-finite-comparison) and [Sections 44–46](drafts/pr-45.md#44-one-row-for-two-different-prices) alongside the [rank definitions](research/def-reset-scales.md).
The draft combines [simultaneous observations](drafts/pr-43.md#22-carrying-a-prescribed-state-in-the-row) with [transport of merging times](research/lem-rooted-bands.md).
Review the two prefix choices in Section 44.2 and the uniform return condition (282) before applying Theorem 71.

[PR 47, Theorem 27](drafts/pr-47.md#21-a-common-law-of-separated-sets-for-two-ranks)
adds a law of separated sets to the two readings. Check (65) and
the two optimizers in (69). The [clique tests](drafts/pr-47.md#222-a-whole-partition-of-rapid-cliques)
in (77) work with one law for all words. A single realization
need not work for every word.

Under hypothetical cubic delay and $b_*<4\alpha$, [Section 46.1](drafts/pr-45.md#461-the-intermediate-density) excludes $2\alpha$ for the [intermediate density](drafts/pr-42.md#39-the-intermediate-integer-when-a-short-rank-is-below-three).
At $\rho=\alpha$ a singleton intersection need not be available. At $\rho=3\alpha$ the [transport rule](drafts/pr-45.md#45-a-three-point-relation-on-the-same-image) constrains triples. It remains to exclude persistent triples or find a different obstruction. The regime $b_*\ge4\alpha$ remains open.

### Independent questions

- [Inverse sets](drafts/pr-43.md#35-where-an-upper-bound-is-still-needed). Separate the two signs of a collision with a short word image when the omitted set is unrestricted.
- [Trajectory counts](drafts/pr-42.md#8-restarting-the-same-image-on-equal-length-blocks). Bound the replacement cost after protection ends.
- [Minimal alphabets](research/main-deletion.md#next-steps). Determine whether $M(n)>n$ is possible. The [six-state count](research/calc-six-minimal-alphabet.md) settles the last enumerated order.
- [Rooted actions](research/main-deletion.md#proof-routes). Test whether a linear clique can persist across thin merger layers under all deletion constraints.

### Earlier notes

The dated sections below preserve the review paths for [PR 43](#resume-here--29-december-2026), [PR 42](#resume-here--28-december-2026) and [PR 41](#previous-handoff--27-december-2026).

## Resume here · 29 December 2026

Start with [Theorem 11](drafts/pr-43.md#11-counting-inverse-images-instead-of-recovering-a-vector).
It gives uniform $o(n^3)$ when every letter misses at most
two states. Inverse letters acting injectively on a family
of short inverse sets force repeated doubling. A sparse
image gives an upper bound by counting the traces on it.
The resulting collision (40) is available for arbitrary
letters. The unresolved step is to separate the two sides
of its difference when one letter can miss many states.

For arbitrary letters, [Theorem 21](drafts/pr-43.md#17-excluding-two-covering-sets-by-a-mass-bound)
rules out covering an inverse of a calibrated test on a
linear image by two sets each collapsible in linear time.
The words collapsing them may differ. If the minimum
linear rank density is below $4\alpha$, Section 17.4
produces linearly many disjoint triples on a linear image.
Every linear prepend retains every member and every
linear continuation is injective on each triple.

[Theorem 25](drafts/pr-43.md#20-any-fixed-number-of-alternatives-by-moving-either-of-two-tokens)
gives any fixed number of choices for the second coordinate of
a pair in linear time, with the first output prescribed. It
needs only an independent set of positive density and a
sufficiently long merge time for the pair. [Theorem 22](drafts/pr-43.md#18-prescribing-one-coordinate-using-connected-components)
gives the initial two choices. Read Sections 19.1 and 19.3 for
the degree comparison and the identity (68). In Section 20 the
two tokens can move in either order. After identifying vertices,
both moves give the same matrix power. This gives a bound in
both directions in (71). The factor in (77) counts copies of
one distribution regardless of how fast balls grow.
[Corollary 26](drafts/pr-43.md#208-several-forbidden-fibres-with-one-prescribed-output)
prescribes an output while any fixed number of other inputs
avoid any fixed number of forbidden fibres. The fibres may
have unbounded size. The proof has no useful rate so far
for a growing number of exclusions.

[Lemma 28](drafts/pr-43.md#211-a-finite-count-with-errors)
counts binary strings by keeping only paths that take
one given input into the target. The accumulated error
per surviving path is at most the depth times the error
in one comparison. [Theorem 29](drafts/pr-43.md#212-realizing-the-two-branches)
uses this to omit one of two sets in $O(n\sqrt D)$ letters
when the sum of their masses is bounded by a third reading
up to the error in (81). Each of the three sets must be
collapsible within $D\le n^{2-\xi}$ letters, for fixed
$\xi>0$. Corollary 30 omits all but one of a fixed number
of pieces by a common word. The argument need not keep
the other side of a signed difference present.

[Theorem 31](drafts/pr-43.md#22-carrying-a-prescribed-state-in-the-row)
selects a random translate of the priced image containing
any prescribed point. In (84) a single choice of the law
for each origin works for all short words. The tests are
chosen for each destination. They avoid its whole closed
merger neighbourhood through $H$. The sum in (83) even
allows a comparison at every letter, with the row replaced
at each cut. Corollary 32 gives exact readings on a list
when the tests there are cliques.

[Theorem 34](drafts/pr-43.md#23-exact-counts-on-two-lists-by-rounding-a-circulation)
compares two lists of traces, disjoint within each list.
It gives a subset containing any one prescribed input
and having the same count on each pair of traces. For
two packings of inverses of one test, each with at most
$n^{1/2+2\eta}$ members on the stated length scale,
all counts can be made exactly one. The rounding lemma
places errors on auxiliary edges before the integer choice.

[Theorem 35](drafts/pr-43.md#24-recovering-all-state-readings-from-one-test)
uses Corollary 26 after stopping when the weighted
variance can drop only slightly. All state readings
are then approximated by combinations in (94). For
two rows test (97) on their original mass scale.
Proposition 37 chooses a common word from the masses
alone, for a prescribed list of inputs.
[Theorem 38](drafts/pr-43.md#244-an-identity-submatrix-over-every-field)
gives an identity minor on most of an independent set.
For each input make several inverse tests disjoint
away from it, then delete a common small set.

[Theorem 39](drafts/pr-43.md#25-how-much-information-protected-readings-can-carry)
sums the costs of changing a protected reading over any
sequence of revelations about a short word. The fibre
can be chosen after each answer. In (103) the energy
may be large, but the sum in (104) is $O(n)$ with no
factor for the number of stages.
[Corollary 40](drafts/pr-43.md#253-two-consequences-for-the-whole-family)
rules out binary trees of linear depth with a fixed
separation of conditional means.

[Theorem 41](drafts/pr-43.md#26-one-continuation-before-the-prepend-is-known)
prices the minimum of $\sum y_i\log y_i$ on the rows
attainable with a prescribed suffix. The relative
entropy in (109) transfers one stopping rule to all
linear prepends. In (112) a common suffix keeps a
positive density of outputs for every prepend. The
density may depend on both length budgets. For the
total mass in (113) one fixes a list of prepends first.

[Theorem 43](drafts/pr-43.md#27-revealing-a-random-insertion-by-counting-odd-blocks)
chooses a law on words before the binary tests. The
index of a random insertion can be located on a short
list if few tests give incorrect answers. For a graph
one tests parities by colouring edges independently.
[Corollary 44](drafts/pr-43.md#272-what-a-graph-can-hide-inside-blocks)
splits linearly many pairs simultaneously across a
partition into sets of bounded size. The endpoints
must stay distinct through a quadratic horizon.
[Corollary 45](drafts/pr-43.md#273-a-bounded-list-that-distinguishes-almost-all-inputs)
passes to a quotient preserving cubic delay and uses
a bounded list of words to distinguish almost all
inputs of a near-minimum image.

[Theorem 46](drafts/pr-43.md#28-moving-almost-every-pair-off-a-sparse-graph)
uses the alternatives in Theorem 25 to spread a matching
when the rank loss is sublinear through $T\gg n^2$.
One can read individual edge probabilities using
independent signs. Both endpoints get an error symbol
as soon as either loses its own output. This keeps
the record to two bits per state.
[Theorem 48](drafts/pr-43.md#29-counting-the-possible-images-by-local-recovery)
uses this to give many ways of recovering one entry
from the other entries in a small cell. On an image
$Y=Qz$ as in (122), all $Zwz$ with $|w|\le L=o(n^3)$
together have only $\exp(o(n))$ different membership
patterns, even when $|Y|/|Z|$ tends to an integer
greater than one. The terminal word is fixed.

[Theorem 50](drafts/pr-43.md#30-different-requests-at-different-inputs)
uses first selection to get (126) and the count in
(130). The row in Lemma 49 is the conditional mean
over requests first selected at a specified point.
It is chosen before the destination and the suffix,
so the bound must hold at every other output at once.
[Corollary 51](drafts/pr-43.md#303-a-common-lower-bound-in-every-row)
gives (131) in every row with one law. A companion
in the same target fibre must have merged before
the terminal word on the counted event. With no
companions (132) handles every unavoidable block
under one law. Corollary 52 gives
local recovery on any set losing only $o(n)$ points
in a fixed quadratic window.

[Theorem 53](drafts/pr-43.md#31-counting-on-the-whole-state-set-by-keeping-the-merged-inputs)
allows the union to lose arbitrary rank. Use a bounded
number of example sets to control the cell sizes. At
each input sample just the other members of its cell
that have stayed separate. The result records the
exact counts on the assigned fibres. It gives a
common list of possible supports as in Part 16 of
PR 41 with the full $e=o(n)$ error. Equation (136)
contracts every difference with equal records. The
same equality can fail after the first step.

[Section 32](drafts/pr-43.md#32-predicting-a-second-output-after-seeing-the-first)
counts the same orbit edges with the two inputs
interchanged. In (137) the second outputs can all be
chosen in a given large set before one common route to
the desired first output. A linear construction thus
gives a quadratic separation interval for the alternatives.
For Theorem 55, use the full transformation in (46).
Sample five images to choose the input set. After the
terminal word is fixed, discard inputs of $Z$ with
appreciable probability of a collision. Apply (137)
to those left and compare the ordered pair laws.

[Theorem 56](drafts/pr-43.md#33-two-other-inputs-and-two-long-forbidden-fibres)
uses (138) at each of a sequence of independent choices.
Set aside one occurrence at a time and keep four copies
of each other occurrence, with repetitions. The set-aside
contribution in (144) almost reaches one. Uniform random
choices for the remaining occurrences bring the expected
number of exclusions above one. Thus two inputs can avoid
their respective quadratic length fibres in one word of
length $O(n\log n)$ with a prescribed output.

[Section 34](drafts/pr-43.md#34-the-cost-of-resetting-a-random-subset)
starts afresh from the reset time of a subset. Independent
inclusion with probability $1-e^{-x_i}$ transports exactly
by adding the parameters on fibres. In (148) the linear
cost controls the largest probability, the support cost
the smallest positive one, and the remaining term gives
the lower eigenvalue bound. Use (149) for extra inputs
chosen after the draw. The word itself must be prescribed.
For (152) the vector and off-diagonal changes are the
first and second order coefficients of the same nonnegative
function of the sample. Outside the chosen support (151)
only bounds the number of fast neighbours when the
expected extra time is bounded below.

[Theorem 20](drafts/pr-43.md#16-doubling-the-minimum-degree-by-fixing-the-whole-suffix)
compares the first and last omissions on linear images
under cubic delay. A single compulsory pair on one such
image gives a uniform $O(n\log n)$ bound for omitting
any one point on every linear image. This gives a
selector of length $O(n\log n)$ with a fixed quadratic
protection interval. In (55) the two disjoint sets are
neighbourhoods in the graph for the entire new suffix.
The minimum degree doubles for an additive length cost
in (56). A triple instead of a pair still leaves a choice
between two points after one is excluded.

For arbitrary letters, [Section 12](drafts/pr-43.md#12-transporting-the-actual-inverse-sets)
prices the log of the number of maximum traces on a moving
image. A single uniform law preserves exact traces and all
their input labels along a prescribed list of total length
$n^{2-\eta}$ for any fixed $\eta>0$, with probability $1-o(1)$.
The list has to be fixed before choosing the trace.

[Theorem 16](drafts/pr-43.md#13-inserting-a-word-between-two-random-words)
controls the conditional distribution of any observation of
a product when a word is inserted in the middle. The list
in Corollary 17 can be used after seeing either factor.
When testing a single bit, [Theorem 18](drafts/pr-43.md#14-one-binary-observation-along-all-the-cuts)
gives a linear cost and a coupling at all cuts of a word
of prescribed subcubic length. The random factors can
change from cut to cut.

[Section 15](drafts/pr-43.md#15-charging-additions-along-a-moving-set)
keeps the actual moving set and one marked state in the
comparison. Equation (52) gives a shorter argument for
terminal words alone. In one interval many new points
survive separately for a long time, yet every continuation
within half a unit of the minimum must eventually send
all of them into the image of the old points.

For an explicit rate see [Theorem 10](drafts/pr-43.md#10-a-rate-from-finite-rank-intervals).
The finite rank comparison gives $O(n^3\log\log n/\log n)$
if every letter misses at most one state. For the qualitative
argument see [Theorem 7](drafts/pr-43.md#8-a-subcubic-theorem-from-prediction-on-cycles).
A signed combination of $O(n\log n)$ cyclic
samples replaces a common multiple of all the periods.
At a single tail the discrepancy is a nonzero reading of
one state. For several tails, the
[kernel argument](drafts/pr-43.md#9-a-representation-for-several-tails)
recovers a binary column by the leading coefficient of a
minor. Equation (28) allows bounded letter defects with
subpolynomial heights. The other proof in
[Section 9.4](drafts/pr-43.md#94-when-the-missing-states-have-a-common-future)
allows arbitrary defects when the missing states eventually
coalesce under the letter itself. The main gap is to recover
a positive kernel vector at low cost without either bound.

The [state space draft](drafts/pr-43.md) proposes an
equivalence for the unrestricted subcubic problem. Start at
Theorem 1 for the quantifiers and at (4) for the main estimate.
A single family of disjoint sets observes every word.
[Sections 5 and 6](drafts/pr-43.md#5-one-experiment-that-moves-small-sets)
convert this to pairs of disjoint sets and a constraint on
integral rows. [Theorem 6](drafts/pr-43.md#7-separating-two-sets-by-a-word-image)
separates two sets that each collapse in linear time, allowing
different collapsing words. Its application to
[a quotient](drafts/pr-43.md#75-eliminating-the-observations-from-the-conclusion)
gives a test without weights. On a linear length image two
subquadratic word maps that agree outside any two fibres of
a linear length map must agree everywhere on the image.
Ruling this out, or proving
[(155)](drafts/pr-43.md#35-where-an-upper-bound-is-still-needed)
for real rows, would finish the argument. The general problem
remains open. All new statements are pending review.

## Resume here · 28 December 2026

The unrestricted $R_n=o(n^3)$ target remains open. The
[PR 42 draft](drafts/pr-42.md) starts from the merge of
[PR 41](https://github.com/dongxuelian2/cerny-direct-attack/pull/41).
Keep its results separate from the established nodes pending review.

Start with [Section 8](drafts/pr-42.md#8-restarting-the-same-image-on-equal-length-blocks).
Choose a small fixed $\eta>0$. From $Q$, apply $O(n^{1-\eta})$
blocks of length $\lfloor n^{2-\eta}\rfloor$. After each block
add every missing output from the same reference set of size
$\lfloor n^{1-\eta}\rfloor$ that is required and
protected on that block through $D=n^{2-o(1)}$. Cubic delay
forces at least $n^{1+\eta-o(1)}$ additions for some $\eta$.
An upper bound $n^{1+o(1)}$ for every such $\eta$ would suffice.
By the counting identity, it suffices to cover all prescribed
outputs by extra trajectories. The next step is to count
losses after protection expires.

1. [Section 7](drafts/pr-42.md#7-repeated-absence-of-one-point)
   gives a test for the general problem without a singleton-density
   assumption. Use the price minimizer $u$, $e=P|u|/n^2$ and a
   [protected point](research/cor-quadratic-protection.md) $p$ on
   $Qv$, with $h=n^2/(n+|v|)\to\infty$. After $u$ there are
   $\lceil h(1+e)\rceil$ factors $y_i v$, $|y_i|\le n$.
   A positive fraction of the cuts can be selected with $p$ absent
   and **no return to $p$ between any two selected cuts**.
   Bound this count by $o(h(1+e))$ to contradict cubic delay.
2. With linearly many unique representatives, [Sections 1–4](drafts/pr-42.md#1-a-comparison-valid-after-a-long-prefix)
   control mergers across different insertion times. At the end
   of a short interval an inserted label can still be tested before
   any merger with the sampled image. Use the nesting of suffixes
   when two insertions have different protection witnesses. After
   $K$ quadratic intervals the cost is $O(K)$ for the labels with
   high coverage and $O(K^2)$ for the exceptional ones. The
   selected absences in (15) all belong to the latter group.
3. [Sections 5–6](drafts/pr-42.md#5-varying-the-weight-of-a-missed-visit)
   give $r(s)-|Qu|\ge n/(\log n)^{o(1)}$ for $s=o(n^2)$ at
   arbitrary diameter and a conditional matching estimate. Check
   the variable weight in (14) and the fixed horizon that lets
   the argument use (7) at every renewal.
4. [Sections 9–10](drafts/pr-42.md#9-counting-neighbours-by-deleting-candidates)
   improve Part 15 of PR 41. To force $h$ fast neighbours,
   charge $2n+|v|$ per candidate. Use the same distance
   threshold after two prefixes with the same root image.
   Repeated returns to one specified state cost at most
   $h^2(2n+|v|)$. The finite check covers $h\le2$ for
   the degree argument and one companion for routing.
5. [Sections 11–12](drafts/pr-42.md#11-linear-cost-for-disjoint-sets)
   give $h$ disjoint sets in the prescribed neighbourhood
   at cost $(2h-1)(2n+|v|)$. For a prescribed terminal pair,
   branch after the checkpoints and use protection to retain
   the inverse sets. In (31) all the chosen predecessors are
   independent on one further image. Compare these incoming
   partners with the outgoing ones of the pair fan theorem.
6. [Sections 13–15](drafts/pr-42.md#13-a-law-for-one-required-fibre)
   identify the nonisolated points on $Qa$ with points that
   a short prepend can remove. The set is constant across the
   whole range of times in (35), and satisfies the two inclusions
   in (36) under concatenation. At each small fixed quadratic
   merger budget its size is comparable to the matching number.
   This yields $\Omega(n/\log n)$ disjoint pairs for
   $|a|=O(n^2/\log n)$ without a singleton assumption. Check
   that the route in (37) is chosen before the suffix is drawn.
7. [Sections 16–17](drafts/pr-42.md#16-keeping-only-columns-with-at-least-three-entries)
   give the same order for disjoint triples, each mapped by
   one word to the prescribed protected point. Restrict a
   fixed relation to nested images and count only terms still
   containing at least three points. A pair cannot grow in a
   restriction. By (48) the analogous packing into each of a
   linear number of prescribed targets needs only the inverse
   antichain and a common upper mass bound.
8. [Section 18](drafts/pr-42.md#18-charging-the-loss-before-a-triple-packing)
   uses the two-representative proof with separate costs for
   holding one point and coalescing the test. This gives
   linear triple packings on every linear image, and after
   any subquadratic continuation losing $o(n)$ points.
   The same count yields $b_*\ge3 C_0$ when $\Delta=o(n)$.
   Verify the two costs in (49) before using the consequences.
9. [Section 19](drafts/pr-42.md#19-preserving-the-three-inputs-under-two-other-words)
   allows two prescribed words of linear length. Every
   triple in a linear packing on $Qq$, $|q|=O(n)$, can
   be kept injective under both words. Select a whole
   block before paying for its coalescing word. Check the
   distinction between separation inside one triple and
   separation across different triples.
10. [Section 20](drafts/pr-42.md#20-testing-two-fibres-through-one-protected-point)
    extends the $h^{5/3}$ selection bound to two arbitrary
    coalescible parts with a single unrelated protected
    point. Enlarge the target before alignment and count
    overlaps twice. Only one terminal length is reserved.
11. [Sections 21–22](drafts/pr-42.md#21-separating-several-candidates-in-one-round)
    separate several candidates per round. First subtract
    two images to eliminate the common reading, which need
    not be an integer. Equation (63) forces four mutually
    separated points with $O_\zeta(h^{1+\zeta})$ uses of
    the basic length for every fixed $\zeta>0$ at error
    $o(1)$. Check that each new coordinate needs the
    reference image alone.
12. [Sections 23–24](drafts/pr-42.md#23-keeping-two-of-the-three-other-parts)
    give a four-output cost $O_\zeta(h^{5/3+\zeta})$
    in units of $2n+|v|$. After forcing two hits, discard
    one of the three remaining parts. With the additional
    output bound of PR 41, (66) gives the new multipliers
    $5/2$ through ratio eleven and $25/6$ through fourteen.
    The first potential ratios above eight remain open.
13. [Sections 25–26](drafts/pr-42.md#25-a-pair-and-a-set-of-persistent-points-on-different-images)
    exclude one compulsory pair on a separate image when
    a positive density of points persists under sufficiently
    long prepends. In (69) the graph changes with the suffix.
    The degree bound (20) avoids a logarithmic restriction on
    the suffix length. At $b_*<4\alpha$, (74) compares the
    first omission in a family of triples with a fixed upper
    quantile of omission times.
14. [Section 27](drafts/pr-42.md#27-allowing-losses-on-the-larger-set)
    allows errors smaller than one neighbourhood on a
    positive-density subset. [Section 28](drafts/pr-42.md#28-a-complete-bipartite-graph-and-a-transversal)
    uses the full image $Y=Qd$ and removes the persistent
    triangle assumption. Given a compulsory pair on $Qq$,
    compare maximum degree with the worst loss on $Ywd$,
    $|w|\le\max(n,|q|)$. Check the two lifts in (80)–(81)
    and why reflection of equivalence suffices to contradict
    the incidence lemma.
15. [Sections 29–30](drafts/pr-42.md#29-controlling-the-largest-degree-by-prepending)
    avoid the full rank loss. For $A(s,t)$ allow the root
    to lie outside the image. A short witness to small
    degree removes many neighbours of any vertex of high
    degree by one prepend. After these removals use the
    transversal argument. Check the length $S/50$ and the
    use of external roots to lift both sides. Under (2)
    each fixed-price fibre has at least three representatives
    through $n\exp(c\sqrt{\log n})$ letters. Without (2)
    a compulsory pair gives the isolation estimate (85).
16. [Sections 31–32](drafts/pr-42.md#31-changing-the-price-on-the-last-power-interval)
    vary the price with $n$ on the final power interval.
    Equation (87) gives twice that interval's rank density
    at each fixed exponent below two and at least one.
    Under (91), the fixed-price cost is at most a power
    strictly below one. The contraction in (90) has a
    variable singleton count. The resulting exceptional
    set in (93) can depend on the entire prepend.
17. [Section 33](drafts/pr-42.md#33-two-different-coalescing-words-on-the-longer-interval)
    permits two distinct coalescing words on the two
    parts of a compulsory set. Under (2), inputs can be
    kept distinct through two prescribed words as in (55)
    up to the length in (86).
18. [Sections 34–36](drafts/pr-42.md#34-increasing-the-probability-along-a-triple)
    give $r(n\exp(c\sqrt{\log n}))\ge2R+\Omega(n/\log n)$
    at arbitrary diameter, without (2). Start with (100)–(103).
    One law is followed by a deterministic word chosen anew
    at each step. A triple raises the probability at the
    mate of a second endpoint. This controls a disjoint
    family even when its triples have different merging words.
19. [Sections 37–39](drafts/pr-42.md#37-lifting-whole-sets-through-a-long-word)
    lift all cliques outside one exceptional set of outputs.
    The inputs chosen to witness a failure can depend on the
    output. Under (107), (108) gives a rank bound across any
    fixed number of the intervals in Part 12 of PR 41. Under
    (91), the intermediate integer $\rho/\alpha$ is two.
    Equation (111) controls input counts before arbitrary
    subcubic words. Two inputs may coalesce.
20. [Section 40](drafts/pr-42.md#40-a-merger-creates-a-triangle-of-persistent-points)
    derives a persistent triangle from a single early merger.
    Under (91) with $n+|q|=o(I)$ every paired endpoint on
    $Qq$ has minimum merger time of order $I$ there. The
    lower bound uses the whole family, and holds for all
    individual endpoints without a changing exception set.
21. [Sections 41–43](drafts/pr-42.md#41-two-alternatives-on-different-word-images)
    gather marks from many cuts, then keep one cut and
    change the suffix when passing to a mate. Under (121),
    all but $o(n)$ fibres have three representatives after
    a long shift, injective under each of two prescribed
    short maps. Only the triple packing needs the longer
    budget in (116). This saves one logarithm. The weighted
    version (118)–(119) allows fractional packings and
    repeated outputs. The power estimate (123)
    uses the moving price, and requires $\gamma<1$.
22. [Sections 44–45](drafts/pr-42.md#44-replacing-the-reference-image-between-blocks)
    replace the reference image at boundaries between
    groups of rounds. Under (2) and with a choice of
    connecting words, (126) gives logarithmic average loss
    per block. A discarded position in (128) has to miss
    the protected set at several consecutive checks.
23. [Section 46](drafts/pr-42.md#46-three-representatives-in-a-minimum-fractional-cover)
    applies (119) to the dual of fibre capacity. Equation
    (132) pays for overlaps at all the shifted rows using
    one capacity difference. At equality of the limiting
    ratio three, almost every set by weight has exactly
    three representatives after the indicated restriction.
24. [Section 47](drafts/pr-42.md#47-sparse-merger-graphs-on-nested-images)
    combines degree reduction and repeated matchings on
    nested images. It needs only a large independent set.
    In (138) both the time and the cost of the image have
    a power separation from the relevant endpoints when
    the prescribed length is a power below the horizon.
25. [Section 48](drafts/pr-42.md#48-comparing-the-number-of-pairs-with-the-selected-time)
    uses unequal intervals to give $nD=o(T)$ in (139).
    Every path merging a pair from $Z d$ has to leave
    the pairs covered by any $K$ short images and the
    pairs touching a small prescribed set, for at least
    $K$ consecutive cuts.
26. [Section 49](drafts/pr-42.md#49-a-common-exceptional-set-for-all-cuts-and-all-neighbours)
    takes $K$ polynomial on the scale of T-POLYNOMIAL-RELATION.
    Equation (143) retains all neighbours of each surviving
    point along a word. Equation (144) retains the full
    span of incident tests on the original labels.
27. [Section 50](drafts/pr-42.md#50-a-fractional-matching-that-survives-lists-of-words)
    prices the maximum entropy of a fractional matching.
    The loss of prescribed labels under each extension
    is bounded by (145). Thus one integral packing works
    on an entire list under (147). The packing can depend
    on the list. Use (148) for disjoint triples.
28. [Section 51](drafts/pr-42.md#51-simultaneous-isolation-needs-constraints-of-growing-size)
    counts single additions to a set whose subsets through
    size $k$ can be isolated separately. The multiplicity
    in (152) is at most $k$ for a newly admitted set.
    Use the finite hypothesis (150). Linear selectors
    with quadratic protection are already excluded by
    [Su, Corollary 2](https://hexagonmath.org/pdf/2612.08622v1#page=2).
29. [Sections 52–53](drafts/pr-42.md#52-one-row-for-all-short-words-and-all-changes-of-weights)
    charge all net gains from changes of weights along
    a single word at price $o(1/n)$ per letter. Check
    the last increase on the preimage of each final
    clique, then (106) for the untouched cliques.
    Equation (155) gives simultaneous matchings into
    translates of one set. A deficit below one in
    (156) for all $uv$, $|u|\le n$, at the selector
    of (32) would suffice.
30. [Section 54](drafts/pr-42.md#54-a-fractional-partition-controlling-all-short-words)
    gives one row admissible at $M$ and one fractional
    partition by cliques at $4M$ with weighted positive
    deficit at most $o(|w|/n)$ simultaneously for every
    $|w|\le M/2$. Check the common stopping rule in (164)
    and cancellation through the crossing edge. Equation
    (166) also covers all rows in the same closed family
    at a cost equal to the loss of mass.
31. [Section 55](drafts/pr-42.md#55-one-inverse-moment-on-an-actual-image)
    saves one logarithm over (AA4). At each cut reweight
    the moving inputs by the reciprocal of the average
    mass there. In (167) total contributions add through
    mergers. For (169) pull the test back before counting
    distinct points.
32. [Section 56](drafts/pr-42.md#56-charging-the-excess-over-one-at-the-fixed-rank-price)
    obtains simultaneous bounds at price $O(1/n^2)$ per
    letter. In (176) the terms are separately nonnegative.
    The unselected fibres in (173) control the excess
    at the individual points in (172). The mean length
    in (177) still depends on the reference cost.
33. [Section 57](drafts/pr-42.md#57-a-law-on-sets-and-a-law-on-terminal-words)
    gives the integral version (180). The maximum in
    (182) is inside the expectation in $X$. The word
    $w$ is fixed before $X$ is sampled. Equation (185)
    also needs control of the upper tail of the law on
    terminal words.
34. [Section 58](drafts/pr-42.md#58-simultaneous-integer-readings-at-a-rank-below-twice-the-reference)
    charges misses and excesses together in (180) for
    all the points of $T_v$. There are linearly many
    for a subcubic word below $(2-\epsilon)R$. The
    random set precedes the words. In (190) choose a
    subsystem on the prescribed affine space before
    sampling the set.
35. [Sections 59–60](drafts/pr-42.md#59-two-nested-sets-with-a-common-set-of-exceptional-inputs)
    use two nested sets to make both bounds in (194)
    small. Check deletion from the inner set and addition
    to the outer set in (193). Equation (196) then controls
    failed fibres touching any specified set of vertices.
    In (199) choose one sample for the whole list and
    count distinct complementary signatures.

<a id="resume-here--27-december-2026"></a>

## Previous handoff · 27 December 2026

The unrestricted $R_n=o(n^3)$ target is open. The
[paper draft](drafts/pr-41.md) contains eighteen
arguments awaiting independent review. Its table of contents gives
the dependency order. The earlier roadmap below records the baseline
at revision 22d96c0. Keep draft claims separate from the established
nodes. Work on paper first. No enumeration or formalization is needed
for the next step.

### Last stopping point on PR 41

The last proof commit is `ec1e696` (Part 18). Parts 9–18 are
the additions to review. The notes here describe an **unproved**
continuation. There is no Part 19.

For the unrestricted question start from the [packing equivalence](research/thm-packing.md).
A possible change of representation is to track the disjoint sets
missed by one image over the full word. The bound in
[Part 18](drafts/pr-41.md#one-law-for-many-prescribed-inputs)
controls individual coordinates under a common law. It gives no
independence between them. In particular a bound on each
coordinate's chance of entering a fibre does not determine the
probability that the whole image misses it.

A separate, conditional question is whether the factor two in
[Part 1](drafts/pr-41.md#first-passage-below-twice-the-limiting-rank)
holds for every $s=o(n^2)$. The last attempt combined
[renewal in Part 13](drafts/pr-41.md#renewing-protection-at-successive-cuts)
with [joint hits in Part 14](drafts/pr-41.md#hitting-several-required-sets-with-one-image).
It assumed linearly many unique representatives. The missing step
concerns labels introduced at **different cuts** of one word.

For a fixed continuation $w$, write $w_i$ for its prefix of length
$i$. At a first merger in letter $i+1$, record the distinct states
$x,y$ at cut $i$. A sufficient certificate for counting many such
mergers would be one law on prefixes $f$ of length $O(n^2)$ and
a fixed $p>0$ with
$$
                    \Pr(\{x,y\}\subseteq Zf w_i)\ge p
$$
for each recorded pair. At each letter count only a forest of
pairs in each fibre. In each realization the covered edges then
cost at most the actual rank drop at that letter. Summing and
using Part 13, (4), bounds the number of records by
$O((1+|w|/n^2)/p)$. The records must be fixed independently
of the sample. Establishing these joint hits, or controlling the
uncovered records separately, is open.

The attempted split into time intervals tested the labels at
the **end** of each interval. Once $x$ and $y$ have merged, a
single trajectory covers their common endpoint even if it never
visited $y$. Thus terminal coverage cannot justify the displayed
inequality. Part 14, (2), still applies to a common set $U_b$ at
one cut. No improvement to the length range in Part 1 follows
from the attempted split.

### Ten new arguments for review

* [One law for many prescribed inputs](drafts/pr-41.md#one-law-for-many-prescribed-inputs).
  Test a measure on reachable tuples by products of fibres.
  Restricting to a fibre in one coordinate makes it possible to
  move that coordinate to any state. This bounds every marginal
  under the same law. Check the weights in (4) and the distinction
  between the separate tests in (3) and the common word in (7).
  The exponent in (1) still charges the length of the tests.

* [Dispersing visits and reducing the distance to integer rows](drafts/pr-41.md#dispersing-visits-and-reducing-the-distance-to-integer-rows).
  A law sends one input to a prescribed state outside a bounded
  set and keeps the hitting probability polynomially small at
  every input. Under cubic delay, a real row reading nearly the
  same nonzero value on all short inverses of a bounded target
  must have total distance to integers at least a power of $n$,
  with the precision and normalization in (1). Check the common
  time scale for all returns, the unused mass in (3), and the
  concentration of rounding errors in (5). Section 4 gives a
  common list of local sums without a price cost assumption.

* [Counting sets that pass the same partition tests](drafts/pr-41.md#counting-sets-that-pass-the-same-partition-tests).
  With small price cost $e$, describe all sets that are almost
  transversals after every prescribed short prefix. A list of
  size $\exp(o(n))$ gives a set between each independent one
  and its closed fast neighbourhood. Intersecting the list
  with any one independent carrier recovers the corresponding
  sets exactly. Check the tuple estimate for specified pairs,
  the use of one law per group of rows in (7), and the final
  pullback in (3). The list does not count arbitrary subsets
  of a large independent set.

* [Repeated visits to one point while fixing another](drafts/pr-41.md#repeated-visits-to-one-point-while-fixing-another).
  If the smallest fast neighbourhood in a short image has bounded
  size, another word of length $O(s+n)$ has an isolated output
  at half the merger budget. The constant depends on the degree
  bound and the size of a required set. Under the singleton
  hypothesis the minimum degree into any image of length
  $o(n^2/\log n)$ therefore diverges. Check disjointness at the
  earlier cuts even in the case when all visits have one final
  image. In (7) the law works for every root but a single
  realization need not do so.

* [Hitting several required sets with one image](drafts/pr-41.md#hitting-several-required-sets-with-one-image).
  Assume a subquadratic word leaves at least $\sigma n$ unique
  representatives. Then one short prefix law hits each bounded
  list of required sets admitting a short reduction to bounded
  size with probability bounded below. It gives a loss bound
  $O(|t|/n^2)$ on persistent outputs under every word $t$.
  Check the conditioning in (5) and the multiplicity in (9).
  Section 4 uses a longer law to control misses on an arbitrary
  small subfamily chosen after the law. The estimates are for
  tests fixed independently of the realized prefix.

* [Renewing protection at successive cuts](drafts/pr-41.md#renewing-protection-at-successive-cuts).
  For the finite reference rank $R$ the draft gives
  $r(c n^2/\log\log n)\ge R+c n/\log\log n$ for some fixed
  $c>0$ at arbitrary diameter. More generally a word of length
  $s$ with a linear number of singleton intersections and $d$
  nonsingleton intersections satisfies
  $s+\Delta d=\Omega(n^2/\log\log n)$. Check the later of
  the two last protected visits, the timing through the check
  that discards a label and the use of price on a word longer
  than the protection interval. The open issue is the cost
  of repeated visits when $\Delta$ and $d$ are both linear.

* [Transporting clique weights through quadratic time](drafts/pr-41.md#transporting-clique-weights-through-quadratic-time).
  At small positive quadratic horizons, the limiting clique
  program has the form $\rho/k$ at each continuity point.
  Here $\rho$ is the limiting minimum rank density for words
  with periodic returns to a sparse image, and $\rho/\alpha$
  is an integer. Check the weighted matching before the first
  cut, the deletion across pieces and the suffix law with the
  inserted factors. The error is $o(n)$ per fixed number of
  quadratic intervals. Extending this comparison to the full
  time of a subcubic reference word is open.

* [Comparing two images by cancelling their common points](drafts/pr-41.md#comparing-two-images-by-cancelling-their-common-points).
  Under positive cubic delay consider a small power $n^\eta$ of
  rank surplus above $R=r(h)$. With $e=R-r(2h+s+3n^2)$,
  the draft reaches rank $R+O(en/T)$ by adding only
  $n^{2-6\eta}+T\Delta$ letters to the initial length $s$.
  The comparison word can vary with the two images. Check that
  the common continuation before (5) and the exceptional set
  in (6) stay fixed. This gives a short interval containing
  many first-passage times when the fixed-price word has length
  $O(n^2\log n)$.

* [Required pairs after a common suffix](drafts/pr-41.md#required-pairs-after-a-common-suffix).
  For every $|d|=O(n)$ the union of pairs hit by all $Qwd$ with
  $|w|\le\gamma n^2$ has size $o(n)$ if a linear set is independent
  through that horizon. This would give $b_*\ge3\alpha$. Check
  the histories ending in $d$ and the pulls of marked neighbours
  through returns. Su's full-state result is the case of empty $d$.
* [Multiplying vertex weights along one word](drafts/pr-41.md#multiplying-vertex-weights-along-one-word).
  For every subquadratic image and each fixed positive quadratic
  merger budget there must be $n^{1-o(1)}$ pairwise disjoint
  mergeable pairs under cubic delay. The finite estimate gives
  $r(cn^2)-|Qu|>n^{1-\varepsilon}$ for each fixed $\varepsilon>0$
  and a sufficiently small $c>0$. It compares actual ranks.
  The matching only guarantees a separate short merger per pair.
  A common word preserving many of the other opportunities after
  one merger would be stronger.

### Earlier first-passage question

Read [First passage below twice the limiting rank](drafts/pr-41.md#first-passage-below-twice-the-limiting-rank),
especially (2), (4) and (5). The new unrestricted-diameter conclusion
in the draft is
$$
     r(s)\ge (2\alpha-o(1))n \qquad (s=o(n^2/\log n))
$$
on an extracted strongly connected sequence with positive cubic
ratio. Here $\alpha$ is the minimum subcubic rank density. Try to
replace $o(n^2/\log n)$ by $o(n^2)$. Even that improvement would
still leave the unrestricted reset problem open.

1. Take the [fixed-price word](research/cor-cubic-price.md) $u$,
   $Z=Qu$, $R=|Z|$ and $e=P|u|/n^2$ for sufficiently large fixed
   $P$. Assume a word $a$ of length $s=o(n^2)$ leaves a linear
   number of fibres of $u$ with one representative in $Qa$.
   This follows if $r(s)/n$ stays strictly below $2\alpha$.
2. The draft gives $e=O(1+(s+n\Delta)\log n/n^2)$ by contracting
   against the nonsingleton fibres and applying
   [finite rank loss](research/thm-finite-rank-loss.md). On the other
   side, [adding points](research/prop-add-passing-point.md) followed
   by [suffix domination](research/lem-suffix-domination.md) forces
   $1+e=\Omega(n^2/(s+n))$. The original $Z$ must follow every
   enlargement. Under the common extension each extra point that
   lands in a singleton fibre forces the old image to miss it.
3. The remaining case has $s$ close to $n^2$ on the logarithmic
   scale. A sufficient next lemma is $1+e=o(n^2/(s+n))$ under the
   singleton hypothesis. Alternatively, add $\omega(1+e)$ points
   within one fixed quadratic protection budget while retaining
   the old image. A selector of length $o(n^2/\log n)$ protected
   for a fixed positive multiple of $n^2$ would suffice. The
   [polynomial selector](research/thm-polynomial-relation.md) may
   only be protected through $n^{2-o(1)}$, which can be shorter
   than $s$. Do not use it past that horizon.
4. Another possible test is to reuse the newly added points after
   a return to $Qa$. An added point landing on a protected output
   can be protected again. One would need a bound on the losses
   of the other added points under the **same** return. The
   argument of [Perera on free triples](https://doi.org/10.5281/zenodo.25438188)
   transports mass on a remaining set by filling its complement
   from matched representatives. Here a comparable transport
   would need to control all edges between the representatives
   and the remaining set. That control is missing.

### Other entry points and checks

* [Small diameter](drafts/pr-41.md#compulsory-pairs-and-rank-intervals).
  Check the two implications on the same subimage and the two
  residue budgets. The proposed cost is $k+3(j-1)$ instead of
  $k+2(j-1)$. The draft rules out $8\to4$ and gives $4/81$ for
  $\limsup\log_n\Delta<1/10$. For subpolynomial diameter the next
  profile to test is $9\to3$. The matrix iteration takes place
  on a fixed image. It consumes no further letters.
* [Relative rank](drafts/pr-41.md#slow-implications-and-relative-rank)
  and [overlapping classes](drafts/pr-41.md#overlapping-congruence-classes).
  The proposed reduction leaves relative rank two and bounded
  quotient order. Minimizing this order across cubic sequences
  rules out bounded cross-class cycles if it exceeds one. The
  argument does not force simplicity.
* [Marked tuples](drafts/pr-41.md#kernels-on-marked-tuples)
  and [local monoids](drafts/pr-41.md#full-local-transformation-monoids).
  Check that tuple families remain distinct under a common future
  word, including the decreasing horizon in (4). Then check the
  conditional sampling estimates (7)–(10). Under positive cubic
  delay the draft gets every rank up to a positive power of $n$
  and a full local transformation monoid of that degree. The
  prefix depends on the tuple. The cost of the common suffix
  recurs at each rank drop. Controlling the length of the
  idempotent remains open.
* [Singleton cuts](drafts/pr-41.md#singleton-cuts-and-invariant-subspaces)
  and [sparse maps](drafts/pr-41.md#sparse-maps-and-ordered-tuples).
  Check the first large matching level and the single sample
  shrinking its lists. An unconditional $O(n^3/\log\log n)$
  word is proposed for simultaneous annihilation of invariant
  row spaces containing no state difference. Its image can still
  have linear size. The remaining action on state differences is
  precisely where a reset proof needs more.

The comparison with the
[former-rank-three preprint](https://www.alphaxiv.org/abs/2612.subcubic-reset-bound-synchronizing-automata)
uses its abstract only. The draft proves its own implication and
sampling lemmas. The
[independent subcubic project](https://github.com/tomato414941/truth-mines/pull/481)
also records a kernel formulation and a long optimal word with
constraints on segment replacements. Neither is assumed in the proofs.

## Earlier roadmap

Read [the subcubic map](research/main-subcubic.md) first. For the unrestricted target $R_n=o(n^3)$ one missing estimate concerns the number of exceptional entries in a nearly integral row. The [pair-orbit map](research/main-pair-orbits.md) and [rank profile](research/main-rank-ratios.md) give the two sides of that comparison. The target remains open.

## Rank comparisons at arbitrary diameter

[Finite rank loss](research/thm-finite-rank-loss.md) and the [quadratic gap](research/thm-quadratic-rank-gap.md) constrain how quickly the minimum subcubic density can be reached. The [cubic slope](research/thm-cubic-slope.md) gives a [fixed price](research/cor-cubic-price.md) and a [strict gap at linear length](research/cor-separated-densities.md). If the subquadratic minimum density is already $\alpha$, all but $o(n)$ points of a minimizing image are individually protected on a common quadratic interval. The exceptional points can still support mergers.

## Pair orbits and individual selection

[Two prefixes](research/thm-one-remaining-output.md) give a linear budget when a prescribed first image leaves only one output for the companions. [Compulsory residues](research/lem-residue-mergers.md) force a real rank loss. [Separate budgets](research/thm-residue-selection.md) pay for these losses on a longer window than the one used for separation. For three outputs [one separated signature](research/lem-separate-signature.md) and [possible single hits](research/thm-singleton-partners.md) give [a nearly linear cost](research/thm-three-residues.md) for small errors. [Half-integral covers](research/thm-two-remaining-outputs.md) handle an unweighted hit. For more outputs see [Theorem LXXIII](research/thm-prescribed-coordinate.md).

## The next research tasks

1. [Compare the exponents](research/note-orbit-gap.md). Compare the separate lifetimes of the three outputs. At four outputs a pair may supply a compulsory sum even after individual signatures have been separated.
2. [Reach arbitrary diameter](research/note-uniform-partitions.md). A prefix averaged independently of the partition need not optimize any individual target.
3. [Use both word orders](research/note-extension-orders.md). Keep the same image for a lower bound on the size of a relation and a certificate avoiding prescribed inputs.
4. [Remove the integer-generator hypothesis](research/note-adaptive-averaging.md) or [force the extra invariant](research/note-joint-kernel.md) in the common reading representation.
5. Parallel approaches study [time outside the communicating pairs](research/note-external-pairs.md), [incidence separators](research/note-incidence-separator.md), [several surviving hits](research/note-multiple-hits.md) and [cost per simultaneous merger](research/note-tuple-rate.md).

## Notation

[Three rank scales](research/def-reset-scales.md) · [Stable images](research/def-reset-profile.md) · [Merger thresholds](research/lem-tuple-gaps.md) · [Cycle exponents](research/def-count-exponent.md). All lengths count original letters. The symbol $R(p)$ in the rank-profile route denotes normalized rank, distinct from $R_n$, the maximum reset threshold.

## Integer ratios and the length of a constant interval

[Integer rank ratios](research/thm-integer-ratios.md) and [signed rank loss](research/thm-rank-loss.md) give [linear discrepancy](research/thm-linear-discrepancy.md). [Simultaneous thinning](research/thm-simultaneous-thinning.md) converts a common law to an image with bounded counts. [Fibre capacity](research/thm-capacity-quantization.md) and [the output bound](research/thm-output-capacity.md) control the number of surviving outputs. [Residue windows](research/thm-residue-windows.md) exclude six followed by three for $\limsup\log_n\Delta<1/10$. See [the resulting coefficients](research/thm-diameter-coefficients.md).

## Two consequences of protection of an output

[Small relations](research/thm-polynomial-relation.md) have coefficient sum zero over every field. [Forward erasure](research/thm-forward-erasure.md) permits a common prefix for inconsistent equations avoiding a prescribed set. Budget their word lengths separately.

## The proof for arbitrary fixed cycle count

The [Theorem XLI draft](research/thm-few-cycles.md) applies to one word of length at most $n^{1-\eta}$, arbitrary trees and periods, and fixed $k$ or $k^2\log(2k)=o(\log\log n)$. It uses [an average of words in an integer cone](research/thm-integer-cone.md). The direct inputs are [incidence](research/lem-incidence.md), [the short target estimate (K1)](research/lem-quantitative-fibre.md) and [the suffix comparison (Q1)](research/lem-suffix-domination.md). The [route map](research/main-records.md) separates the draft from the [one-main-cycle theorem](research/thm-exceptional-cycles.md) and [bounds for special periods](research/main-phases.md).

## A test for a single row

[Marked groups](research/thm-universal-records.md) give sparse inverse sets on one image. The [single-row argument](research/thm-row-obstruction.md) asks whether one can restore a simple nonnegative row after averaging. Control changes on parts of each count, including during the first iteration.

## The current proof

For the cubic coefficient, [Theorem VIII](research/thm-one-ninth.md) gives $<1/9$. The latest [proof draft of Theorem XVII](research/thm-five-doublings.md) proposes $\limsup R_n/n^3<111/1000$. Start at [the kernel map](research/main-kernel.md). The [earlier review](docs/reset-review.md) preserves the mixing, reachable-pair and analytic envelope calculations. The [manuscript](papers/reset-bound/main.tex) still treats (M8).

## Verification and safeguards

Run from the repository root with assertions enabled.

```sh
python3 run.py script scripts/direct_attack/check_skew_reset_bound.py
python3 run.py script scripts/direct_attack/check_mixing_bound.py
python3 run.py script scripts/direct_attack/check_kernel_bound.py
python3 run.py script scripts/direct_attack/check_count_transport.py
python3 run.py script scripts/direct_attack/check_capacity_selection.py
python3 run.py script scripts/direct_attack/check_rank_product.py
python3 run.py script scripts/direct_attack/check_half_cover.py
```

The new checks cover [capacity and selection](research/calc-capacity-selection.md), [rank products](research/calc-rank-product.md) and [half-integral covers](research/calc-half-cover.md). See [the rational box totals](research/calc-kernel-boxes.md), [the finite test domains](research/calc-count-transport.md) and [the running guide](docs/RUNNING.md). For mathematical review prioritize (M1) to (M2), the antichain use in (I4), smoothing in (T10), the shared suffix in (T4) and the order of limits in (T18).

- Many individual $o(n)$ exceptions can have a linear union. Use a fixed finite family or prove uniformity.
- Pair merge time can increase after a word acts on both states. Different pairs may require different words.
- A cycle point can have extra predecessors. Under $0\mapsto1$, $1\mapsto0$, $2\mapsto0$ the point $0$ has two. See [Proposition XIII](research/prop-add-passing-point.md) for the valid transfer.
- Repeating a subquadratic word a linear number of times can exceed a quadratic budget. The linear certificate lower bound from [(I4)](research/prop-column-elimination.md) requires a linear selector.

The [integration record](docs/integration.md) links the source commits. See [the earlier cycle work](research/main-cycles.md), [the stable-image obstructions](research/main-subcubic.md), [Gu](https://doi.org/10.5281/zenodo.25196201) and [Szykuła](https://arxiv.org/abs/2608.24245).
