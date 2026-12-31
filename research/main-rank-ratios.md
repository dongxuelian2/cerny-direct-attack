# Rank densities, integer ratios and selector lengths

[All topics](../main.md)

## Target

For strongly connected synchronizing sequences with positive cubic delay, let $r(t)$ be the minimum rank within $t$ letters, $R(p)=\lim r(n^p)/n$, $\gamma=\lim\log_n\Delta$ for state diameter $\Delta$, and $\alpha$ the [minimum subcubic density](def-reset-scales.md). Which profiles remain possible?

## Current Result

For arbitrary state diameter a [finite product bound](lem-rank-product.md) gives [linear control after a short initial interval](thm-finite-rank-loss.md). Under cubic delay a [finite initial slope](thm-cubic-slope.md) yields [one fixed price](cor-cubic-price.md) at the full subcubic minimum density $\alpha$. The infimum $b_*$ of the limiting rank densities at fixed multiples of $n$ satisfies [$b_*>\alpha$](cor-separated-densities.md).

[Integer ratios](thm-integer-ratios.md) and [signed rank loss](thm-rank-loss.md) constrain every constant rank interval $(a,b)$ above $1+\gamma$. The rank loss from $n^p$ to $2n^p$ inside it is at most $n^{1+p-b+o(1)}$. This also gives [a mass error linear in word length](thm-linear-discrepancy.md) around the appropriate finite-rank level.

Under cubic delay the initial ratio is at least eight for $\gamma<1/10$. For strongly connected sequences the following [coefficient bounds](thm-diameter-coefficients.md) hold with a strict upper bound on $\limsup\log_n\Delta$.

| Diameter exponent below | Upper bound on $\limsup\operatorname{rt}/n^3$ |
|---|---|
| $1/10$ | $7/128$ |
| $2/5$ | $5/72$ |
| $1/2$ | $2/25$ |

## Proof Routes

