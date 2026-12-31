# Merge graphs and the subcubic problem

[All topics](../main.md) · [Node index](index-subcubic.md)

## Target

Prove $R_n=o(n^3)$ without restricting the alphabet. By [sink reduction](def-reset-profile.md) one may work with strongly connected synchronizing DFAs. A uniform $o(n^2)$ first drop on every linear-size set would suffice.

## Current Result

Pending review, [Theorem 11 of PR 43](../drafts/pr-43.md#11-counting-inverse-images-instead-of-recovering-a-vector)
proves uniform $o(n^3)$ when all letters have rank at least
$n-2$. Counting short inverse sets forces two of them to
coincide after one inverse letter. Their difference lies
on the missing states of that letter.

For unrestricted letters [Theorem 20 of PR 43](../drafts/pr-43.md#16-doubling-the-minimum-degree-by-fixing-the-whole-suffix)
shows that under cubic delay a single pair on a linear
image meeting every image with a given quadratic prepend
budget forces every point on every linear image to admit
an $O(n\log n)$ omitting prepend. Either member of the
pair then gives a selector of length $O(n\log n)$ with
protection through a fixed quadratic interval.

[Theorem 21 of PR 43](../drafts/pr-43.md#17-excluding-two-covering-sets-by-a-mass-bound)
rules out a cover by two linearly collapsible sets for
every subquadratic inverse of a calibrated test on a
linear image. Below $4\alpha$ at linear lengths this
forces a linear family of disjoint persistent triples.
They also stay distinct within each triple under every
linear continuation.

The [two-token walk in Theorem 25 of PR 43](../drafts/pr-43.md#20-any-fixed-number-of-alternatives-by-moving-either-of-two-tokens)
prescribes the first output of a pair and gives any fixed
number of alternatives for the second in linear time when
the pair takes superlinear time to merge. They stay distinct
under all continuations with any given linear bound.
The [law on words in Corollary 26](../drafts/pr-43.md#208-several-forbidden-fibres-with-one-prescribed-output)
can keep any fixed number of inputs out of any fixed number
of forbidden fibres while prescribing one output, with no
merge time assumptions. The length is linear if the words
defining the fibres have linear length.

[Theorem 29 of PR 43](../drafts/pr-43.md#212-realizing-the-two-branches)
turns a one-sided inequality for three readings into a word
missing one of two sets. If each set collapses within
$D\le n^{2-\xi}$ letters, for fixed $\xi>0$ and $D\ge n$,
the word has length $O(n\sqrt D)$. The three collapsing
words may differ.

[Theorem 31 of PR 43](../drafts/pr-43.md#22-carrying-a-prescribed-state-in-the-row)
carries a prescribed point with probability one in a
random independent set. A family of disjoint tests
outside the destination's merger neighbourhood works for
all incoming words and all origins. The squared errors
sum to $o(1)$ along any path of length at most $n^{1+\eta}$
for some fixed $\eta>0$, allowing the row to change at
the cuts as in (83).

[Theorem 34 of PR 43](../drafts/pr-43.md#23-exact-counts-on-two-lists-by-rounding-a-circulation)
gives a family of labels of linear size. For two short
words, every edge from a first label to a second lies on
a directed cycle, even on a short word image. One can
select a balanced subset containing any given edge and
visiting all but $o(n)$ nonzero labels exactly once.

[Theorem 35 of PR 43](../drafts/pr-43.md#24-recovering-all-state-readings-from-one-test)
uses the variance lost on merging to recover all state
readings after one common word. Two rows agreeing on
short inverses of one bounded test satisfy (98) when
their readings are bounded and (97) holds.
[Theorem 38](../drafts/pr-43.md#244-an-identity-submatrix-over-every-field)
gives a single identity minor over every field after
discarding an arbitrarily small fraction of an
independent set. The words have linear length.

[Theorem 39 of PR 43](../drafts/pr-43.md#25-how-much-information-protected-readings-can-carry)
bounds the sum of the squared changes in the most
affected protected reading as information about a word
is revealed. For a fixed tolerance the number of
separated reading patterns in any weighted Euclidean
distance (105) is $\exp(o(n))$, even on a sufficiently
small fixed quadratic window.

[Theorem 41 of PR 43](../drafts/pr-43.md#26-one-continuation-before-the-prepend-is-known)
chooses one continuation for a prescribed set of
trajectories before the prepend is known. For fixed
$A,\eta>0$ some $|d|\le\eta n^2$ keeps a linear set
of outputs in every $Qvd$ with $|v|\le An$. These
outputs stay separate under every further word of
length at most $An$.

[Theorem 43 of PR 43](../drafts/pr-43.md#27-revealing-a-random-insertion-by-counting-odd-blocks)
uses the information in a random insertion. For any
partition into sets of bounded size, Corollary 44
sends the two endpoints to different blocks for a
positive fraction of a matching of linear size in
one word. The union of the pairs must stay independent
for a quadratic time. Section 27.3 gives a reduction
to quotients in which a bounded list of words can
distinguish almost all inputs of a near-minimum image
by their block labels.

[Theorem 46 of PR 43](../drafts/pr-43.md#28-moving-almost-every-pair-off-a-sparse-graph)
moves all but $o(n)$ edges of a matching off any
graph with $O(n)$ edges on an interval of length
$T\gg n^2$ with rank loss $o(n)$ on the input set.
[Theorem 48](../drafts/pr-43.md#29-counting-the-possible-images-by-local-recovery)
uses several returns to get an identity submatrix
on almost the whole image. This gives the uniform
count (123) of images of the fixed-price set $Z$
after words with a common suffix.

[Theorem 50 of PR 43](../drafts/pr-43.md#30-different-requests-at-different-inputs)
uses the first random selection of a moving input.
Each input may specify its own list of blocks and
a bounded list of companions to keep out unless
they have merged. Corollary 51 gives one word law
with probability at least $\gamma/n$ of success at
each destination outside an arbitrarily small
fraction in **each** row. The exceptional destinations
may depend on the input and companions.

[Theorem 53 of PR 43](../drafts/pr-43.md#31-counting-on-the-whole-state-set-by-keeping-the-merged-inputs)
assigns a short word to each state and counts the inputs
arriving together with that state. Only $\exp(o(n))$
records occur for all subcubic images of $Z$ in a
prescribed window. This works on $Q$ itself. At fixed
accuracy a bounded list of words also gives contraction
in mean for every difference with equal records.

[Corollary 54 of PR 43](../drafts/pr-43.md#32-predicting-a-second-output-after-seeing-the-first)
gives a quadratic separation interval for the second
outputs in a linear construction. Theorem 55 chooses
a single random word and a linear set. For every pair
of distinct inputs there, no bounded list based on the
first output predicts the second with probability bounded
away from zero. This allows any prescribed subcubic
continuation after the random word.

[Theorem 56 of PR 43](../drafts/pr-43.md#33-two-other-inputs-and-two-long-forbidden-fibres)
prescribes one output and lets two other inputs each
avoid a separate forbidden fibre. Under cubic delay
the construction costs $O(n\log n)$ letters even for
defining words of length up to a fixed positive multiple
of $n^2$. Neither fibre need be chosen before the law
of the word.

[Section 34 of PR 43](../drafts/pr-43.md#34-the-cost-of-resetting-a-random-subset)
selects a random subset using its own reset time.
Theorem 57 obtains a positive definite matrix from the
extra times for single inputs and pairs. Theorem 59
bounds its total variation in Frobenius norm by
$O(|w|\log(2n)/n^2)$ along any prescribed word of length
at most $n^2$, using the same random subset at every cut.

Independently, [Theorem 7 of PR 43](../drafts/pr-43.md#8-a-subcubic-theorem-from-prediction-on-cycles)
proves uniform $o(n^3)$ when all letters have rank at least
$n-1$. The proof works at arbitrary alphabet size and
diameter. It predicts the cyclic part of a reading and uses
the last rank interval below exponent three.
The [finite proof in Theorem 10](../drafts/pr-43.md#10-a-rate-from-finite-rank-intervals)
improves this to $O(n^3\log\log n/\log n)$ by iterating
a rank comparison with a factor tending to two.
The [linear action on observations](../drafts/pr-43.md#9-a-representation-for-several-tails)
gives the same bound for maximum letter defect $d\ge1$ and
maximum height $H\ge1$ with $d!\,H^{d-1}=n^{o(1)}$.
On a strongly connected automaton one can instead require
each letter to merge all its missing states by iteration.

The general target is open. [T-SMALL-CORANK](thm-small-corank.md) proves it if $D(L)=o(n)$ for every $L=o(n^2)$. Otherwise [L-STABLE-OBSTRUCTION](lem-stable-obstruction.md) confines a quadratic compression obstruction to a stable image of density $1-a$ with $0<a<1$ and an initial interval of vanishing fast degree. [T-RELAXED-TRANSIT](thm-relaxed-transit.md) gives a separate sufficient condition on low-corank routes and a supply of cheap edges. The general coefficient is below $1/9$ by [kernel averaging](thm-one-ninth.md), with a [draft improvement](thm-five-doublings.md) to $<0.111$. Under cubic delay [a protected point](thm-polynomial-relation.md) and [integer rank ratios](thm-integer-ratios.md) coexist on a suitable subsequence.

At arbitrary diameter the [product of two rank differences](lem-rank-product.md) gives a [finite rank estimate](thm-finite-rank-loss.md) and a [necessary loss near quadratic length](thm-quadratic-rank-gap.md). At cubic length the [initial slope is finite](thm-cubic-slope.md). A [fixed price](cor-cubic-price.md) then gives a strict gap between the [linear and subcubic minimum densities](cor-separated-densities.md) under positive cubic delay.

For arbitrary diameter [signed rank loss](thm-rank-loss.md) and [linear discrepancy](thm-linear-discrepancy.md) apply on each rank plateau above exponent two. For small diameter [a separate coefficient theorem](thm-diameter-coefficients.md) gives $7/128$ when $\limsup\log_n\Delta<1/10$.

## Proof Routes

- **Rank comparisons.** [A reference word](lem-rank-product.md) or [a fractional cover](lem-capacity-product.md) → [rank loss](thm-finite-rank-loss.md) → [a finite gap](cor-rank-gap.md). See the [integer comparison on each partition](lem-rank-intersections.md) and [finite controls](calc-rank-product.md).
- **Three outputs.** [Separate one signature](lem-separate-signature.md) and [limit single hits](thm-singleton-partners.md) → [nearly linear residue cost](thm-three-residues.md).
- **Transport.** [Compress a word image](lem-image-compression.md) → [phase cap](thm-phase-cap.md) and [fibre-degree deficit](lem-fibre-deficit.md) → [prefix sparsity](thm-prefix-sparsity.md). [Triangle transport](thm-triangle-transport.md) refines degree transport. [Multiscale matching](thm-small-corank.md) would finish from [early positive density](goal-fast-onset.md).
- **Returns.** [Small rank of bounded returns](thm-short-returns.md), [collapse of a fibre-congruence class](thm-fibre-collapse.md) and [random returns](thm-random-returns.md) are separate sufficient hypotheses.
- **Two filters.** [Track length and corank together](thm-filtered-doubling.md). [T-RELAXED-TRANSIT](thm-relaxed-transit.md) needs $L$ cheap edges at each relevant scale, allowing expensive edges elsewhere.
- **General obstruction.** [Protect an output](main-selectors.md) → [grow every separated pair orbit](thm-pair-fans.md) → [prescribe one coordinate](thm-prescribed-coordinate.md) → [many exceptions](cor-quadratic-exceptions.md). Compare [the rank profile](main-rank-ratios.md) and [the early drop for small diameter](cor-early-rank-drop.md).
- **Capacity and residues.** [Thinning](thm-simultaneous-thinning.md) → [third-capacity bound](thm-third-capacity.md) → [output counts](thm-output-capacity.md). [Two budgets for residues](thm-residue-selection.md) → [improved exponent](thm-residue-windows.md) → [diameter bounds](thm-diameter-coefficients.md).
- **Other methods.** [Disjoint inverse sets](main-inverse.md) give an equivalent avoidance target. [Cycle counts](main-cycles.md) give subcubic results for restricted alphabets.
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

Start with the [two-scale research draft](../drafts/pr-45.md#44-one-row-for-two-different-prices).
On a sequence with positive limiting cubic reset ratio, let $\alpha$
be the minimum subcubic rank density and $b_*$ the infimum at fixed
linear multiples. For $b_*<4\alpha$, the
[return comparison](../drafts/pr-45.md#46-the-comparison-needs-only-returns-to-one-image)
excludes $2\alpha$ for the intermediate density in
[PR 42, Section 39](../drafts/pr-42.md#39-the-intermediate-integer-when-a-short-rank-is-below-three).
The remaining values are $\alpha$ and $3\alpha$. In the latter
case, determine whether the [transport rule for triples](../drafts/pr-45.md#45-a-three-point-relation-on-the-same-image)
can persist under all linear continuations. The draft also leaves
$b_*\ge4\alpha$ open.

The [walk in Section 20](../drafts/pr-43.md#203-the-controlled-meeting-probability)
handles exponential growth in the balls by moving either
of two tokens. How many alternatives can it give when
the word budget grows faster than the number of states?

In the [binary tree argument](../drafts/pr-43.md#213-leaving-at-most-one-piece-by-a-single-prepend)
the same word can miss all the pieces on both sides of
a signed relation. Can one control which pieces survive?

For a test from [Section 17.4](../drafts/pr-43.md#174-a-consequence-for-the-rank-problem)
there is always a trace of size at least four. If only
three representatives survive a prepend of linear length,
all three persist under every further linear prepend.
Can one force four to persist simultaneously?

In [the disjoint union (55)](../drafts/pr-43.md#162-a-triangle-with-two-compulsory-pairs)
an excluded member of a compulsory pair forces the
other one. For a compulsory triple, excluding two members
would suffice. The two relevant neighbourhoods can have
empty intersection. Can one get a recurrence like (56)
on another family of sets?

In [Section 12](../drafts/pr-43.md#12-transporting-the-actual-inverse-sets)
of PR 43 a single law keeps maximum traces intact along
all cuts of prescribed words. Relate the short collision
of Section 11 to the probability that a trace loses one
of its input labels. A collapsing word chosen after the
trace is drawn is outside the bound in (44).

[Theorem 16](../drafts/pr-43.md#13-inserting-a-word-between-two-random-words)
compares the laws of two products conditionally on one
of the two random words. In Corollary 17, use a list of
insertions selected before sampling, then choose a member
after observing one word. Can a rank decrease be forced
without seeing the other word?
For [one binary test](../drafts/pr-43.md#14-one-binary-observation-along-all-the-cuts)
the cost adds over all cuts with no dependence on the
number of cuts. The two words used at a cut can change.

[Section 15.2](../drafts/pr-43.md#152-a-test-on-the-actual-missing-trajectories)
counts additions to a moving set that survive a terminal
word minimizing rank plus length cost. In one interval
every nearly optimal word must absorb a growing number of
protected points into old trajectories. Can this be
excluded without imposing a bound on the terminal length?

The [state space draft](../drafts/pr-43.md) gives a
test using the smallest eigenvalues of the second moment of
the displacement of a probability row. Under cubic delay
[one short experiment](../drafts/pr-43.md#5-one-experiment-that-moves-small-sets)
also produces linearly many disjoint pairs of small sets.
[Separating two sets](../drafts/pr-43.md#7-separating-two-sets-by-a-word-image)
gives a quantitative imbalance if they can each be collapsed
in linear time. The [quotient argument](../drafts/pr-43.md#75-eliminating-the-observations-from-the-conclusion)
then reduces the question to breaking an agreement property
of two word maps. Its general impossibility remains open.

Independently, in the [previous draft](../drafts/pr-42.md),
[equal-length blocks](../drafts/pr-42.md#8-restarting-the-same-image-on-equal-length-blocks)
give a counting problem without a long initial prefix. Restart
the same set of $\lfloor n^{1-\eta}\rfloor$ inputs on each block
and add all missing outputs that are both required and protected.
Cubic delay forces $n^{1+\eta-o(1)}$ or more additions on
$O(n^{1-\eta})$ blocks for some fixed $\eta>0$. Bound the
total by $n^{1+o(1)}$ on the scales of (18)–(19) to exclude this.

On any hypothetical cubic sequence a short word $v$ has a
protected point $p$. Along one longer word there must be many
cuts ending in $v$ where $p$ is absent and no segment between
selected cuts sends $p$ back to itself.
[Section 7](../drafts/pr-42.md#7-repeated-absence-of-one-point)
specifies the length and the required number of cuts. An upper
bound linear in the number of quadratic intervals for those
products would suffice. Even with linearly many unique
representatives the present estimate is quadratic in that number.
When one can insert [connecting words](../drafts/pr-42.md#44-replacing-the-reference-image-between-blocks)
under (2), (126) bounds the loss on $m$ blocks by
$O(m\log n)$ from an empty start. The stronger estimate
(128) also uses how many consecutive checks occur within
one protection interval.

For shorter images [the nonisolated vertices](../drafts/pr-42.md#14-which-vertices-have-a-partner)
are exactly those that can be removed with a short prepend.
On every image reached in $O(n^2/\log n)$ letters the
[resulting product](../drafts/pr-42.md#15-a-product-for-the-number-of-nonisolated-vertices)
forces $\Omega_\gamma(n/\log n)$ disjoint pairs mergeable
within $\gamma n^2$ letters for every fixed $\gamma>0$.
[Restricting one relation](../drafts/pr-42.md#16-keeping-only-columns-with-at-least-three-entries)
gives as many disjoint triples. Each triple maps to the
prescribed protected point under a single word. These words
can differ between triples.
[Charging the rank loss](../drafts/pr-42.md#18-charging-the-loss-before-a-triple-packing)
gives a linear packing through any fixed multiple of $n$
letters and after further subquadratic words losing $o(n)$
points. The proof uses the two-representative argument of Su.
On a linear image, [the stronger packing](../drafts/pr-42.md#19-preserving-the-three-inputs-under-two-other-words)
keeps each triple injective under two further words of
linear length prescribed in advance.

In the reverse direction, [a single compulsory pair](../drafts/pr-42.md#25-a-pair-and-a-set-of-persistent-points-on-different-images)
restricts the number of points persisting under prepends
on another image. The [omission time comparison](../drafts/pr-42.md#26-comparing-omission-times-for-triples)
applies to the first remaining case of a linear supply
of compulsory triples.
For a full word image $Y=Qd$ the
[transversal argument](../drafts/pr-42.md#28-a-complete-bipartite-graph-and-a-transversal)
gives an explicit upper bound on maximum degree from a
compulsory pair on $Qq$. It costs one return to $Y$ with
an intervening word of length at most $\max(n,|q|)$.
At lengths $|d|+|q|=o(n^2/\log n)$ the upper bound is at
most 100 times the worst rank loss on these returns.
By [reducing the largest degree with prepends](../drafts/pr-42.md#29-controlling-the-largest-degree-by-prepending)
one can use the loss in a single neighbourhood at a time.
In particular, with a positive density of unique representatives
on a subquadratic image, [every fixed-price fibre](../drafts/pr-42.md#30-a-compulsory-pair-gives-a-shorter-isolation-time)
has at least three representatives on each image through
$n\exp(c\sqrt{\log n})$ letters.
The [two-word version](../drafts/pr-42.md#33-two-different-coalescing-words-on-the-longer-interval)
keeps three representatives distinct under both of two
prescribed words of this length. Without the density
hypothesis, [probability transport](../drafts/pr-42.md#36-transporting-a-set-of-points-with-high-probability)
gives a rank lower bound $2R+\Omega(n/\log n)$ through the
same length, where $R$ is the finite fixed-price rank.
When isolation is possible in $o(n^2/\log n)$ letters for
a fixed positive quadratic horizon, [lifting cliques](../drafts/pr-42.md#38-a-rank-bound-across-several-quadratic-intervals)
gives a rank bound $2R-o(n)$ for longer words satisfying
the edge condition (105). The words in (109) may traverse
any fixed number of these quadratic intervals.
With a linear number of persistent points and a compulsory
pair, [a common neighbour after a merger](../drafts/pr-42.md#40-a-merger-creates-a-triangle-of-persistent-points)
gives the separation bound (113) on the persistence scale.
For $D=|q|+\max_i|h_i|+n\Delta=o(n^2/\log n)$,
[switching between two words](../drafts/pr-42.md#42-three-representatives-for-two-prescribed-maps)
gives three representatives of almost every shifted
fixed-price fibre on $Qq$. They stay distinct under each
of $h_1,h_2$. The shift may have arbitrary subcubic length.

[The nested matching argument](../drafts/pr-42.md#47-sparse-merger-graphs-on-nested-images)
works at arbitrary diameter. If a linear set is independent
through $H$ and $n\le a=o(H)$, any prescribed word of
length at most $a$ can be extended on the left to $d$
such that $Qd$ has maximum merger degree at most
$n\exp(-c\sqrt{\log(H/a)})$ through a time $T$ with
$a+|d|\le T(a/H)^\delta$ and $4T\le H$. This selects
the time $T$. For $H=\Omega(n^2)$ a [second choice of
intervals](../drafts/pr-42.md#48-comparing-the-number-of-pairs-with-the-selected-time)
makes the number of fast pairs $o(T)$. This forces
long excursions even for a growing number of images.
The cost outside those images remains open.
On a hypothetical cubic sequence the [polynomial
version](../drafts/pr-42.md#49-a-common-exceptional-set-for-all-cuts-and-all-neighbours)
also preserves entire neighbour lists through all cuts
of an extension, with one exceptional set. Separately,
[the entropy estimate](../drafts/pr-42.md#50-a-fractional-matching-that-survives-lists-of-words)
gives $\Omega(n/\log n)$ disjoint triples that work
at every cut on any prescribed list of extensions of
total length at most $c n^2/(\log n)^2$. The initial
image and fractional matching precede the list, and
the integral packing can depend on it.

The [simultaneous isolation count](../drafts/pr-42.md#51-simultaneous-isolation-needs-constraints-of-growing-size)
uses the finite budget condition (150). For the general
cubic sequence the [bound on changes of weights](../drafts/pr-42.md#52-one-row-for-all-short-words-and-all-changes-of-weights)
gives a single independent set $S$ whose translates
[admit matchings](../drafts/pr-42.md#53-a-matching-into-every-short-translate)
with at most $o(|w|/n)$ unmatched points, uniformly
through a small fixed quadratic budget. In particular
this bounds the number of isolated points of $Qw$
missed by $Sw$. The error can still exceed one at the
selector length in (32).
For real weights the [fractional partition](../drafts/pr-42.md#54-a-fractional-partition-controlling-all-short-words)
controls the sum of positive deficits at the same price.
One partition works for every short word. The estimate
allows excess on the later cliques.

The [inverse moment estimate](../drafts/pr-42.md#55-one-inverse-moment-on-an-actual-image)
gives a linear image at a small quadratic cost meeting
each short merger clique in $O(\log n)$ points. This
bound holds for all short preimages of those cliques
on the same image.

For a row of mass at least $R$, the [linear program at the
rank price](../drafts/pr-42.md#56-charging-the-excess-over-one-at-the-fixed-rank-price)
charges only $O(|w|/n^2)$ for **all** output excesses
over one after $w$. The expected sum of deficits on
selected fibres has the same bound for a common law.
The words defining those fibres can be longer than
the protection interval in (32).
The [integral version](../drafts/pr-42.md#57-a-law-on-sets-and-a-law-on-terminal-words)
compares additions and deletions after shifting a random
initial set. In (185) the bound for missed isolated points
depends on the probability of exceeding that interval.
For a subcubic $v$ with $|Qv|\le(2-\epsilon)R$, the
[integer count estimate](../drafts/pr-42.md#58-simultaneous-integer-readings-at-a-rank-below-twice-the-reference)
gives $\Omega(n)$ prescribed outputs of $v$ with expected
total absolute error $O(|wv|/n^2)$ about one under $wv$.
Equation (190) bounds the probability carried by any
fixed affine space over any field.
With [two nested sets](../drafts/pr-42.md#59-two-nested-sets-with-a-common-set-of-exceptional-inputs)
the exceptional inputs can be kept fixed across a list.
The [weighted pair estimate](../drafts/pr-42.md#60-complementary-readings-with-many-possible-partners)
limits the number of signatures when many different
partners are possible. The list is prescribed before
sampling the sets.

The draft on [one law for a tuple](../drafts/pr-41.md#one-law-for-many-prescribed-inputs)
uses weights on reachable tuples with a unit bound on each
product of short fibres. Under cubic delay, any list of
$o(n/\log n)$ initial states admits a common law of subquadratic
length with each marginal of order $1/n$ on every fibre through
$O(n)$. A joint test can also be imposed if one word realizes
all its coordinates.

Under cubic delay the draft on [dispersing visits](../drafts/pr-41.md#dispersing-visits-and-reducing-the-distance-to-integer-rows)
gives a law directing one input to a specified output outside
a bounded forbidden set. Every input has polynomially small
risk of hitting the set. The same argument gives a lower
bound on the total distance to integers for approximately
constant readings, even for signed rows.

The draft on [counting near-transversals](../drafts/pr-41.md#counting-sets-that-pass-the-same-partition-tests)
uses linear equations from multiple suffixes. With a small
power bound on the price cost, a common list of $\exp(o(n))$
sets describes all independent sets passing the tests up to
short mergers. It remains to use the list to bound rank loss.

The draft on [repeated visits](../drafts/pr-41.md#repeated-visits-to-one-point-while-fixing-another)
uses returns fixing one state to place disjoint required sets
in the fast neighbourhood of every prescribed root.
A bounded neighbourhood at a short image instead gives an
isolated output on another image with a constant factor in cost.
[Deleting candidates](../drafts/pr-42.md#9-counting-neighbours-by-deleting-candidates)
gives degree $h$ with a factor $(6h)^k$ from a required
$k$-set, using (23). The same bound holds for
[disjoint required sets](../drafts/pr-42.md#11-linear-cost-for-disjoint-sets)
by moving the root at the cuts. For repeated returns to one
specified state on the same word, the
[routing argument](../drafts/pr-42.md#10-disjoint-inverse-sets-on-a-single-word)
gives a factor $(4h^2)^k$.

The draft on [joint hits](../drafts/pr-41.md#hitting-several-required-sets-with-one-image)
uses a law chosen before the targets. Given a linear supply
of unique representatives after a subquadratic word, the loss
of persistent outputs along any word $t$ is $O(|t|/n^2)$.
[Charging at the time of insertion](../drafts/pr-42.md#3-charging-at-the-time-of-insertion)
now bounds losses across $K$ quadratic intervals by $O(K^2)$
for protected insertions starting from no labels.

The draft on [successive protected visits](../drafts/pr-41.md#renewing-protection-at-successive-cuts)
keeps the old image and records the last time each extra
label visited a protected point. It gives a necessary rank
gap of order $n/\log\log n$ through $c n^2/\log\log n$.
[Varying the weight](../drafts/pr-42.md#5-varying-the-weight-of-a-missed-visit)
gives a gap of at least $n/(\log n)^{o(1)}$ from the finite
fixed-price rank through every subquadratic time. This still
allows equality of the limiting densities.

The draft on [clique weights at quadratic length](../drafts/pr-41.md#transporting-clique-weights-through-quadratic-time)
uses periodic returns to a sparse image. It transports clique
constraints through each fixed number of quadratic intervals at
a loss of $o(n)$ total mass. A bound uniform over longer products
would be useful for comparison with the fixed-price image.

Two further draft arguments on [required pairs](../drafts/pr-41.md#required-pairs-after-a-common-suffix)
and [vertex weights](../drafts/pr-41.md#multiplying-vertex-weights-along-one-word)
give a comparison at linear length and a large matching on
subquadratic images under cubic delay. The individual merger
words of that matching can be different.

The [current handoff](../HANDOFF.md) gives the precise logarithmic
gap in the [new rank comparison](../drafts/pr-41.md#first-passage-below-twice-the-limiting-rank).
The [marked tuple construction](../drafts/pr-41.md#kernels-on-marked-tuples)
is a separate draft route through word ranks and invariant subspaces.

First examine [the three-output case](note-orbit-gap.md) or combine [both orders of extension](note-extension-orders.md) for arbitrary diameter. Independently try to control the onset time in [Q-FAST-ONSET](goal-fast-onset.md) or obtain the low-corank edge supply in [T-RELAXED-TRANSIT](thm-relaxed-transit.md) from structural information. Distinguish the corank needed to move one state from the maximum corank of all short words.