- **Draft comparison.** [Theorem 32 of PR 47](../drafts/pr-47.md#25-a-comparison-of-minimum-ranks-at-two-finite-scales) gives $r(s)\ge 2r(K)-o(n)$ for $K^3/(n^7(n+s)\log n)\to\infty$, $s\le n^2$, $K\le n^3$. [Corollary 33](../drafts/pr-47.md#254-a-bound-for-the-fixed-price) gives $R(p)=\alpha$ for $8/3<p<3$ under cubic delay with $b_*<4\alpha$.
- **Finite comparisons.** [Rank product](lem-rank-product.md), [capacity product](lem-capacity-product.md) and [integer intersections](lem-rank-intersections.md) use the two orders of composition. [Finite rank loss](thm-finite-rank-loss.md) gives the same power estimate as the signed argument and a [quadratic obstruction](thm-quadratic-rank-gap.md). See [finite checks](calc-rank-product.md).
- **Cubic time.** [The slope at zero](thm-cubic-slope.md) → [fixed price](cor-cubic-price.md) → [density gap](cor-separated-densities.md). A [capacity gap](thm-capacity-gap.md) uses a single unavoidable fibre.

1. [Nearly equal fibre masses](lem-equal-fibre-mass.md) and [coupling](lem-stable-coupling.md) → [integer ratios](thm-integer-ratios.md) → [width at most one](cor-width-one.md). The [exponential derivative](thm-rank-loss.md) improves the growth estimate, then [a smoothed absolute value](thm-linear-discrepancy.md) controls individual tests.
2. [Fibre capacity](lem-fibre-capacity.md) → [simultaneous thinning](thm-simultaneous-thinning.md) and [a triple on an image](lem-triple-necessity.md) → [a factor of three](thm-third-capacity.md) → [integral capacity ratios](thm-capacity-quantization.md). [Constant capacity intervals](thm-capacity-intervals.md) also give protection independently of the chosen target.
3. [Output lifetimes](thm-output-lifetimes.md) and [three rank scales](thm-rank-window-comparison.md) → [a lower cost of two per additional output](thm-output-capacity.md) → [stronger exponents](cor-capacity-windows.md). With at most two outputs, [charging mergers to original inputs](thm-bounded-residues.md) gives [a further saving](thm-residue-windows.md) and [excludes six followed by three](thm-diameter-coefficients.md).
4. Earlier bounds use [selector length from width](thm-selector-width.md), [three hits](cor-third-hit.md), [two-group rounding](thm-two-group-rounding.md) and [four representatives](thm-fourth-hit.md).

## Obstructions

Values exactly at a discontinuity are left free. For linear diameter the uniform-image coupling reaches only exponents above two. The [three-output estimate](thm-three-residues.md) uses the word action to handle [incompatible chains](lem-half-integers.md). At four outputs, isolating a single possible partner leaves the case of two partners supplying a prescribed sum.

## Next Steps

At arbitrary diameter the draft
[change of price](../drafts/pr-42.md#31-changing-the-price-on-the-last-power-interval)
gives $R(s)\ge2A_*$ at every fixed $1\le s<2$, where
$A_*$ is the last open-interval value of $R(p)$ below three.
If the rank falls a fixed fraction of $n$ below $3\alpha n$
by $n\exp(c\sqrt{\log n})$, then $A_*=\alpha$ and
[almost every endpoint](../drafts/pr-42.md#32-counting-exceptions-on-a-fixed-quadratic-interval)
of the two-point intersections survives each prepend of a
small fixed quadratic length. The [probability argument](../drafts/pr-42.md#36-transporting-a-set-of-points-with-high-probability)
then bounds the number of disjoint triples on those
intersections. In particular the minimum rank through
$n\exp(c\sqrt{\log n})$ is at least $2R+\Omega(n/\log n)$
for the finite fixed-price rank $R$, with no restriction
on the rank density. This still permits density $2\alpha$.
Under the same short-rank hypothesis (91), [the intermediate
density](../drafts/pr-42.md#39-the-intermediate-integer-when-a-short-rank-is-below-three)
of Part 12 of PR 41 equals $2\alpha$. The two input counts
in (111) hold up to a total error of $o(n)$ for any one
subcubic word, with a common initial image.

For $\gamma<1$ the [two-map comparison](../drafts/pr-42.md#43-allowing-a-long-word-after-the-two-tests)
gives $r(n^s)\ge3R'-O(n^{1-\kappa})$ for $1\le s<2$ and
a suitable moving price with $R'/n\to A_*$. The additional
conclusion specifies a triple in almost every shifted
fibre that survives both prescribed maps.
[The weighted argument](../drafts/pr-42.md#46-three-representatives-in-a-minimum-fractional-cover)
also applies to any minimum fractional cover by short
fibres. Under a small change of capacity, (130) gives
three representatives of almost every set by weight
after removing the points of high cover load.

If $m<2\alpha$, the [new comparison for compulsory pairs](../drafts/pr-42.md#30-a-compulsory-pair-gives-a-shorter-isolation-time)
gives $r(n\exp(c\sqrt{\log n}))\ge3R$ for some absolute
$c>0$ and the finite fixed-price rank $R$. It uses the
lower bound of order $n^2/\log n$ on the cost to isolate
a point, which needs a positive density of unique
representatives on a subquadratic image.

For a calibrated nonnegative row with $h$ exceptions, the
[new three-output argument](../drafts/pr-42.md#22-three-outputs-with-an-arbitrary-common-reading)
gives four mutually separated positions on $Qu\cap F$
when $h^{1+\zeta}(n+|v|)+|u|+d=o(B)$, for any fixed
$\zeta>0$. Here $d$ is their separation time. The common
reading need only stay bounded and bounded away from zero.
At four outputs [the same preparation](../drafts/pr-42.md#23-keeping-two-of-the-three-other-parts)
gives cost $O_\zeta(h^{5/3+\zeta}(n+|v|))$ with two
actual coalescing words. The [resulting power comparison](../drafts/pr-42.md#24-successive-output-losses-on-power-intervals)
uses the additional-output inequality of PR 41. In (66)
the multiplier of $1+s-r$ is at most $5/2$ through ratio
eleven and $25/6$ through fourteen.

The [tuple law](../drafts/pr-41.md#one-law-for-many-prescribed-inputs)
bounds every prescribed input marginal on every short fibre
under one law. When the normalized fibre capacity is constant
across two power scales, (6) gives the same limiting mass per
state in aggregate on subsets of isolated outputs on the earlier
scale. The test length in (1) still limits the number of inputs.

The draft on [total rounding error](../drafts/pr-41.md#dispersing-visits-and-reducing-the-distance-to-integer-rows)
uses the quantitative fibre lemma to give a single mass row
whose short shifts stay at least a power of $n$ from integer
rows in total distance. The estimate holds over a range of real
multipliers with a corresponding time budget.

The draft on [counting near-transversals](../drafts/pr-41.md#counting-sets-that-pass-the-same-partition-tests)
gives a bound of $\exp(o(n))$ on their number on any one
independent carrier. It assumes a small power bound on the
cost of the reference, as holds in particular if $m<2\alpha$.

The draft on [repeated visits](../drafts/pr-41.md#repeated-visits-to-one-point-while-fixing-another)
gives a consequence of $m<2\alpha$ under cubic delay. At any
fixed positive quadratic merger horizon, the minimum number
of neighbours of a state in an image of length $o(n^2/\log n)$
tends to infinity. The root need not be in the image.
Under the same hypothesis and for $s\le n^{2-\gamma}$,
$\gamma>0$ fixed, [candidate deletion](../drafts/pr-42.md#9-counting-neighbours-by-deleting-candidates)
improves the lower bound to order $(n^2/(s+n))^{1/k}$
for images of length through $s$. Here $k$ bounds the smallest
fibre size of the fixed-price word. For a common distribution
of large independent subsets the exponent in expectation
is $1/(2^k-1)$.

The draft on [joint hits](../drafts/pr-41.md#hitting-several-required-sets-with-one-image)
assumes a linear supply of unique representatives after a
subquadratic word. With a prefix law of length $O(n^2\log(2m))$
it bounds expected misses on any $m$ bounded fibres of the
fixed-price word after a further word $w$ by
$O(\log(2m)+|w|/n^2)$. The family and $w$ must be fixed
independently of the sample.

The draft on [successive protected visits](../drafts/pr-41.md#renewing-protection-at-successive-cuts)
gives $s+\Delta d=\Omega(n^2/\log\log n)$ for words of length
$s$ with a linear number of singleton intersections, where
$d$ counts the nonsingleton intersections with the fixed-price
fibres. In particular if $\Delta=o(n/\log\log n)$ then ranks
through $o(n^2/\log\log n)$ have lower limiting density at
least $2\alpha$.

The [draft comparison at quadratic length](../drafts/pr-41.md#transporting-clique-weights-through-quadratic-time)
gives a finite set of limiting values for the clique program
under positive cubic delay at arbitrary state diameter. It uses
a rank defined by repeated returns to a sparse image. The
[capacity ratios](thm-capacity-quantization.md) above concern
actual fibres and a different range of lengths.

The [common suffix argument](../drafts/pr-41.md#required-pairs-after-a-common-suffix)
proposes $b_*\ge3\alpha$ for every state diameter. The separate
[matching argument](../drafts/pr-41.md#multiplying-vertex-weights-along-one-word)
proposes a gap of $n^{1-o(1)}$ between every subquadratic rank
and the finite fixed-price rank. The [new draft](../drafts/pr-42.md#5-varying-the-weight-of-a-missed-visit)
raises the lower bound to $n/(\log n)^{o(1)}$. Under a linear
supply of unique representatives it also compares [matching size
and rank surplus](../drafts/pr-42.md#6-from-the-rank-gap-to-disjoint-pairs).
The lower bound still permits equality of the two limiting densities.
Without the representative hypothesis the [vertex comparison](../drafts/pr-42.md#14-which-vertices-have-a-partner)
gives a matching of size $\Omega(n/\log n)$ on each image through
$O(n^2/\log n)$ at any fixed positive quadratic merger budget.
The [triple packing](../drafts/pr-42.md#17-triple-packings-for-each-prescribed-target)
also applies to each of a linear number of prescribed inverse
targets under a common mass bound. It allows different words
for the different triples.
At linear starting lengths [the comparison with fibre capacity](../drafts/pr-42.md#18-charging-the-loss-before-a-triple-packing)
gives $b_*\ge3\lim_{t\downarrow0}\limsup_n C(\lfloor tn^2\rfloor)/n$
when $\Delta=o(n)$. Its general-diameter form (52) retains
the geometric factor for the available number of routes.

The draft [comparison of two images](../drafts/pr-41.md#comparing-two-images-by-cancelling-their-common-points)
uses a short common continuation, then tests only the symmetric
difference of two images of the reference set. With a small power
of $n$ in rank surplus it improves the cost of using two copies
of the initial word to using just one.

The [draft on compulsory pairs](../drafts/pr-41.md#compulsory-pairs-and-rank-intervals)
proposes an exclusion of eight followed by four. For arbitrary diameter
see the [first passage estimate](../drafts/pr-41.md#first-passage-below-twice-the-limiting-rank)
and the [current handoff](../HANDOFF.md). The tasks below record the
baseline before review of that draft.

For arbitrary diameter seek [a uniform comparison](note-uniform-partitions.md) below quadratic length. For subpolynomial diameter study [eight followed by four](note-orbit-gap.md) and the joint action on the two remaining outputs.
