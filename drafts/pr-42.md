# Question and scope

How many labels introduced at different cuts of a word can
merge later? This draft continues the [subcubic route](../research/main-subcubic.md)
and [PR 41](pr-41.md). The arguments await review. The uniform
bound $R_n=o(n^3)$ remains open.

Use complete strongly connected synchronizing automata, right
actions and original letter lengths. Work on an extracted sequence
with positive limiting cubic reset ratio. Write $Q$ for the $n$
states, $\Delta$ for the state diameter, $r(t)$ for the minimum
rank through $\lfloor t\rfloor$ letters and $\alpha>0$ for the
[minimum subcubic density](../research/def-reset-scales.md).
Constants can depend on the sequence and fixed parameters.

## Derivations and tentative claims

Take the [fixed price](../research/cor-cubic-price.md) $P$ sufficiently
large as in [Part 1, Section 2](pr-41.md#first-passage-below-twice-the-limiting-rank).
Let $u$ minimize $|Qu|+P|u|/n^2$ and write
$$
 Z=Qu,\qquad R=|Z|,\qquad e=P|u|/n^2,\qquad H=\lceil n^2/P\rceil-1.
$$
Thus $R/n\to\alpha$ and $e=o(n)$. Let $d(a)$ count the fibres
of $u$ meeting $Qa$ at least twice. Write $C(a)$ for the points
of $Qa$ that are the unique representatives of their fibres.
Put $L=\log\log n$.

1. **Rank at a short time.** For some $c_0,c_1,c_2>0$ and
   every $a$ with $s=|a|\le c_0n^2$,
   $$
     |Qa|-R\ \ge\ d(a)\ \ge\
     c_1\min\{n,n^2/(\Delta L)\}\exp(-c_2sL/n^2).                  \tag{1}
   $$
   In particular for every $\varepsilon>0$ some $c_\varepsilon>0$
   gives $r(c_\varepsilon n^2)-R>n/(\log n)^\varepsilon$ eventually.
   For every $s=o(n^2)$ the gap is at least $n/(\log n)^{o(1)}$.
   The comparison uses the **finite** rank $R$. No restriction
   on the diameter is needed.

2. **Mergers across cuts.** For this claim and the next two assume
   $$
               |C(a)|\ge\sigma n,\qquad |a|=o(n^2)                \tag{2}
   $$
   for fixed $\sigma>0$ and some sequence of words $a$.
   For example, $m<2\alpha$ in [D-RESET-SCALES](../research/def-reset-scales.md)
   implies (2). Fix $\beta>0$. Call $p\in Qv$ *protected*
   if no continuation through $B=\lfloor\beta n^2\rfloor$
   merges it with any other point of $Qv$.

   Follow a word $w$ starting with no labels. At any cut whose
   prefix ends in such a $v$, one may insert a label at $p$ if
   no current label is there. Several different points may be
   used. Move all labels under each letter and count a merger
   of $j$ positions as loss $j-1$. Keep one position after the
   merger. Let $N$ be the number of insertions, $S$ the final
   occupied set and $K=1+|w|/n^2$. For **every** further word $t$,
   $$
              N-|St|=O_{\sigma,\beta}(K^2+|t|/n^2).               \tag{3}
   $$
   One law on initial words covers all but $O(K^2)$ insertions
   with individual probability at least $3/4$. Among those with
   high coverage the loss is $O(K+|t|/n^2)$. Neither estimate
   charges the number of cuts.

3. **Rank loss on a longer interval.** Let $p$ be protected on
   $Qv$, $|Qv|\ge2$, and set $\ell=n+|v|=o(n^2)$ and
   $h=n^2/\ell$. For all integers $b,j\ge0$,
   $$
     r(b)-r(b+j\ell)\ \ge\
         j-O_{\sigma,\beta}\big((1+j/h)(1+b/n^2+j/h)\big).         \tag{4}
   $$
   Thus for small fixed $c>0$, $j=\lfloor ch^2\rfloor$ and
   $b\le chn^2$ the drop is at least $j/2$. This interval
   can extend through a growing number of quadratic budgets.

4. **Matchings.** Write $\nu_\gamma(X)$ for the maximum number
   of disjoint pairs in $X$ each mergeable within
   $\lfloor\gamma n^2\rfloor$ letters. Under (2), for every
   fixed $0<\gamma<1/P$ some $c_\gamma>0$ gives
   $$
       \nu_\gamma(Qv)=\Theta_{\sigma,\gamma}(|Qv|-R)
                                \qquad(|v|\le c_\gamma n^2).       \tag{5}
   $$
   The lower bound persists for larger $\gamma$ by monotonicity.
   The witness to (2) may be unrelated to $v$. Different edges
   may have different merger words.

There is also a [single-point formulation](#7-repeated-absence-of-one-point)
without (2). Cubic delay forces a word of length $O((1+e)n^2)$
with $\Omega(h(1+e))$ selected absences of the same protected
point. No intervening segment between two selected cuts returns
that point to itself. Here $h=n^2/(n+|v|)\to\infty$. Under
(2) we get an upper bound of order $(1+e)^2$ for this count.

The [block reduction](#8-restarting-the-same-image-on-equal-length-blocks)
also works without (2). Start with $Q$ and after each block
add every missing output from a fixed reference set that is
both required and protected on that block. For some fixed
$\eta>0$ cubic delay forces at least $n^{1+\eta-o(1)}$
additions in $O(n^{1-\eta})$ blocks of length
$\lfloor n^{2-\eta}\rfloor$, using just
$\lfloor n^{1-\eta}\rfloor$ reference points.

[Section 9](#9-counting-neighbours-by-deleting-candidates) gives
a finite alternative to the disjoint-set construction in
[Part 15](pr-41.md#repeated-visits-to-one-point-while-fixing-another).
For degree alone the cost per candidate is linear in $n+|v|$.
The argument needs no separation at the selected output.
[Section 11](#11-linear-cost-for-disjoint-sets) attains the
same order of cost for disjoint required sets by allowing
the root to move inside the prescribed neighbourhood.

[Sections 13–15](#13-a-law-for-one-required-fibre) return to
arbitrary cubic delay. On a short image, the **set of vertices**
having a partner already stabilizes at subquadratic length.
It stays the same up to a fixed positive quadratic length.
Its cardinality is comparable to maximum matching size at
any sufficiently small fixed quadratic scale. In particular
for every fixed $\gamma>0$ we obtain
$$
   \nu_\gamma(Qa)=\Omega_\gamma(n/\log n)
                   \qquad (|a|=O(n^2/\log n))
$$
without (2). The partner of an individual vertex can change
when the merger budget changes.

[Section 16](#16-keeping-only-columns-with-at-least-three-entries)
gives the same lower bound for **disjoint triples**. Each
triple maps to the *same prescribed point* $p$ under its
own word ending in $v$. All three points must merge under
that one word. The proof follows a fixed inconsistent family
of tests through nested images.

[Section 18](#18-charging-the-loss-before-a-triple-packing)
removes the logarithmic loss on linear images and whenever
an initial continuation loses $o(n)$ points from a linear
image. For sublinear diameter it also gives $b_*\ge3C_0$,
where $C_0$ is the limiting fibre capacity density as the
positive quadratic time tends to zero.

[Section 20](#20-testing-two-fibres-through-one-protected-point)
uses just one protected point for a selection problem with
two possible companion outputs. The two coalescing words
can differ. Neither has to supply a protected output.

[Sections 21–22](#21-separating-several-candidates-in-one-round)
give a tradeoff for three outputs. At error $o(1)$ and
any fixed $\zeta>0$ the length cost for $h$ exceptions
is $O_\zeta(h^{1+\zeta}(2n+|v|))$. At sufficiently small
inverse logarithmic error the factor is $O(h\log(2h))$.
The common reading may be nonintegral.
[Section 23](#23-keeping-two-of-the-three-other-parts) uses
the same preparation at four outputs and then applies
Section 20, giving a length factor $O_\zeta(h^{5/3+\zeta})$.
[Section 24](#24-successive-output-losses-on-power-intervals)
applies the two estimates in the rank profile argument.

[Section 25](#25-a-pair-and-a-set-of-persistent-points-on-different-images)
returns to arbitrary diameter. A linear number of persistent
points can rule out even one compulsory pair on a different
image. The three suffixes used for the pair, the large set
and an individual mark can have different lengths.
[Section 27](#27-allowing-losses-on-the-larger-set) allows
the larger set to lose a small fraction of a neighbourhood
at each prepend. When the set is a minimum-rank image,
the loss is bounded by a difference of two ranks.
[Section 28](#28-a-complete-bipartite-graph-and-a-transversal)
uses that whole image. It removes the three persistent
vertices from the hypotheses by constructing a partition
that violates the incidence lemma.
[Sections 29–30](#29-controlling-the-largest-degree-by-prepending)
replace control of the full rank loss by control of losses
inside neighbourhoods. Under (2) they exclude even one
compulsory pair on every image through
$n\exp(c\sqrt{\log n})$ for some fixed $c>0$.
[Sections 31–32](#31-changing-the-price-on-the-last-power-interval)
give an alternative without (2). A rank density below
$3\alpha$ in this range forces the last power interval
to have density $\alpha$. In this case all but
$O(n\exp(-c'\sqrt{\log n}))$ members of the two-point
intersections persist under any one prepend through a
fixed quadratic budget. The exceptions can depend on
the prepend.
[Section 33](#33-two-different-coalescing-words-on-the-longer-interval)
allows two different short coalescing words in the compulsory
pair argument. [Sections 34–36](#34-increasing-the-probability-along-a-triple)
combine (92) with disjoint triples. Without (2) the result is
$$
       r(n\exp(c\sqrt{\log n}))\ge 2R+\Omega(n/\log n)
$$
for an absolute $c>0$ on the extracted sequence. Here $R$ is the
finite rank of the fixed-price word. The [probability estimate](#36-transporting-a-set-of-points-with-high-probability)
also controls disjoint triples within certain proper subsets
of an image, allowing a different word for each triple.
[Sections 37–39](#37-lifting-whole-sets-through-a-long-word)
use the common final outputs of a word to bound all lifts
of each remaining clique. If (107) holds, this gives a rank
lower bound of $2R-o(n)$ across any fixed number of quadratic
intervals with the intervening words of Section 39. Under
(91) the intermediate density of Part 12 is exactly $2\alpha$.
[Section 40](#40-a-merger-creates-a-triangle-of-persistent-points)
compares individual persistence and merger times. With one
compulsory pair and a linear number of points present after
every prepend through $T$, (112)–(113) give separation on
the same scale $T$.
[Sections 41–43](#41-two-alternatives-on-different-word-images)
allow the mate of a point to lie on a different word image.
When (121) holds, all but $o(n)$ shifted fixed-price fibres
contain three representatives kept distinct by both of two
prescribed short words. Only one logarithm is needed in the
length bound. The weighted version (118) allows a fractional
packing and any row with the unit bounds on short fibres.
For diameter of exponent below one
there is a power estimate at the price of Section 31.
[Sections 44–45](#44-replacing-the-reference-image-between-blocks)
give a variant of (3) when connecting words can be chosen
between blocks. Under (2) the loss over $m$ blocks can be
kept to $O(m\log(2+M))$, where $M$ bounds the number of
occupied positions. For short rounds the extra factor in
(128) counts consecutive failures to regain protection.
[Section 46](#46-three-representatives-in-a-minimum-fractional-cover)
applies the weighted comparison to every optimal dual cover
when the change of capacity is small. It permits a common
shift and discards points of high load before counting.
[Section 47](#47-sparse-merger-graphs-on-nested-images)
uses only a linear independent set. Among sufficiently
separated intervals all but a bounded number admit nested
images of small maximum merger degree. Equation (138)
gives a quantitative version with an arbitrary prescribed
suffix, independent of the diameter.
[Section 48](#48-comparing-the-number-of-pairs-with-the-selected-time)
selects the intervals backwards to make the number of
fast pairs negligible relative to the selected time.
This forces long gaps between visits to any prescribed
list of a growing number of images.
[Section 49](#49-a-common-exceptional-set-for-all-cuts-and-all-neighbours)
obtains a polynomial list size on a cubic sequence.
After a common deletion for all cuts of a word, each
surviving point retains its whole neighbour list and
the span of the original inverse sets containing it.
[Section 50](#50-a-fractional-matching-that-survives-lists-of-words)
uses entropy to keep disjoint triples on a list of
extensions with a bound on the total length. The list
may be chosen after the fractional matching.
[Section 51](#51-simultaneous-isolation-needs-constraints-of-growing-size)
counts which points can be isolated by the same prepend
under the finite budget condition (150).
[Sections 52–53](#52-one-row-for-all-short-words-and-all-changes-of-weights)
give one independent set $S$ on a cubic sequence.
Every word $w$ through a fixed small quadratic budget
leaves at most $o(|w|/n)$ isolated points of $Qw$ outside
$Sw$, uniformly. Equation (155) matches arbitrary
independent sets into the same translates.
[Section 54](#54-a-fractional-partition-controlling-all-short-words)
gives a real row admissible at $M$ and a fractional
partition of $Q$ by cliques at $4M$. The same partition
bounds the total positive deficit under every short word
by $o(|w|/n)$.
[Section 55](#55-one-inverse-moment-on-an-actual-image)
improves (AA4) to $O(\log n)$ by reweighting each
trajectory at every cut. Equation (167) keeps track
of multiplicities through arbitrary further words.
[Section 56](#56-charging-the-excess-over-one-at-the-fixed-rank-price)
gives a single row of mass at least $R$ with the sum
of all output excesses above one bounded by $O(|w|/n^2)$.
The same price controls positive deficits for a common
law of selected fibres, with no quadratic cutoff on
the words defining them.
[Section 57](#57-a-law-on-sets-and-a-law-on-terminal-words)
uses integral sets in each sample. The identity (180)
charges both rank drops and the best change of the
current set. The change may depend on the set.
[Section 58](#58-simultaneous-integer-readings-at-a-rank-below-twice-the-reference)
gives a linear list of specified outputs when
$|Qv|\le(2-\epsilon)R$ and $|v|=o(n^3)$. The expected
sum of absolute integer errors about one is
$O(|wv|/n^2)$ for every prefix $w$. Equation (190)
bounds concentration on affine subspaces over any field.
[Sections 59–60](#59-two-nested-sets-with-a-common-set-of-exceptional-inputs)
separate missing and repeated hits using two nested sets.
Their difference gives a common set of exceptional inputs.
The pointwise bounds in (197) control simultaneous
readings even if the total weight of pairs at one point
is spread over many partners.

## Proof in progress

### 1. A comparison valid after a long prefix

The three comparisons with $uw,wu,uwu$ give
$$
 \begin{aligned}
   R-|Zw|&\le P|w|/n^2,\\
   R-|Qwu|&\le P|w|/n^2,\\
   R-|Zwu|&\le e+P|w|/n^2.                                        \tag{6}
 \end{aligned}
$$
Every fibre is met by $Qw$ through $H$, and $Z$ is independent
through $H$. Put $C=C(a)$. For arbitrary words $a,x$,
$$
 |C\setminus Qxa|\le P|xa|/n^2,\qquad
 |C\setminus Zxa|\le e+P|xa|/n^2.                                 \tag{7}
$$
Each missed point here misses its entire fibre in $Qa$.

We use [suffix domination](../research/lem-suffix-domination.md).
For nonempty $A,D$ there are random words $g$ and suffixes $f$,
both of length at most $T\Delta$, for which
$$
       \mathbb E\,\mathbf1_A M_g
       \ \ge\ \frac{|A|d_T}{|D|}\mathbb E\,\mathbf1_D M_f,
       \qquad d_T=1-(1-1/n)^T.                                    \tag{8}
$$
Here $M_g$ is the transition matrix. The geometric construction
works also for $T>n$ by continuing the removals of unused mass.
Only the estimate $d_T\ge T/(2n)$ requires $T\le n$.

For the rest of Sections 1–4 assume (2). Fix $\tau>0$.
For every nonempty $W\subseteq Q$ one can take
$|ga|\le\lfloor\tau n^2\rfloor$ sending at least $\kappa |W|$
inputs of $W$ into $C$, for some $\kappa>0$ depending only on
$\tau,\sigma,P$. Choose $T=\lfloor\min(\tau/4,1/4)n\rfloor$
and $A=W,D=Z$ in (8). Append $a$ and test $C$. By (7) at
least $\sigma n/2$ distinct points of $C$ are present on the
right for every suffix. This proves the claim in expectation
and then for one $g$.

Suppose $D_0\subseteq Q$ and each point of $D_0$ stays separate
from every other point of $Qb\cup D_0$ through
$\lfloor\tau n^2\rfloor$. Some of $D_0$ may lie outside $Qb$.
For every word $z$,
$$
             |D_0\setminus Qzb|\le A_0(1+|zb|/n^2).                \tag{9}
$$
Apply the preceding comparison to $W=D_0\setminus Qzb$ if
nonempty. The selected inputs have distinct outputs in $C$
and none belongs to $Qzbga$, since $Qzb\subseteq Qb$ and
each selected input is protected on $Qb\cup D_0$. Apply (7) to $zbga$.
This proves (9) with no term for $e$ and with unrestricted
prefix length.

### 2. One law for all the cuts

The following version of [Part 14, Section 4](pr-41.md#hitting-several-required-sets-with-one-image)
uses a fixed number of steps. There is one law on $f$ of length
$O(n^2)$, chosen before $b,D_0$, such that
$$
  \#\{y\in D_0:\Pr(y\in Zfb)<3/4\}=O(1+|b|/n^2).                  \tag{10}
$$
It suffices here that $D_0\subseteq Q$ satisfy (9) for every
$z$, with a common $A_0$. We include the proof to account for
the additive constant in (9).

Put $f_0=a$ and take a fixed number $l$ of steps. Keep
$|f_i|\le(2i+1)n^2$ ending in $a$. At step $i<l$ let $G_i$
consist of those $x\in C$ with $\Pr(x\notin Z f_i)\le\eta$,
where $\eta=1/32$. By (7) and $e=o(n)$, $|G_i|\ge\sigma n/2$
for large $n$. Use (8) with $A=G_i,D=Q,T=n$ and set
$f_{i+1}=f_i g a$, with $g$ independent of $f_i$. The set
$G_i$ depends only on the law.

Write $\pi_y=\Pr(y\in G_i g a b)$ and $c=\sigma/4$. Then
$$
       \sum_{y\in D_0}[c-\pi_y]_+=O_l(1+|b|/n^2).                  \tag{11}
$$
Indeed the expected input count at $y$ is at least
$c\Pr(y\in Q f' a b)$ by (8), where $f'$ is the random
suffix of $g$. Use (9) with $z=f'a$. To replace counts by
hit probabilities one pays at most $|G_i|-|G_i g a b|$ in
total for each $g$. This last quantity is $O_l(1+|b|/n^2)$.
In each fibre on $G_i$ pair one point with all the others.
Both endpoints of each pair belong to $Z f_i$ with probability
at least $1-2\eta$. The covered pairs cost at most
$R-|Z f_i g a b|$ in each realization, bounded by (6).
This proves (11).

Put $p_i(b,y)=\Pr(y\notin Z f_i b)$ and
$q_i=\eta+(1-c)^i$. If $y\in G_i g a b$, choose one supplier
in $G_i$ for this fixed $g$. Then $p_i(gab,y)\le\eta$.
Otherwise bound it by $q_i+[p_i(gab,y)-q_i]_+$. Hence
$$
 \sum_{y\in D_0}[p_{i+1}(b,y)-q_{i+1}]_+
 \le \mathbb E_g\sum_{y\in D_0}[p_i(gab,y)-q_i]_+
       +(1-c)^i\sum_{y\in D_0}[c-\pi_y]_+ .
$$
The same targets satisfy (9) with $gab$ in place of $b$ by
concatenation. They need not all belong to $Qgab$. The
initial excess is zero and each step increases the tested
length by at most $2n^2$. Choose $l$ fixed so $q_l\le1/8$.
The total excess is $O_l(1+|b|/n^2)$ by (11), proving (10)
with $f=f_l$.

### 3. Charging at the time of insertion

Split the cuts of $w$ into $O_\beta(K)$ successive intervals
of width at most $\lfloor B/2\rfloor$ letters, assigning each
boundary cut once. For each interval let $b$ be the prefix
ending at its last cut. Take $D_0$ to be the positions there
of the labels inserted during the interval.

Each such position stays separate from every other point of
$Qb$ through $\lfloor B/2\rfloor$ further letters. Indeed any
competitor in $Qb$ has a predecessor at the insertion cut
in the relevant $Qv$. The inserted point itself need not
belong to the full image at that cut.

For two insertions in the interval at $p\in Qv$ and later
$p'\in Qv'$, let $r$ be the intervening word. We have
$pr\ne p'$ at the second insertion. Both $vr$ and $v'$ are
suffixes of the same prefix, so one is a suffix of the other.

* If $v'$ is a suffix of $vr$, then $pr\in Qv'$. Apply
  protection at the later cut.
* If $vr$ is a suffix of $v'$, then $p'\in Qvr$. Choose
  $x\in Qv$ with $xr=p'$. Since $x\ne p$, protection at the
  earlier cut keeps the two trajectories apart.

This includes simultaneous insertions with $r$ empty. In both
cases separation lasts through the interval end and at least
$\lfloor B/2\rfloor$ letters beyond it. Thus the insertions
in this interval have distinct positions there, and (9) and
(10) apply with $\tau=\beta/3$.

For a label inserted at cut $i$ at $p$, write $w_i$ for the
prefix at that cut. For **each realization** of $f$ the event
that its interval-end position is in $Zfb$ is exactly
$$
                               p\in Z f w_i .                      \tag{12}
$$
Any supplier at cut $i$ different from $p$ would have to
merge with $p$ during its protection. The converse follows by
following $p$. This is where the short intervals matter.
There are $O(K^2)$ labels for which (12) has probability
below $3/4$, by summing (10). Call those labels exceptional.

For a fixed sample call a label supplied if (12) holds.
The number of supplied labels minus the number of their distinct
terminal positions after $wt$ is at most $R-|Zfwt|$. To see
this, follow the set of positions with at least one supplied
ancestor. Each new supplied label increases its size by one.
Each decrease is a rank loss inside the current sampled image.
This works also when a supplied trajectory meets an unsupplied one.

In each terminal class of nonexceptional labels join one to
all the others. Each edge has both endpoints supplied with
probability at least $1/2$, by the union bound. For each sample
the number of such edges with both endpoints supplied is at
most the loss just counted. Its expectation is $O(K+|t|/n^2)$
by (6). The nonexceptional labels therefore lose at most twice
that bound. Restoring the exceptional labels costs at most their
number, proving (3).

In fact the same bound counts the first mergers as they occur.
For nonexceptional labels follow just their occupied positions.
At each letter join one incoming position to the others in
each merging fibre, using one nonexceptional ancestor per
position. These pairs are fixed before sampling. Whenever
both ancestors were supplied, the two **distinct incoming
positions** occur in the same sampled image immediately
before that letter. The stars charge at most the rank drop
there. Removing exceptional labels can decrease total loss by
at most their number.

### 4. Applying the miss estimate to actual rank drops

Start from $Qx$ realizing $r(b)$ with $|x|\le b$. Group the
$j$ attempts into consecutive batches of at most
$\lfloor\min(B,H)/(3\ell)\rfloor$ attempts. There are
$O(1+j/h)$ batches. For each batch start with the actual
current image and no extra labels. At each attempt apply
[incidence](../research/lem-incidence.md) on the union of the
current image and the extras, with target $v^{-1}\{p\}$,
which is nonempty and proper. Choose $|y|\le n$ for which
the count differs from one and append $yv$ to the whole union.

* At count zero put an extra label at $p$. It is outside the
  actual image and all earlier extra positions.
* At count at least two, the actual image loses at least one
  point. No extra can merge during this batch, by protection
  at its own insertion against the actual image and at the
  later insertion for any pair of extras.

At batch end write $d$ for the entire word so far, including
$x$. The extras remain protected on their union with $Qd$
through $\lfloor B/2\rfloor$ by the argument in Section 3.
All are missing from $Qd$. By (9) with empty prepend there
are $O(1+b/n^2+j/h)$ of them. Discard these extras
before the next batch. All other attempts have reduced actual
rank. Summing proves (4), and substitution gives the stated
consequence since $h\to\infty$.

Using the union in the incidence test is essential. A test
only on the actual image could report the same absent
trajectory at several successive cuts.

### 5. Varying the weight of a missed visit

We now prove (1) without assuming (2). We give the dependence
on the weight explicitly, since fixing it as in
[Part 13](pr-41.md#renewing-protection-at-successive-cuts)
would only bound the number of consecutive checks.

Take $s\le c_0 n^2$ with $c_0$ sufficiently small, in particular
$s\le H/2$. Then $|Qa|\ge R+d(a)$. If $d(a)\ge R/2$, (1)
holds after decreasing $c_1$. Otherwise $|C(a)|\ge R/2$
and $e=O(\log n)$ by
[Part 1, Section 2](pr-41.md#first-passage-below-twice-the-limiting-rank).
That estimate requires only $s=O(n^2)$ and linearly many
singleton intersections. In brief, the contractions there
reach rank at most $R+\alpha n/1024$ in $O(n^2)$ letters.
The [finite rank estimate](../research/thm-finite-rank-loss.md)
at a small fixed cubic time then controls the loss from
$O(n^2\log n)$ to $|u|$ with slope below the chosen price.
This is the only use of that cost estimate in (1).

There is a common $B=\lfloor\beta n^2\rfloor\le H$ with
$\beta>0$ fixed for which every $p\in C(a)$ is protected
on $Qa$. To check uniformity in $s$, take the horizon
$H'=\lfloor H/2\rfloor$ in
[unavoidable mass](../research/lem-unavoidable-mass.md).
The mass-$n$ row uniform on $Z$ has atoms at most $n/R=O(1)$
through this horizon. The set $a^{-1}\{p\}$ meets every
image through $H'$ by (6). The multiplier $G$ in
[protected output](../research/thm-protected-output.md)
is thus bounded by a fixed $G_0$, and its $D$ is at least
$H'/2$. Choose $\beta,c_0$ small enough that
$$
           s+G_0(2s+2n+B)\le H'/2.
$$
This proves the assertion even for the small positive
quadratic times used here.

Take
$$
 \begin{gathered}
   T=\left\lceil n^2/(\Delta L)\right\rceil,\quad
   l=T\Delta+2s+n,\quad k=\lfloor B/l\rfloor,\quad
   \gamma=Pl/n^2,\\
   \lambda=\frac{d(a)+e+1}{R d_T}.
 \end{gathered}
$$
By reducing $c_0$ further and taking $n$ large, $l\le B/2$,
$\gamma\le1/10$ and $k\ge B/(2l)$. In particular
$$
           R d_T\ \ge\ c_3\min\{n,n^2/(\Delta L)\}                 \tag{13}
$$
for a fixed $c_3>0$.

For every $q>1$ with $q\lambda\le1/2$ we have the **uniform**
bound
$$
                         q^k\le 8(1+e).                           \tag{14}
$$
Here are the details of the renewal estimate. For any nonnegative
row $x$ some $|g|\le T\Delta$ sends at most $\lambda x(Q)$
of its mass outside $C(a)$ after $ga$. For $x\ne0$ use (8)
with first row $\mathbf1_Z$ and second row $x$ in place of
$\mathbf1_D$, replacing $|D|$ by $x(Q)$. Append $a$ and test
$Qa\setminus C(a)$. The first row after the longer word and
$a$ has at most $d(a)+e+1$ inputs there, since at most $d(a)$
fibres are involved and the total excess multiplicity is at
most $e+1$ by (6). Take a suitable realization of the suffix.
The zero row allows the empty word.

Start with the old set $Z$ and no extra labels. Each round
first applies such a $ga$ to the current extras with weights
$q^i$ at age $i$. Extras reaching $C(a)$ take age zero.
Increase the other ages by one and discard those reaching
$k$. Then attempt one insertion as in Section 4, using $v=a$
and a fixed $p\in C(a)$, with the old positions and retained
extras in the incidence test. New labels have age zero.

An extra stays separate through its $k$-th subsequent check
since its birth or last visit to $C(a)$. The intervening word
uses at most $k$ insertion steps and $k$ checks, of total
length at most $kl\le B$. Against another extra use the
later of the two recorded cuts. Thus failed insertions cost
old positions and there are at most $\gamma N$ failures in
$N$ rounds by (6). At check $j$, at most $e+\gamma j$ extras
can reach $C(a)$ by (7), since the old set must miss those
points. If $V_j$ is the retained weight after round $j$
and $D_j$ the number discarded, then
$$
     V_j+q^kD_j\le 1+e+\gamma j+q\lambda V_{j-1},\qquad V_0=0.
$$
Iteration bounds $V_N$ by $(1+e+\gamma N)/(1-q\lambda)$.
Summing bounds $\sum_jD_j$ by $N q^{-k}(1+e+\gamma N)$.
All successes either survive or are discarded. Hence
$$
   (1-\gamma)N\le(1+e+\gamma N)
                    \left(\frac1{1-q\lambda}+Nq^{-k}\right).
$$
Take $N=\lceil q^k\rceil$. The parenthesis is at most four,
so $(1-5\gamma)N\le4(1+e)$, proving (14).

If $\lambda<1/4$, put $q=1/(2\lambda)$. Taking logarithms
in (14) and using $e=O(\log n)$ yields
$$
 \log(1/(2\lambda))\le O(L/k)
                         =O(1+sL/n^2).
$$
For $\lambda\ge1/4$ the upper bound holds directly. Using (13)
gives the desired lower bound for $d(a)+e+1$. Its right side
is at least a constant times $n(\log n)^{-c_2c_0}/L$,
so $e+1$ can be absorbed. This proves (1). For the fixed
$\varepsilon$ assertion take $c_\varepsilon\le c_0$ with
$c_2c_\varepsilon<\varepsilon/2$, and use $\Delta\le n$.
In particular at every fixed multiple of $n^2/L$ the gap
is $\Omega(n/L)$, and it is linear there if $\Delta=O(n/L)$.

### 6. From the rank gap to disjoint pairs

Assume (2) again. Let $Y=Qv$ and take $c_\gamma$ small enough
that $|v|+\lfloor\gamma n^2\rfloor\le H$ and $|v|\le c_0n^2$.
The $R$ points of $Zv$ are independent through
$\lfloor\gamma n^2\rfloor$. Their complement in $Y$ covers all
edges, giving the upper bound in (5).

Delete the endpoints $D$ of a maximum matching on $Y$ and put
$$
             X=Zv\setminus D,\qquad W=Y\setminus(Zv\cup D).
$$
The union $X\cup W$ is independent through that same horizon.
Use Section 1 with $\tau=\gamma/2$ to send at least
$\kappa|W|$ inputs of $W$ into $C$ by one $ga$ if $W$ is
nonempty. They reach different points missed by $Xga$.
By (7) and $|vga|\le H$,
$$
       \kappa |W|\le e+1+|D|,\qquad
       |Y|-R\le |D|+(e+1+|D|)/\kappa .
$$
Since (2) gives $e=O(\log n)$ by Part 1, (1) absorbs the
additive term uniformly. This proves (5).

### 7. Repeated absence of one point

Here we return to the general setting without (2). Fix any
$v$ of length $o(n^2)$ with $|Qv|\ge2$ and a point $p\in Qv$
protected through $B=\lfloor\beta n^2\rfloor$ for fixed $\beta>0$.
For the unrestricted application, choose $v,p,\beta$ jointly by
[quadratic protection](../research/cor-quadratic-protection.md)
after extraction. That choice also gives $p\in Qzv$ for all
$|z|\le\lfloor\beta n^2\rfloor$. The counting argument below
does not need this extra property.

For a word $w$ let $A_{v,p}(w)$ be the maximum number of
selected cuts satisfying all three conditions below.

* At each selected cut $i$ the prefix $w_i$ ends in $v$.
* At each such cut $p\notin Qw_i$.
* For any two selected cuts $i<j$, writing $w_j=w_i r$,
  one has $pr\ne p$.

The last condition concerns **every pair** of selected cuts.
Write $\ell=n+|v|$ and $h=n^2/\ell$. For each positive integer
$j$ there is a word
$$
         w=u y_1v\cdots y_jv,\qquad |y_i|\le n,
         \qquad A_{v,p}(w)\ge (1-P/h)j/2.                         \tag{15}
$$
To prove this, start with $Z$ just after $u$ and apply the
incidence test of Section 4 on the current union at every
step. Keep all extra trajectories permanently, counting a
coincidence as one position. Whenever the count is zero insert
$p$ and select the cut. The actual full image is contained
in the union, as is the current position of every earlier
insertion, so all three conditions hold. Let $N$ be the
number of insertions. Each of the $j-N$ other steps loses
at least one position. The final union has size at most
$R+2N-j$ and contains $Qw$, of size at least $R-Pj/h$ by
(6) on the suffix following $u$. This proves (15).

In fact the **same choices** work for every initial segment.
Let $N_i$ count the selected cuts in the first $i$ steps,
$N_0=0$ and $m_0=\lfloor B/\ell\rfloor$. Then
$$
             N_i+N_{\max(0,i-m_0)}\ \ge\ (1-P/h)i.                 \tag{16}
$$
The insertions in the last $\min(i,m_0)$ steps are still
distinct and outside the actual image, since each birth
starts a fresh protection interval. Every later insertion
uses the same suffix $v$ after the preceding insertion, so
all earlier positions lie in $Qv$ at that cut. Add
$N_i-N_{\max(0,i-m_0)}$ to the lower bound $R-Pi/h$ for
the actual image and compare with $R+2N_i-i$. This proves
(16). For $i\ell\le\min(B,H)$ all $i$ attempts succeed,
since the actual image still has size $R$ by (6).

Take $j=\lceil h(1+e)\rceil$. Then $|w|=O((1+e)n^2)=o(n^3)$
and $A_{v,p}(w)=\Omega(h(1+e))$. Thus an upper bound
$O(1+e)$ for just these products, for even **one** of the
choices supplied by quadratic protection on each hypothetical
cubic sequence, would imply the unrestricted subcubic bound.
There is no assumption about how many points can be protected
at once in this reduction.

There is a disjoint family at **every** earlier cut. Write
$w_{k,i}$ for the segment from cut $k$ to a selected cut
$i\ge k$. Put
$$
            D_{k,i}=w_{k,i}^{-1}\{p\}.
$$
For fixed $k$ these sets are pairwise disjoint by the
no-return condition, and all miss $Qw_k$. Some can be empty.
For the joint choice from quadratic protection, whenever
$|v|\le i-k\le B$ the set $D_{k,i}$ meets every image
through $B-(i-k)$ letters. Indeed $w_{k,i}$ ends in $v$,
and a prepend within this budget leaves $p$ in the image.
In particular, for the first $\lfloor\min(B,H)/\ell\rfloor$
attempts one can take $k=|u|$. This puts a disjoint family
of required sets outside $Z$ with each set mapped to one
point by its segment. Moving the cut back by one letter
pulls all existing sets back by that same letter. A bound
on how often these sets can become empty would address the
exceptional labels directly.

Under (2) we can prove
$$
                     A_{v,p}(w)=O((1+|w|/n^2)^2)                  \tag{17}
$$
for every word. Insert $p$ at the selected cuts. The third
condition makes all insertions legal. In each short interval
of Section 3 their end positions are distinct, protected and
absent from the full image by the second condition and
protection. Apply (9) with empty prepend and sum. Equivalently
these are all exceptional insertions in (12), since $Zfw_i$
is contained in $Qw_i$. This explains why a better estimate
on pairs of supplied labels alone cannot finish this route.
The comparison of (15) and (17) gives $h=O(1+e)$, consistent
with [Part 1](pr-41.md#first-passage-below-twice-the-limiting-rank).

### 8. Restarting the same image on equal-length blocks

Here the construction starts with $Q$ and needs neither (2)
nor a long initial prefix. The protection horizon may be
$o(n^2)$.

For a set $X$, a word $t$ and an integer $D$, let $P_X(t,D)$
consist of all $q\in Xt$ satisfying
$$
   q\in Qzt,\qquad qz\notin (Qt\setminus\{q\})z
                                \quad\text{for every }|z|\le D .
$$
Given blocks $t_1,\ldots,t_m$, take $U_0=Q$ and set
$$
 \begin{aligned}
    P_b&=P_X(t_b,D),\qquad U_b=U_{b-1}t_b\cup P_b,\\
    A&=\sum_{b=1}^m |P_b\setminus U_{b-1}t_b|.
 \end{aligned}                                                     \tag{18}
$$
Only the computation of $P_b$ starts afresh from $X$.
The set $U_b$ retains all previous trajectories.

**An exact counting identity.** For arbitrary sets $P_b$, the
following three numbers coincide.

* The count $A$ in (18).
* The maximum number of marks $(b,q)$ with $q\in P_b$ outside
  $Qt_1\cdots t_b$, such that no trajectory from a mark passes
  through a later mark.
* The minimum number of extra trajectories needed to visit
  every $(b,q)$ with $q\in P_b$, given all trajectories from
  $Q$ at time zero. An extra trajectory may start at any block
  end at any state and must follow all subsequent blocks.

Indeed the additions in (18) are admissible marks and give
a cover by extra trajectories. In any cover every mark needs
an extra trajectory, and no such trajectory can visit two
marks. This proves equality. In particular enlarging the
prescribed sets can only increase the total count, although
it may decrease the count at a particular block.

**Claim.** On a subsequence under cubic delay, for some fixed
$0<\eta<1/8$, one can take $D=n^{2-o(1)}$ and blocks with
$$
  |t_b|=L_0=\lfloor n^{2-\eta}\rfloor,\qquad m=O(n^{1-\eta}).
$$
For **any** nonempty $Y\subseteq Z$ there is one $|g|\le D$
such that (18) with $X=Yg$ satisfies
$$
        |X|=|Y|,\qquad A\ge |X|\,n^{2\eta-o(1)}.                  \tag{19}
$$
In particular $|Y|=\lfloor n^{1-\eta}\rfloor$ gives
$A\ge n^{1+\eta-o(1)}$. The set $X$ is independent through
$\lfloor H/2\rfloor$ and $|X|-|Xs|\le 1+P|s|/n^2$ for every
word $s$. The total length is $O(n^{3-2\eta})$. The number
of losses $\sum_b(|U_{b-1}|-|U_{b-1}t_b|)=n+A-|U_m|$ is at
least $A$. Every new point starts with protection against
the other points then present for at least
$\lfloor D/L_0\rfloor=n^{\eta-o(1)}$ further blocks.

**Proof.** Use the two protection conclusions from
[T-POLYNOMIAL-RELATION](../research/thm-polynomial-relation.md)
on a subsequence. Take $4\eta$ below its exponent $\xi$.
We have $|v|\le n^{2-4\eta}$ and $p\in Qv$, required and
protected through $B=n^{2-o(1)}$. Decrease $B$ to at most
$\lfloor H/2\rfloor$ and put $D=\lfloor B/2\rfloor$.
Here $|Qv|\ge2$ since $v$ cannot reset. Eventually $L_0\le B/4$.

Start the incidence construction of Section 7 with the full
set $Q$ and omit $u$. Use $j=\lceil n^{1+2\eta}\rceil$
steps, appending $y_i v$ at cost at most $2n^{2-4\eta}$ per
step. Keep all inserted trajectories. For $N$ insertions the
final size is at most $n+2N-j$, so $N\ge(j-n)/2$.
Each insertion is outside the actual full image and every
earlier trajectory at that cut. No step is empty. If $v$ is
empty, the current union contains $p$ initially and after
every test, so the empty test word always gives count one.

Pad at the end by fewer than $L_0$ arbitrary letters to form
the equal blocks above. Assign a birth to the block containing
its last letter. Omit from consideration births for which the
final $v$ crosses a block boundary. The copies of $v$ in the
steps do not overlap, so this costs at most $m=O(n^{1-\eta})$
births. There remain $\Omega(j)$.

For any remaining birth write its block as $t_b=a v r$,
with $p$ inserted just after $av$. Mark $q=pr$ at the block
end. For $|z|\le D$, $p\in Qzav$ by the budget on $za$,
so $q\in Qzt_b$. Each competitor from $Qt_b$ has a predecessor
in $Qv$ different from $p$. Protection through $|r|+D$
gives the other condition defining $P_X$. It also keeps the
mark outside the full image and all earlier birth trajectories
at this block end. Indeed at the insertion all those positions
are in $Qv$ and none equals $p$. Thus marks in one block are
distinct. A trajectory through any mark cannot pass through
another mark at a later block end.

Use (8) just once with initial sets $Y,Q$ and
$T=\lfloor B/(4n)\rfloor$. The same law on $g$ works for
every block and every mark. Its suffix $f$ has $|f|\le B/4$
so $q\in Qft_b$. Also $|g t_b|\le H$, making input counts
from $Y$ equal to hit indicators. Consequently
$$
        \Pr(q\in Yg t_b)\ge (|Y|/n)d_T=\Omega(|Y| B/n^3).
$$
One realization supplies $\Omega(j |Y| B/n^3)$ marks in total.
Fix it and use $X=Yg$. The assertions on $X$ follow from (6)
since restricting to a subset cannot increase rank loss.

Each supplied mark lies in $P_b$ and the supplied marks are
admissible in the counting identity. This injects them into
the additions counted by $A$, even if a particular mark is
already present when its block ends. This proves (19).

The proof works even with a sparsity requirement. Take the
common linear-size image $Qz_0$ in the last assertion of
[T-POLYNOMIAL-RELATION](../research/thm-polynomial-relation.md)
with its original budget. For every marked $q$,
$$
            t_b^{-1}\{q\}=(av)^{-1}\{p\}.
$$
Indeed no other member of $Qv$ reaches $q$ under $r$. Thus
$|Qz_0\cap t_b^{-1}\{q\}|\le n^{o(1)}$ uniformly since
$|a|\le L_0$ is below one eighth of the original budget.
Restricting $P_b$ to outputs satisfying this common bound
retains every supplied mark, hence also (19).

Each addition in block $b$ comes from a unique $x\in X$ with
$xt_b$ equal to the added point. If the same $x$ contributes
again in block $c>b$, then $x t_b\cdots t_{c-1}\ne x$, since
its earlier trajectory is still present in $U_{c-1}$. At least
$A/(2m)$ different inputs contribute at least $A/(2|X|)$ times
each, by discarding those below the latter threshold.

An upper bound $A\le n^{1+o(1)}$ for (18) just at
$|X|=\lfloor n^{1-\eta}\rfloor$ on these scales for every
fixed $\eta$ would suffice for the general subcubic problem.
A direct estimate uses $U_{b-1}\subseteq Qt_{b-1}$ for $b\ge2$
and bounds the losses by the first block defect plus the sum
of rank drops from single blocks to adjacent pairs. This
counts losses again when starting at each new block and
gives no such bound.

### 9. Counting neighbours by deleting candidates

Use any strongly connected complete synchronizing automaton on
$n\ge2$ states. Write $\mu(x,y)$ for the least cost of merging
$x,y$, including $\mu(x,x)=0$. Put
$$
             N_b(x)=\{y\ne x:\mu(x,y)\le b\}.
$$
Call $F$ required through $J$ if $Qw$ meets $F$ for all $|w|\le J$.
Let $L(b)$ be the minimum length of a word whose image contains
a point with no neighbour in that image through $b$. Singleton
images qualify.

**A single output.** Fix words $a,v$, distinct $p,q\in Qv$ and
$h\ge1$. Put $\ell=2n+|v|$ and $d=\mu(p,q)$. Then
$$
 \begin{aligned}
    &p\in Qayv\quad\text{for all } |y|\le (h-1)\ell+\Delta\\
    &\qquad\Longrightarrow\
      |Qa\cap N_{d+h\ell}(x)|\ge h\quad\text{for every } x\in Q .
 \end{aligned}
                                                                    \tag{20}
$$
In particular the initial root $x$ need not lie in $Qa$.
Only the words following $a$ are charged to the neighbourhood.

Suppose some root has at most $h-1$ neighbours. After $i$
steps with concatenation $w$, $|w|\le i\ell$, keep the root
$b=xw$ and the candidates
$$
        S=Qaw\cap N_R(b),\qquad R=d+(h-i)\ell.
$$
Debit the full $\ell$ for any step $s$ with $|s|\le\ell$.
Its new candidates belong to $Ss\setminus\{bs\}$. Pull a merger
of cost at most $R-\ell$ back through $s$ to see this. A point
discarded for excessive merger cost can never become eligible
again within the remaining budget.

If $S$ is nonempty we decrease its size in at most $\ell$
letters. We need this step only after at most $h-2$ previous
decreases. If any pair in $\{b\}\cup S$ merges within $\ell$,
use such a merger. Otherwise the
[two-prefix argument](../research/thm-one-remaining-output.md#two-prefixes-with-the-same-first-image)
gives $s_1,s_0$ of length at most $\ell$, both ending in $v$,
with
$$
             bs_1=bs_0=z,\qquad p\in Ss_1,\quad p\notin Ss_0 .
$$
Here $p\ne z$ by independence on $s_1$. The hypothesis puts
$p$ in $Qaws_0$, since deleting its final $v$ leaves at most
$(h-1)\ell$ letters after $a$. Thus $\mu(z,p)>R-\ell$,
or else $p$ would belong to $Ss_0$ by pullback. Choose $s_1$.
It loses at least one candidate since $p$ fails the same
distance test on that branch.

We reach $S=\varnothing$ with $R\ge d+\ell$. Route $b$ to a
preimage of $q$ under $v$ in at most $\Delta$ letters and
append $v$. The new image contains $p$ by hypothesis. Pulling
back the merger of $q,p$ gives a member of $S$, a contradiction.

Two finite refinements will be useful for checking the
argument. First, one can start with any nonempty set $A$
in place of $Qa$. Second, for fixed $v,p$ define $c$ as
follows. For every root $b$ and nonempty $S\subseteq Q\setminus\{b\}$
take the lesser of the shortest merger time on $\{b\}\cup S$
and the minimum possible $\max(|s_0|,|s_1|)$ for the displayed
two-prefix test with both words ending in $v$. Use infinity
if the test has no solution. Maximize this lesser cost over
$b,S$. Then $1\le c\le\ell$ by the same two-prefix argument.
Whenever the test is cheaper than a merger, $p\ne bs_1$.
Let $\delta$ bound the cost from each state to a preimage
under $v$ of some $q'\ne p$ with $\mu(p,q')\le d$.
Debit $c$ per decrease and reserve $\delta+|v|$ for the
last route. In (20) one can use $(h-1)c+\delta$ for the
bound on $|y|$ and $d+(h-1)c+\delta+|v|$ for the radius.

**Descent from a required set.** Suppose a $k$-set is required
through $J$, with $k\ge1$. Choose integers $T_0,\ldots,T_k$,
$H,s\ge0$ and $h_i\ge1$ for $1\le i\le k$ satisfying
$$
 \begin{aligned}
       T_0&\ge s+n,\qquad 6h_i T_{i-1}\le T_i,\\
       T_k&\le\min\{J,\lfloor H/2\rfloor\},\qquad
       T_{k-1}< L(\lfloor H/2\rfloor).
 \end{aligned}                                                       \tag{21}
$$
There is a **single** index $i\in\{1,\ldots,k\}$ such that
$$
       |Qa\cap N_H(x)|\ge h_i
                \qquad(x\in Q,\ |a|\le T_i/2).                     \tag{22}
$$
Indeed start at level $k$ with the given set. At level $i$ take
a point $p$ of the current $i$-set $F$, required through $T_i$.
If $F\setminus\{p\}$ is required through $T_{i-1}$, descend to it.
Otherwise some $|v|\le T_{i-1}$ has $Qv\cap F=\{p\}$.
The descent stops since the empty set is never required.
By (21) there is $q\in Qv\setminus\{p\}$ with
$d=\mu(p,q)\le\lfloor H/2\rfloor$. Now
$h_i\ell\le3h_iT_{i-1}\le T_i/2$. For $|a|\le T_i/2$,
$|ayv|\le T_i$ in (20), so its image meets $F$ and must
contain $p$. This proves (22).

For example, taking $T_i=(6h)^i(s+n)$ gives degree at least
$h$ for every $|a|\le s$ whenever
$$
    (6h)^k(s+n)\le\min\{J,\lfloor H/2\rfloor\},
          \qquad (6h)^{k-1}(s+n)<L(\lfloor H/2\rfloor).             \tag{23}
$$
This improves the exponent of $h$ for degree in Part 15.
Section 11 obtains disjoint required sets as well.

**Consequence under (2).** Return to the cubic sequence and
the fixed price, writing $H_0=\lceil n^2/P\rceil-1$ for its
horizon to distinguish it from $H=\lfloor\beta n^2\rfloor$,
$\beta>0$ fixed. Take any fixed $k$ bounding the smallest fibre
size of $u$. Such a fibre is required through $H_0$ by (6),
and can be enlarged to size $k$. Under (2),
[Part 15, Section 3](pr-41.md#3-the-cost-of-isolating-a-point)
gives $L(\lfloor H/2\rfloor)=\Omega(n^2/\log n)$.
Fix $0<\gamma\le1$ and $0\le s\le n^{2-\gamma}$. Put
$A=n^2/(s+n)$. Uniformly in this range we obtain
$$
       |Qa\cap N_H(x)|=\Omega(A^{1/k})
                       \qquad(x\in Q,\ |a|\le s).                  \tag{24}
$$
Indeed choose $h=\lfloor c A^{1/k}\rfloor$ in (23) for a
sufficiently small fixed $c>0$. The second bound uses
$(6h)^{k-1}(s+n)=O(n^2/A^{1/k})=o(n^2/\log n)$.

There is also a single law on words $g$ with
$|g|\le H_0/4$, chosen before $x,a$, such that
$$
    \mathbb E\,|Zga\cap N_H(x)|=\Omega(A^{1/(2^k-1)})
                         \qquad(x\in Q,\ |a|\le s).                \tag{25}
$$
Every $Zga$ has size $R$ and is independent through
$\lfloor H_0/2\rfloor$. To see the improvement over equal
ratios, balance the product of the degree in (22) and the
probability factor in (8). Let $U=\lfloor c'n^2\rfloor$
with $c'>0$ fixed sufficiently small that
$U\le\min\{H_0,\lfloor H/2\rfloor,n^2\}$. Set
$$
     M=(U/(s+n))^{1/(2^k-1)},\qquad
     T_i=\left\lfloor U M^{-(2^{k-i}-1)}\right\rfloor,\qquad
     h_i=\lfloor T_i/(6T_{i-1})\rfloor .
$$
Take $s$ integral so $T_0=s+n$. All ratios grow at least
polynomially, and $T_{k-1}\le U/M=o(n^2/\log n)$. Thus (21)
applies. At its stopping index $i$, use (8) from $Z$ to $Q$
with $T=\lfloor T_i/(4n)\rfloor$. Both $g$ and its random
suffix $f$ have length at most $T_i/4$. We have $|fa|\le T_i/2$.
After appending $a$ the first row counts distinct images by
(6), and the second counts at least all distinct images.
Testing $N_H(x)$ and using (22) gives
$$
    \mathbb E\,|Zga\cap N_H(x)|
       \ge (R/n)d_T h_i
       =\Omega\left(\frac{T_i^2}{n^2T_{i-1}}\right)
       =\Omega((U/n^2) M).
$$
This proves (25). Taking $U=\lfloor n^2/\log n\rfloor$
instead gives $|g|=o(n^2)$ with lower bound
$A^{1/(2^k-1)-o(1)}$ in the same polynomial range.
The estimate concerns each fixed test. A root chosen
inside $Zga$ after seeing $g$ can have zero such neighbours.

### 10. Disjoint inverse sets on a single word

For the stronger conclusion about disjoint sets there is a
different improvement to [Part 15](pr-41.md#repeated-visits-to-one-point-while-fixing-another).
Keep the finite setting of Section 9.

**Routing outside a forbidden set.** Suppose $p\in Qv$ is
protected on $Qv$ through $B$. Use $\ell=2n+|v|$. Let
$y\notin F\subseteq Q$, with $\mu(f,f')\le b$ for all
$f,f'\in F$. For any input $x$ and any set $C$ of at most
$j\ge1$ other inputs, if
$$
                   (j-1)\ell+\Delta+b\le B ,
$$
there is a word $w$ with
$$
           |w|\le j\ell+\Delta,\qquad xw=y,\qquad Cw\cap F=\varnothing .
                                                                    \tag{26}
$$
There is no separation hypothesis on the inputs. In exchange
the prescribed output must lie outside $F$ and the diameter
condition holds on all of $F$. Compare
[T-ONE-REMAINING-OUTPUT](../research/thm-one-remaining-output.md).

Use induction on the number of companions, with a route of
length at most $\Delta$ when $C$ is empty. If any two points of
$\{x\}\cup C$ merge within $\ell$, apply such a word and keep
only distinct companions different from the new root. At least
one companion is removed. Those now equal to the root finish
outside $F$ since $y\notin F$. Thus induction suffices.

Otherwise use the same two prefixes $s_1,s_0$ as in Section 9,
now with root $x$ and companions $C$. At the common new root
apply induction to $Cs_1\setminus\{p\}$ and call the resulting
word $r$. If $pr\notin F$, use $s_1r$. If $pr\in F$, any
$z\in Cs_0$ with $zr\in F$ would have $\mu(p,z)\le |r|+b\le B$.
This contradicts $z\in Qv\setminus\{p\}$ and protection.
Use $s_0r$ in this case. This proves (26).
The same proof permits replacing $\ell$ by the cost $c$
defined in Section 9 in both the hypothesis and conclusion
of (26). Choose a merger whenever it is as cheap as the test.

**Repeated visits.** Take $p\in Qv$ with $|Qv|\ge2$ and
choose $q\in Qv\setminus\{p\}$ minimizing $d=\mu(p,q)$.
For every $x\in Q$ and $h\ge1$ one word of length at most
$D=h^2\ell$ has $h$ selected prefixes $z_i$ ending in $v$ with
$$
          xz_i=q,\qquad
          z_i^{-1}\{p\}\subseteq N_{d+D}(x)
                    \quad\text{pairwise disjoint}.                \tag{27}
$$
If $p\in Qwv$ for every $|w|\le T$ and $D\le T$,
the sets are required through $T-D+|v|$. Without this
hypothesis some of the inverse sets can be empty.

Start by routing $x$ to a preimage of $q$ under $v$ and
appending $v$, at cost at most $\ell$. If $d\le h\ell$,
between successive checkpoints merge $p,q$ and send the result
back to $q$ by a word ending in $v$. This costs at most
$\ell+(h-1)(d+\ell)\le h^2\ell$ in total. The position $p$
at any checkpoint goes to $q$ at every later one.

If $d>h\ell$, the point $p$ is protected on $Qv$ through
$h\ell$. Just before constructing checkpoint $i$, take as
companions the present positions of $p$ from all earlier
checkpoints, excluding $q$. In (26) use root $q$, a target
$y$ with $yv=q$, $F=v^{-1}\{p\}$, $b=|v|$ and $j=i-1$.
The budget holds since $\Delta+|v|\le\ell$. Append the
resulting word followed by $v$. This costs at most $i\ell$,
fixes $q$ and sends none of the earlier positions to $p$.
The total is at most $h(h+1)\ell/2$.

In both cases a point in two inverse sets would give a
return from $p$ to $p$ between checkpoints. Following $z_i$
by a merger of $p,q$ gives the stated distance. To check
requiredness, delete the last $v$ of $z_i$ and use the
hypothesis after an arbitrary prepend.

Consequently in Part 15 the sufficient condition for $h$
disjoint required subsets of **each** $N_H(x)$ through $s$
can be replaced by
$$
       (4h^2)^k(s+n)\le\min\{J,\lfloor H/2\rfloor\},\qquad
       (4h^2)^{k-1}(s+n)<L(\lfloor H/2\rfloor).
$$
Use the same descent as for (21) with $T_i=(4h^2)^i(s+n)$.
At the stopping level $i$ we have $D\le3h^2 T_{i-1}\le3T_i/4$.
The inverse sets in (27) are required through at least
$T_i-D\ge s$ by using $T=T_i-|v|$. Also $d+D\le H$.

### 11. Linear cost for disjoint sets

The radius in (27) is all that matters for the neighbourhood
application. By allowing the root to have different images at
the checkpoints we can produce disjoint inverse sets at
essentially the cost of (20). There is also a version with
one prescribed final image if the words are allowed to
branch after their checkpoints.

**Relations at successive cuts.** Keep the finite setting,
$p\in Qv$, $\ell=2n+|v|$, and fix a positive integer $h$.
Set $m=2h-1$. Let $E_0,\ldots,E_m$ be loopless directed
relations on $Q$ with the following two properties for
$0\le i<m$.

* If $|s|\le\ell$ and $(bs,cs)\in E_{i+1}$, then $(b,c)\in E_i$.
* For every $b$ there is an $s$ ending in $v$, of length at
  most $\ell$, such that $(bs,p)\in E_{i+1}$.

For any $x\in Q$ one word of length at most $m\ell$ has
$h$ selected prefixes $w_j$, all ending in $v$, at step
indices $1\le i_1<\cdots<i_h\le m$ such that
$$
 \begin{gathered}
       |w_j|\le i_j\ell,\qquad (xw_j,p)\in E_{i_j},\\
       w_k=w_j r,\ j<k\quad\Longrightarrow\quad pr\ne p,\\
       D_j=w_j^{-1}\{p\}\subseteq\{y:(x,y)\in E_0\}.
 \end{gathered}                                                     \tag{28}
$$
In particular the $D_j$ are pairwise disjoint. If $p\in Qyv$
for all $|y|\le T$ with $T\ge m\ell-|v|$, all $D_j$ are
required through $T-m\ell+|v|$.

After $i$ steps let $b$ be the current image of $x$. From the
positions of all earlier marks, each started at $p$ at its
selected cut, keep the set $S$ of those $c$ with $(b,c)\in E_i$.
By pullback none of the discarded positions can ever qualify
again. A step will either add a mark or strictly decrease
$|S|$.

If $S$ is empty, use the second property and mark $p$.
Otherwise, if a
pair in $S\cup\{b\}$ merges within $\ell$, use such a merger.
Equality with the root removes a position since the relations
have no loops. Otherwise use the two prefixes $s_1,s_0$ of
Section 9 with common root image $z$.

* If $(z,p)\in E_{i+1}$, choose $s_0$ and mark $p$. No earlier
  trajectory is there. A previously discarded one cannot be
  there by pullback, and $p\notin Ss_0$.
* If $(z,p)\notin E_{i+1}$, choose $s_1$. At least one
  position from $S$ goes to $p$ and is discarded.

Each mark increases $|S|$ by at most one and the other steps
decrease it by at least one. Starting at zero, $2h-1$ steps
therefore suffice. The first property pulled back through
the steps gives the last inclusion of (28). Disjointness
and requiredness follow as for (27).

The proof only needs the merger or the two prefixes for
$1\le |S|\le h-1$, since it stops at the $h$-th mark.
Verifying this alternative directly at a step allowance
$l$ permits replacing $\ell$ by $l$ throughout (28) and
(30), with the relation hypotheses at that allowance.
This form does not require synchronization.

**The neighbourhood application.** For any $q\in Qv\setminus\{p\}$
put $d=\mu(p,q)$. Take $E_i$ to consist of the distinct
ordered pairs with merger time at most $d+(m-i)\ell$.
Routing to a preimage of $q$ and appending $v$ verifies the
second property. Thus all $h$ sets in (28) lie in
$$
                         N_{d+(2h-1)\ell}(x).                       \tag{29}
$$
This needs no protection. In (23) one can now require
**disjoint sets** at the same cost. Indeed at the stopping
level $i$ of that descent, $(2h-1)\ell\le 6hT_{i-1}-3T_{i-1}$
since $\ell\le3T_{i-1}$. Apply (28) with $T=T_i-|v|$.
The disjoint sets are required through at least
$T_i-(2h-1)\ell\ge s$, and (29) lies in $N_H(x)$.
This also upgrades (24) to a packing with its stated exponent.

**Branching to a prescribed output.** Suppose $p$ is protected
on $Qv$ through $B\ge(m-1)\ell$. For $q\in Qv\setminus\{p\}$
and every $x$ there are $h$ words $u_j$ satisfying
$$
          |u_j|\le m\ell,\qquad xu_j=q,\qquad
          u_j^{-1}\{p\}=w_j^{-1}\{p\}\quad\text{pairwise disjoint},
                                                                    \tag{30}
$$
where the $w_j$ are prefixes of a single word as in (28).
The words $u_j$ need not be prefixes of that same word.
In particular, choosing a uniform index gives probability
at most $1/h$ of sending **any** specified input to $p$.
There is no restriction on its merger time with $x$.

To prove this, put $(a,c)\in E_i$ when some word $r$ of length
at most $(m-i)\ell$ sends $(a,c)$ to $(q,p)$. These relations
are loopless and satisfy pullback. A route to a preimage of
$q$ followed by $v$ gives the second property with empty $r$.
Apply (28). For the witness $r_j$ of $(xw_j,p)\in E_{i_j}$
take $u_j=w_j r_j$. We have $pr_j=p$. No other member of
$Qv$ can go to $p$ by this word $r_j$ since $|r_j|\le B$.
This gives the inverse equality.

If $p$ is also required after $v$ as in (28), we have thus
packed $h$ disjoint required subsets in
$$
       \{c:\exists |w|\le m\ell,\ (xw,cw)=(q,p)\}.
$$
In particular all those sets meet every $Qa$ with
$|a|\le T-m\ell+|v|$, simultaneously for every choice of $a$.
When $B\ge m\ell$, the marks also have distinct final positions
on the common word. For any two, use protection from the later
cut, where the earlier position lies in $Qv\setminus\{p\}$.
The same argument against other points of the common image
gives protection through $B-m\ell$ there.

**An arbitrary single fibre.** A variant of (30) dispenses
with the special form of $q,p$ in the target. Let $F$ be
nonempty and $y\notin F$. Suppose $|Ft|=1$.
Put $l=\max\{\ell,\Delta+|t|\}$ and assume protection of
$p$ on $Qv$ through $B\ge(m-1)l+\Delta+|t|$.
For every $x$ there are $h$ words of length at most
$ml+\Delta$ sending $x$ to $y$ with their inverse sets of
$F$ pairwise disjoint. They may include empty inverse sets.

Use $(a,c)\in E_i$ when some $|r|\le(m-i)l+\Delta$ sends
$a$ to $y$ and $c$ into $F$. Keep the common word as before.
At each selected step record a test word $u$. The inputs
in $u^{-1}F$ must be disjoint from those of earlier tests,
and they all have the same position on the common word at
that step. Track this position as the mark. Discard it as
before when its pair with the root fails the relation test.

If $S$ is empty, route the current root to $y$ and take the
word so far including the route as $u$. Old marks cannot hit
$F$ under this route by the definition of $E_i$. Append $t$
to the common word and mark the unique point of $Ft$. The
whole step costs at most $l$. This works even if that point
also equals $yt$, in which case it is discarded immediately.

For a nonempty $S$ keep the merger step and the two-prefix
rule, charging $l$ for either. In the case $(z,p)\in E_{i+1}$
write $w$ for the common word through $s_0$, and choose a
witness $r$ sending $z$ to $y$ and $p$ into $F$.
Record $u=wr$ and mark $p$ on the common word $w$ without
appending $r$ to it. No other member of $Qv$ goes into
$F$ under $r$, by protection through $|r|+|t|$. Thus
$u^{-1}F=w^{-1}\{p\}$ and no old mark contributes. The
step count and disjointness follow as in (28).

### 12. Independent predecessors of a prescribed pair

Suppose $p\in Qv$ is present in $Qwv$ for every $|w|\le B$,
and protected on $Qv$ through $B$. Let $q\in Qv\setminus\{p\}$
and $x\in Q$. Fix any word $a$ with $x\in Qa$. Put
$b=\Delta+|v|$, $\ell=2n+|v|$, $m=2h-1$, where $h\ge1$,
and suppose
$$
                  L=|a|+(h+1)b+m\ell\le B .
$$
There are words $z,W$ and distinct $c_1,\ldots,c_h$ different
from $x$, all in $Qza$, satisfying
$$
 \begin{gathered}
    |z|\le(h+1)b,\qquad |W|\le m\ell,\\
    (xu_j,c_j u_j)=(q,p)\qquad (1\le j\le h,\quad |u_j|\le m\ell),\\
    Qza\cap u_j^{-1}\{p\}=\{c_j\},\\
    x,c_1,\ldots,c_h\text{ are present in }Qrza
                 \text{ for every }|r|\le B-L .
 \end{gathered}                                                    \tag{31}
$$
Each of $x,c_1,\ldots,c_h$ is protected on $Qza$ through $B-L$.
The single word $W$ carries these points to distinct positions
protected on $QzaW$ through the same horizon. More specifically
each $c_j$ goes to $p$ at a prefix $w_j$ of $W$ as in (30).

To prove this, first choose $u_j,w_j,W$ by (30), with $W$
the common word containing all checkpoints. If $y\in Qd$,
prepend to $d$ a word $vt$ of length at most $b$ with $ptd=y$.
This is possible by routing $p$ to a preimage of $y$ under $d$.
Such a choice persists under further prepends of total length
through $B$. At the end of $v$ the selected input passes through
$p\in Qv$ and is protected against all other positions there.

Start with $d=a$ and make this choice for $x$. For each $j$
in turn take any $c_j\in Qd\cap w_j^{-1}\{p\}$ and do the
same, updating $d$ after each prepend. The intersections are
nonempty since $|dw_j|\le L$ and $w_j$ ends in $v$.
The inverse sets are disjoint and miss $x$ by (30).
At the end $d=za$. For each chosen point, its remaining
suffix after the selecting $v$, even including $W$ or any
one $u_j$, costs at most $L$. All other output positions
have an origin different from $p$ at that cut. Protection
there proves all separation assertions, including uniqueness
in (31). Further prepends of length at most $B-L$ still
leave $p$ at the selecting cut. This proves (31).

[T-PAIR-FANS](../research/thm-pair-fans.md) gives many
independent **outputs** for a prescribed initial pair.
Equation (31) goes in the reverse direction for a prescribed
terminal pair with one required protected output. For example
put $a=v$ and $x=p$. On $Qv\setminus\{p\}$ draw $c\to q$
if $(p,c)$ can be taken to $(q,p)$ in at most $2h\ell$ letters.
Every vertex has at least $h$ in-neighbours independent through
$B-L$, and also at least $h$ out-neighbours independent through
$B-L$. Loops are allowed and count once in each direction.
For the second claim apply the forward theorem to $(c,p)$
with $i=h-1$ and route its common first coordinate to $p$
via $v$, costing at most $b$ more letters. The second
coordinates remain distinct and different from $p$.

By [T-POLYNOMIAL-RELATION](../research/thm-polynomial-relation.md)
on a subsequence under cubic delay $|v|\le n^{2-\xi}$ and
$B=n^{2-o(1)}$ for some fixed $\xi>0$ (decrease $\xi$ below
one if needed). Thus $h=\lfloor B/(10\ell)\rfloor=n^{\Omega(1)}$
works eventually with $L\le B/2$ when $a=v$. This gives
polynomially many partners in both directions. The argument
does not assert that the two lists intersect.

### 13. A law for one required fibre

Use [quadratic protection](../research/cor-quadratic-protection.md)
and (6). On a subsequence let $v,p$ satisfy
$$
  p\in Qzv,\qquad pz\notin (Qv\setminus\{p\})z
                     \qquad(|z|\le B),
  \qquad b=|v|+\Delta=o(n^2),\qquad 8b\le B\le H,                 \tag{32}
$$
where $B$ is a fixed positive multiple of $n^2$ rounded down.
Write $F=v^{-1}\{p\}$. The arguments below also work with
finite parameters satisfying the displayed inequalities, with
$|Z|=R\ge2$ independent through $H$. We only use $b=o(n^2)$
and the order of $B$ in the asymptotic applications.

For $T\ge1$ with $T\Delta+|v|\le B$ there is a law on $f$
of length at most $(T-1)\Delta$ satisfying
$$
       \Pr(xf\in F)\le\frac{1}{R d_T}
                                  \qquad(x\in Q).                 \tag{33}
$$
Indeed, for any nonnegative unit row $z$, use (8) with $Z$
and $z$. The longer word followed by $v$ is injective on $Z$.
Testing $F$ gives $\mathbb E z M_f b_F\le 1/(R d_T)$.
Here $b_F$ denotes the indicator column. Thus each $z$ admits
a single such $f$ in the stated budget, by the suffix length
in [L-SUFFIX-DOMINATION](../research/lem-suffix-domination.md).
Finite minimax gives (33).

Condition on $|f^{-1}F|\le 2n/(R d_T)$, an event of probability
at least $1/2$. The new bound in (33) is $2/(R d_T)$.
As long as a union of previously chosen sets has size less
than $R d_T/2$, the union bound gives a disjoint next set.
Consequently we get at least
$$
                 \left\lceil (R d_T)^2/(4n)\right\rceil           \tag{34}
$$
pairwise disjoint sets $f^{-1}F$, each of size at most
$2n/(R d_T)$. Each is a full fibre of $fv$ and meets every
image through $B-(T-1)\Delta$ by (32). For every fixed
$\tau>0$ small enough, $T=\lfloor\tau n\rfloor$ gives a linear
number of sets of bounded size. Their individual coalescing
words cost at most $\tau n^2+|v|$. The law need only control
this one target. It imposes no uniform pointwise estimate
at all other targets.

### 14. Which vertices have a partner

Let $D(a)$ be the set of nonisolated vertices in the graph
on $Y=Qa$ joining pairs mergeable within $b$ letters. Put
$s=|a|$ and suppose $s+b+\Delta\le B$. Then for every integer
$j$ in $[b,B-s-\Delta]$ we have the exact identities
$$
\begin{aligned}
 D(a)&=\{x\in Y:\exists y\in Y\setminus\{x\},\
                            \mu(x,y)\le j\}\\
     &=\{x\in Y:\exists |z|\le j,\ x\notin Qza\}.                 \tag{35}
\end{aligned}
$$
Here $\mu(x,y)$ is the shortest merger length. For the first
inclusion into the last set, take such a $y$ and route $p$
to a preimage of $y$ under $a$ by $t$ of length at most
$\Delta$. If $x\in Qvta$, then $ta$ and the merger take $p$
and a second point of $Qv$ to the same state in at most
$\Delta+s+j\le B$ letters. Hence $z=vt$ removes $x$.
In the other direction route $x$ to a member of $F$ by $t$
of length at most $\Delta$. Now $p\in Qzatv$, since
$|zat|\le B$. If $x$ was missing, some other point of $Y$
merges with it by $tv$, proving membership in $D(a)$.

In particular every point outside $D(a)$ is both required
under prepends and protected against other members of $Y$
through $B-s-\Delta$. For words with $|xgy|+b+\Delta\le B$,
$$
                 D(xgy)\subseteq D(x)gy\cap D(y).                 \tag{36}
$$
Indeed a pair witnessing membership on the left also lies
in $Qy$. Lift it through $gy$ to $Qx$. Its two origins can
merge within $|gy|+b$, so (35) applies at $x$. This works
even for a prescribed lift of either endpoint.

There is a size comparison independent of the degrees in
the graph. Let $b+T\Delta\le j\le B-s-\Delta$, $T\ge1$,
and let $E$ be a vertex cover at time $j$ on $Y$. Then
$$
                   |D(a)|\le \left(1+\frac{n}{R d_T}\right)|E|.   \tag{37}
$$
Put $S=Y\setminus E$ and $W=D(a)\cap S$. We may assume
$W\ne\varnothing$, hence $E\ne\varnothing$. Use (8) with
$Z,E$. For every fixed $|t|\le\Delta$, the random suffix $f$
satisfies
$$
      \mathbb E\,\mathbf1_E M_{ft} b_F\le |E|/(R d_T),
$$
since the comparison word followed by $tv$ is injective on $Z$.
Choose a largest atom of $\mathbb E\,\mathbf1_W M_f$ and
route that atom into $F$ by a fixed such $t$. The number of
inputs in $W$ reaching $p$ under $ftv$ is at most one in every
realization, by independence of $S$ through $j$. Its expectation
is at least $|W|/n$.

In each realization where $x\in W$ hits $p$, (35) gives
$|z|\le b$ with $x\notin Qza$. Yet $p\in Qzaftv$ by
$|zaft|\le b+s+T\Delta+\Delta\le B$ when
$b+T\Delta\le j\le B-s-\Delta$. A second supplier in $Y$
therefore hits $p$ and must belong to $E$. Comparing
expectations yields $|W|\le n|E|/(R d_T)$ as asserted.
The word $z$ can depend on the realization. The route $t$
was fixed before sampling.

For fixed $0<\gamma$ sufficiently small, $s\le B/4$ and
$j=\lfloor\gamma n^2\rfloor$ one can take $T=\lfloor\gamma n/2\rfloor$.
Use the endpoints of a maximum matching for $E$. By (35)–(37),
$$
           2\nu_\gamma(Qa)\le |D(a)|
                          \le O_\gamma(\nu_\gamma(Qa)).            \tag{38}
$$
In particular all these matching sizes are comparable on
the same image, with constants depending on the fixed times.

### 15. A product for the number of nonisolated vertices

Write $m(a)=|D(a)|$ locally. For $|x|+T\Delta+|y|\le B/2$
some $|g|\le T\Delta$ satisfies
$$
                    m(xgy)\le \frac{m(x)m(y)}{R d_T}.             \tag{39}
$$
Use (36) and bound the size of its right side by the number
of inputs from $D(x)$ reaching $D(y)$ under $gy$. If $m(x)>0$,
use (8) with $Z,D(x)$ and take $g$ to be the random suffix.
The comparison word followed by $y$ is injective on $Z$.
This gives the stated bound in expectation. For $m(x)=0$
use (36) directly.

For $|a|\le B/2$ we also have
$$
             m(a)\ge B/(4b)
               \qquad(n+|v|+\Delta\le B/4).                       \tag{40}
$$
First, $m(d)>0$ whenever $|d|\le 3B/4$. Otherwise for every
$|t|\le n$ we have $|t|+|v|\le B-|d|-\Delta$. The count from
$Qd$ into $F$ by $t$ is one by (32) and (35).
The set $F$ is nonempty and proper because
$|Qv|\ge R\ge2$. This contradicts
[L-INCIDENCE](../research/lem-incidence.md).
Now take any $x\in D(d)$, route $x$ into $F$ by $t$ of cost
at most $\Delta$, and append $tv$. The point $p$ is isolated
in $Qdtv\subseteq Qv$ by (32). Thus (36) gives
$m(dtv)\le m(d)-1$ whenever $|dtv|\le 3B/4$.
Starting from $a$ we have room for $\lfloor B/(4b)\rfloor$
steps and a nonempty final set, proving (40).

In the asymptotic setting put
$$
     \Lambda=1+\log(1+nb/B),\qquad
     U=\min\{n,B/(\Delta\Lambda)\}.
$$
For every fixed $\gamma>0$ there are constants $c,C>0$ with
$$
          \nu_\gamma(Qa)\ \ge\
            c U\exp(-C s\Lambda/B)
                 \qquad(s=|a|\le B/16).                           \tag{41}
$$
Take $T=\lceil B/(16\Delta\Lambda)\rceil$ and
$k=\lfloor B/(2(s+T\Delta))\rfloor$. For large $n$ this
gives $k\ge1$, $1/k=O(s/B+1/\Lambda)$ and $R d_T=\Omega(U)$.
Concatenate $k$ copies of $a$, using (39) at the joins.
The final word has length at most $B/2$. By (40),
$$
          B/(4b)\le m(a)^k/(R d_T)^{k-1}.
$$
Rearrange using $\log(4b R d_T/B)\le O(\Lambda)$.
Apply (38) at a sufficiently small
fixed scale at most $\gamma$ and use monotonicity. This proves
(41), including the case $k=1$.

Since $\Lambda=O(\log n)$ and $\Delta<n$, the lower bound
is $\Omega(n/\log n)$ at every fixed multiple of
$n^2/\log n$. At $s=o(n^2)$ it is $n/(\log n)\cdot
\exp(-o(\log n))$ or better. The fixed-time comparison (38)
removes the square loss in the conversion from nonisolated
vertices to matching size in
[Part 10](pr-41.md#multiplying-vertex-weights-along-one-word).
The present argument uses (32), hence a stronger hypothesis
than the finite result of that part.

### 16. Keeping only columns with at least three entries

There is another way to obtain the order $n/\log n$ for
pairs at small enough multiples of $n^2/\log n$. Apply
[T-COMMON-PREFIX](../research/thm-common-prefix.md) to the
coalescing target $F$ of (32), with a vertex cover as
the exceptional set and (8) to bound its mean contribution.
For triples we need to retain the effect of earlier
restrictions. A pair can have many preimages if one just
pulls the equation back to the original ground set.

For $j\ge b$ and $Y=Qa$ let $\mathcal U_j(Y)$ consist of
$$
        U_w(Y)=Y\cap w^{-1}F,\qquad |w|+|v|\le j.
$$
Let $\nu^{(3)}_j(Y)$ count the maximum number of pairwise
disjoint triples, each contained in one such set. Extend (32)
by $n+|v|+\Delta\le B/4$. Take positive integers $k,T$ with
$$
        L=s+k(s+T\Delta)\le B/2,\qquad L+n+|v|\le j,
                      \qquad s=|a|.                              \tag{42}
$$
For every $E\subseteq Y$ with
$|U\setminus E|\le 2$ for all $U\in\mathcal U_j(Y)$ we have
$$
           \frac{B}{4b}\ \le\
             (|Y|+1)\left(\frac{|E|}{R d_T}\right)^k .             \tag{43}
$$

**Restriction.** Take $r\le |Y|+1$ tests $w_i$ of length at
most $n$ and real coefficients $\lambda_i$ by
[L-INCIDENCE](../research/lem-incidence.md), so
$$
        \sum_i\lambda_i\mathbf1_{U_{w_i}(Y)}=0,\qquad
        \sum_i\lambda_i\ne0.
$$
Keep these very same coefficients and words. For every $d$
ending in $a$ with $|d|\le 3B/4$, restrict the relation to
$Qd\subseteq Y$. All tests stay nonempty by (32). Any singleton
test $\{x\}$ has $x$ isolated on $Qd$ through $n+|v|$.
Indeed if $x$ had a partner there, (35) would remove $x$
by a prepend of length at most $b$. This would empty the
test, contradicting (32) since $b+|d|+n\le B$.
Thus every other test through $x$ is that same singleton.
If all tests had size one or two we could give singleton
points weight one and all other points weight $1/2$, reading
one on every column. This contradicts the restricted relation.

Let $N(d)$ count indices of tests with at least three entries
on $Qd$, with repetitions. Under prepending, this number
never increases. At $|d|\le B/2$,
$$
                            N(d)\ge B/(4b).                        \tag{44}
$$
Indeed, choose a point in any current test of size at least
three. Prepend $vt$, $|t|\le\Delta$, routing $p$ to a
preimage of that point under the current word. This leaves
only the chosen point in that test. Any other one would give
a merger at $p$ under $tdw_i v$ within $B$, where $d$ denotes
the word before the prepend. There is room for
$\lfloor B/(4b)\rfloor$ such steps before $3B/4$, and there
must still be at least one large test at the end. This is
the selection step of
[P-FIBRE-SEPARATORS](../research/prop-fibre-separators.md)
applied to the fixed terms of the relation.

**A common prepend.** In particular $E\ne\varnothing$. Use
(8) with $Z,E$ and let $f$ denote the random suffix. Start
at $d=a$ and replace $d$ by $afd$ at each of $k$ steps.
The images are nested. For a given $d$ at a step, each
test surviving with at least three entries on $Qafd=Yfd$
requires at least three distinct inputs in $Y$ reaching
$F$ under $fdw_i$. By (42) one of those inputs is in $E$.
The comparison word followed by $dw_i v$ is within $H$
and injective on $Z$ because $|d|+T\Delta\le L$ and
$L+n+|v|\le 3B/4$. Thus
$$
        \Pr(|U_{w_i}(Qafd)|\ge3)
          \le \mathbb E\,\mathbf1_E M_{fdw_i} b_F
          \le |E|/(R d_T).
$$
Here the bound $L+n+|v|\le 3B/4$ follows from the separate
length assumptions, regardless of $j$. Indices already
below three have survival probability zero. Choose one $f$
with $N(afd)\le N(d)|E|/(R d_T)$ and iterate. The final
length is at most $L$. Comparing with (44) proves (43).

The endpoints of a maximal disjoint packing of triples give
such an $E$. Thus
$$
       \nu^{(3)}_j(Y)\ge
                \frac{R d_T}{3}
                   \left(\frac{B}{4b(|Y|+1)}\right)^{1/k}.        \tag{45}
$$
For every fixed $\gamma>0$, (41) holds also for
$\nu^{(3)}_{\lfloor\gamma n^2\rfloor}(Y)$, with constants and
the allowed positive quadratic upper bound on $s$ depending
on $\gamma$. Indeed take $A=\min(B,\lfloor\gamma n^2\rfloor)$,
$s\le A/32$, $T=\lceil A/(32\Delta\Lambda)\rceil$ and
$k=\lfloor A/(4(s+T\Delta))\rfloor$. Then $L\le A/2$ and
$n+|v|=o(A)$, so (42) holds. As in Section 15,
$R d_T=\Omega_\gamma(U)$ and $1/k=O_\gamma(s/B+1/\Lambda)$.
The claim follows on substitution. In particular
$$
    \nu^{(3)}_{\lfloor\gamma n^2\rfloor}(Qa)=\Omega(n/\log n)
                       \qquad (|a|=O(n^2/\log n)).               \tag{46}
$$
The three points of a triple all map to $p$ by one $wv$.
This need not be the same word for distinct triples.

There is a complementary conclusion when a triple cover
$E$ is small. For any $j$ in the range of (37), even
without (42), we have
$$
 \#\{x\in Y:\text{no member of }\mathcal U_j(Y)
                \text{ of size at most two contains }x\}
           \le \left(1+\frac{2n}{R d_T}\right)|E| .               \tag{47}
$$
Take $W$ to be the counted set outside $E$. Use exactly
the law and fixed route of (37). At most two points of $W$
hit $p$ under $ftv$. Whenever one does, the test has size
at least three and an input of $E$ hits too. Comparing
expected counts gives (47). If $E$ is empty the conclusion
follows by routing any one point into $F$. By (35) a vertex
of $D(a)$ cannot lie in a singleton test in this range.
Thus all but $O_\gamma(|E|)$ of the nonisolated vertices
belong to required pairs at a small fixed quadratic time.
Each pair meets every $Qza$ for $|z|\le B-s-j$.

### 17. Triple packings for each prescribed target

The terminal cost $B/(4b)$ in (43) used (32). With a
terminal cost of one the argument uses only incidence,
the antichain and a mass bound. In particular we need no
coalescing word for the target.

Let $A\subsetneq Q$ be nonempty. Take integers $s=|a|$,
$T,k\ge1$, $L=s+k(s+T\Delta)$ and $J\ge L+n$.
Suppose that for all $d$ ending in $a$ of length at most
$L$, the sets $Qd\cap w^{-1}A$ for $|w|\le n$ are nonempty
and their distinct values form an antichain. Suppose some
nonnegative row $x$ of mass $n$ satisfies $x M_w b_A\le M$
for $|w|\le J$. Write $Y=Qa$. Let $\mathcal V$ be the triples
in $Y$ sent into $A$ by any one word of length at most $J$.
For **every fractional vertex cover** $z\ge0$ of $\mathcal V$
we have
$$
                       z(Y)\ge
            \frac{n d_T}{M} (|Y|+1)^{-1/k}.                       \tag{48}
$$
Here $\sum_{i\in V}z_i\ge1$ is required for every
$V\in\mathcal V$. Extend the row by zero off $Y$.

Indeed start with an inconsistent relation on $Y$ as before,
now using $A$. If all its restrictions on $Qd$ had size at
most two, every singleton would be disjoint from every
distinct test by the antichain. The weights $1,1/2$ again
give a contradiction. Thus $N(d)\ge1$ for every $d$ under
consideration, and $z(Y)>0$. Use the row version of (8) with
$x,z$ instead of $\mathbf1_Z,\mathbf1_E$. An index surviving
the prepend $af$ with three distinct entries requires three
distinct members of $Y$ in $(fdw_i)^{-1}A$. Hence
$$
       1\le z M_{fdw_i} b_A
                        \qquad\text{on survival}.
$$
The expectation on the right is at most $M z(Y)/(n d_T)$
since the comparison word followed by $dw_i$ fits through
$L+n\le J$. Iteration as in (43) gives (48).

By [P-INVERSE-MASS](../research/prop-inverse-mass.md), for each
fixed $0<\epsilon<\alpha$ there are a single partition and at
least $(\alpha-\epsilon)n$ of its fibres $A$ for which (48)
holds with common $J=\lfloor\tau n^2\rfloor$ and $M=O(1)$,
where $\tau>0$ is sufficiently small. In particular the
antichain hypothesis uses the restriction to $Qd$, with
$|d|+2n$ within the window in that proposition. For every fixed
$K$ and $s\le K n^2/\log n$ take
$T=\lceil J/(8\Delta\log n)\rceil$ and
$k=\lfloor J/(2(s+T\Delta))\rfloor$. These give $L+n\le J$,
$k=\Omega_K(\log n)$ and
$$
                n d_T=\Omega\big(\min(n,n^2/(\Delta\log n))\big).
$$
The endpoints of a maximal triple packing form a vertex cover.
Thus on **each** such image and for **each** of these prescribed
targets there are $\Omega_K(\min(n,n^2/(\Delta\log n)))$
disjoint triples sent into that target, with a separate word
allowed for each triple. Unlike (46), this last assertion
does not require the three terminal points to be equal.

### 18. Charging the loss before a triple packing

Here we use the two-representative argument of
[Su, Sections 2–5](https://hexagonmath.org/pdf/2612.08625v1#page=2),
in the setting of [Part 9, Section 2](pr-41.md#2-the-two-representative-argument).
There is a fixed $\lambda>0$ such that for each fixed $K$,
eventually
$$
         |Qq\cap w^{-1}F|\ge3
                   \qquad (|q|\le Kn,\ |w|\le\lambda n^2).         \tag{49}
$$
We detail the budget modification. In that argument choose
$h,L$ as in [Part 9, Section 1](pr-41.md#1-short-coalescence-of-a-required-set)
with $h+L\le B/2$ and $L$ a fixed positive multiple of $n^2$
rounded down. Choose $\lambda$ with $\lambda n^2+|v|\le L/8$.
For the tested set $w^{-1}F$ we have requiredness through
$h+L$ by (32), and coalescence by $wv$. Use $v$ itself
to hold any prescribed point after a route. This costs at
most $b=o(n^2)$ independently of $w$. Thus the sparse
initial image there can still be chosen by minimizing
length plus $\lceil\sqrt b\rceil$ times rank. A prepend
holding one prescribed point still removes at most
$\sqrt b=o(n)$ outputs.

The separate coalescence cost $|wv|$ occurs only in showing
that at most one old endpoint hits the tested set under the
next operation $uq$, $|u|\le n$. The entire word including
that operation has length at most $o(n^2)+L/8$. Even after
adding $|wv|$ the sum is below the conflict time $T\ge L/3$
in that proof. All other arguments use the shorter holding
cost and requiredness. This proves (49) by the same
contradiction along any violating subsequence. In particular
$\lambda$ is independent of $K$, although the number of gains
in the two-representative proof depends on $K$.

Let $C(h)$ denote [fibre capacity](../research/lem-fibre-capacity.md)
at length $h$. Write $X=Qq$, $Y=Xa$ and $\ell=|X|-|Y|$.
For any integer $T\ge1$ with $|a|+T\Delta\le\lambda n^2$ put
$j=T\Delta+|v|$. Then
$$
                \ell+3\nu^{(3)}_j(Y)\ge C(j)d_T.                  \tag{50}
$$
In fact we can replace $3\nu^{(3)}_j(Y)$ by the mass of
any fractional cover $z$ of the triples in Section 16 on $Y$.
Put $e=\mathbf1_X M_a-\mathbf1_Y\ge0$.
For every $|f|\le T\Delta$ there are at least three inputs
from $X$ reaching $F$ under $af$, by (49). If they have
three distinct positions after $a$, their positions have
$z$-mass at least one. Otherwise $e$ contributes at least
one on the test. Consequently
$$
                       (e+z)M_f b_F\ge1 .
$$
Apply the row form of (8) with first row a maximizer for
$C(j)$, second row $e+z$. The first row has at most unit
mass on $F$ after the comparison word because $F$ is a
fibre of $v$. This gives $\ell+z(Y)\ge C(j)d_T$.
Use the endpoints of a maximal packing for (50).

For any fixed $\gamma>0$ and $|a|\le\lambda n^2/2$, take
$T=\lfloor c n\rfloor$ with $c>0$ sufficiently small that
$j\le\min(H,\gamma n^2)$ and (50) applies. Then $C(j)\ge R$
and $d_T$ is bounded away from zero. This gives a **linear**
packing when $\ell=o(n)$, in particular on $Qq$ for every
$|q|\le Kn$ by taking $a$ empty. These triples also lie
in $Qa$. More generally if $b_*=m$ in
[D-RESET-SCALES](../research/def-reset-scales.md), then for
every $|a|=o(n^2)$ the packing on $Qa$ is linear. Choose
$K$ fixed and $q$ of length at most $Kn$ with
$|Qq|/n$ within a sufficiently small fixed tolerance of
$m$. Since $|Qqa|/n\ge m-o(1)$, the loss can be taken
smaller than half the right side of (50).

There is also a direct count for pairs. If $s=|a|\le
\lambda n^2/2$, each $x\in Qa\setminus D(a)$ has at least
three preimages in $X$ under $a$. Indeed route $x$ into
$F$ by $t$ of cost at most $\Delta$. Only $x$ in $Qa$
reaches $F$ under $t$ by the definition of $D(a)$, and
(49) applies to $at$. Thus
$$
                    \ell\ge2\big(|Qa|-|D(a)|\big).                \tag{51}
$$
For $|a|=o(n^2)$ this gives
$|D(a)|/n\ge(3m-b_*)/2-o(1)$ by first fixing $K$, minimizing
at $Kn$ and then letting $K$ increase. Hence $b_*<3m$
already forces a linear matching on all subquadratic images
at each fixed positive quadratic merger budget, by (38).

Finally apply (49) with $|q|+T\Delta+|v|\le h$ and
$T\Delta\le\lambda n^2$. For an optimizer $x$ of mass
$C(h)$ we have $xM_q\le\mathbf1_X$. Each test $f^{-1}F$,
$|f|\le T\Delta$, reads at most one on $xM_q$ and at least
three on $\mathbf1_X$. Apply (8) to $x,\mathbf1_X-xM_q$
and test $F$ again. This yields
$$
                  |Qq|\ge (1+2d_T) C(h).                          \tag{52}
$$
In particular, for each fixed $t>0$ there is $\epsilon_t>0$
such that
$$
           b_*\ge (1+\epsilon_t)
                    \limsup_n C(\lfloor tn^2\rfloor)/n .
$$
Take $T=\lfloor c_t n\rfloor$ for a sufficiently small
constant $c_t>0$ and minimize over $|q|\le Kn$ before
taking the infimum over fixed $K$. If $\Delta=o(n)$,
take $T/n\to\infty$ with $T\Delta=o(n^2)$ to obtain
$$
     b_*\ge 3 C_0,\qquad
     C_0=\lim_{t\downarrow0}\limsup_n C(\lfloor tn^2\rfloor)/n .
                                                                    \tag{53}
$$
The outer limit exists by monotonicity. Compare
[T-THIRD-CAPACITY](../research/thm-third-capacity.md),
which works at general starting lengths $s$ with
$(s+n\Delta)\log n=o(h)$. Here the starting length is
linear, and (52) uses the two-representative argument to
avoid the logarithm in the diameter cost.

### 19. Preserving the three inputs under two other words

Equation (49) has the following stronger form, with the same
$\lambda$. For each fixed $K$, eventually for all
$|q|\le Kn$ and $|w|\le\lambda n^2$,
$$
 \begin{gathered}
       U=Qq\cap w^{-1}F\quad\text{cannot be covered by two
       fibres of words of length at most }Kn .                    \tag{54}
 \end{gathered}
$$
The words of the two fibres may differ. Consequently any
three-point $U$ in this assertion remains injective under
**every** word of length at most $Kn$.

Here is the modification of the
[two-representative proof](pr-41.md#2-the-two-representative-argument).
We retain its conflicts between blocks of initial labels
and the separate length budgets of Section 18. Suppose that
$U=U_1\sqcup U_2$ and that $h_e$ of length at most $Kn$
maps $U_e$ to at most one point, for $e=1,2$. One obtains
such a partition from a cover by assigning the intersection
to one part. Empty parts are allowed.

At a step with word $z$ and old endpoints $S$, first choose
$|u|\le n$ such that $Suq$ misses $w^{-1}F$. Indeed at most
one old endpoint can hit this set under any $uq$, by the
coalescence cost $|wv|$ as in Section 18. The test
$(qw)^{-1}F$ is nonempty by (32), and proper since $qwv$
cannot be a reset by (6). Apply
[L-INCIDENCE](../research/lem-incidence.md) if $S$ is nonempty.
At $z'=zuq$ consider the two **entire** blocks
$$
                      D_e=(z')^{-1}U_e,\qquad e=1,2 .
$$
All histories in the conflict test hold their union, since
$z'$ ends in $q$ and $w^{-1}F$ is required. If an old block
$I$ is joined to $D_1$ and an old block $J$ is joined to
$D_2$, a history holding $I$ excludes $D_1$. It therefore
holds $D_2$ and excludes $J$. The reverse implication gives
a forbidden join between $I$ and $J$, including the case
$I=J$. Thus some nonempty $D_e$ is unrelated to every old
block. If there are no old blocks, nonemptiness of the union
suffices.

**Only now** append $h_e$. The new block $D_e$ has a single
endpoint after $z'h_e$. This endpoint is distinct from all
the old ones, since a coincidence would coalesce two unrelated
blocks within the conflict time. The same applies to two old
endpoints. Keep $D_e$ as the new block. No exclusion is
needed for the unchosen branch.

The increase in length per gain is at most $(2K+1)n$.
Take the constant $\theta>0$ of that proof small enough
that $\lfloor\theta n\rfloor(2K+1)n\le L/8$. The selection
of the conflict interval, the lift of disjoint endpoint pairs
and the triangle removal argument are unchanged. They use
only that each block maps to its one endpoint at the time
it is added, that the blocks remain unrelated and that the
total length of the gains stays within $L/8$. This proves
(54). For a three-point trace, merging any pair would give
a cover by the merging fibre and the remaining singleton.

For arbitrary $|h_1|,|h_2|\le Kn$, the set $U$ therefore
contains a triple on which **both** $h_1$ and $h_2$ are
injective. Form the bipartite graph with edges
$(x h_1,x h_2)$ for $x\in U$ on two copies of $Q$.
A vertex cover of size at most two contradicts (54). By
the bipartite matching theorem there is a matching of size
three, and one input for each matched edge gives the triple.

Fix $h_1,h_2$ before choosing the packing. With $X=Qq$,
$T\Delta\le\lambda n^2$, $j=T\Delta+|v|$, let $\mathcal T$
consist of triples on $X$ sent to $p$ by some $fv$,
$|f|\le T\Delta$, and kept injective by both $h_i$.
Every fractional vertex cover $z$ of $\mathcal T$ satisfies
$$
                          z(X)\ge C(j)d_T .                       \tag{55}
$$
Indeed the bipartite argument gives $z M_f b_F\ge1$ for
each such $f$. Apply (8) as in (50). Thus for every fixed
$\gamma>0$ there are $\Omega_\gamma(n)$ disjoint triples
with these two further injectivity conditions and merger
cost at most $\gamma n^2$. The injectivity assertion applies
within each triple. It need not hold on the union.

### 20. Testing two fibres through one protected point

This is a finite statement. Assume only
[the separation condition (AG1)](../research/thm-pair-fans.md)
on $p\in Qv$ through $B$, in a strongly connected
synchronizing automaton. Put $\ell=2n+|v|$. Given states
$a,q$ and at most $h\ge1$ companions $c$ with
$\mu(a,c)>H$, let $F\subseteq Q$ and $d\ge0$. Suppose
$$
                \{y\in F:\mu(q,y)>d\}\subseteq D_1\cup D_2,
        \qquad |D_i t_i|\le1,\quad |t_i|\le d .                   \tag{56}
$$
Here $\mu(q,q)=0$. If
$$
       L=\lfloor 10000 h^{5/3}\ell\rfloor,\qquad
                      L+d\le H\le B,
$$
then some word of length at most $L$ sends $a$ to $q$
and all companions outside $F$. In particular this holds
when $|Ft\setminus\{qt\}|\le2$ with $d=|t|$. The point
$p$ and its protection may have no connection to $F,t,q$.

The issue in [T-TWO-REMAINING-OUTPUTS](../research/thm-two-remaining-outputs.md)
is that the representatives in
[L-ALIGN-TESTS](../research/lem-align-tests.md) must retain
the readings used by the cover. Change those readings
**before** aligning. For each nonempty $D_i$ append to
$t_i$ a route to a preimage of $p$ under $v$ and then $v$.
Write $g_i$ for the resulting word and omit empty parts.
Use the column
$$
                b=\sum_i M_{g_i} b_{\{p\}},\qquad
                         |g_i|\le d+\Delta+|v| .                   \tag{57}
$$
Overlaps count twice. At any independent set, each term
reads at most one position after any test within the
remaining budget, provided one reserves $d+\Delta+|v|$
letters. Furthermore each reading is a test of
$v^{-1}\{p\}$ after a further word. These are exactly
the readings that can be preserved using $v$ alone.

For details put $R_0=L-\Delta-|v|$ and assume failure.
At $x=a$ the indicator $z$ of the companions satisfies
$$
           zM_w b\ge1\qquad (xw=q,\quad |w|\le R_0).             \tag{58}
$$
Indeed an actual hit must have merge time greater than
$d$ from $q$ by $R_0+d\le H$. Move the first state and
the row by a common word making the companions independent
with the first state, as in
[T-ONE-REMAINING-OUTPUT](../research/thm-one-remaining-output.md).
This takes at most $h\ell$ letters. Keep a single indicator
for coincident positions. This preserves (58) for the
remaining allowance since $b$ has nonnegative integral
entries. Throughout, subtract the maximum spent length
from $R_0$ to give $R$. Keep independence through
$R+d+\Delta+|v|$.

For a nonempty half-integral cover $z$ with entries in
$\{0,1/2,1\}$ satisfying (58) at $x,R$, apply the two
prefixes of T-ONE-REMAINING-OUTPUT at $x$ on its support.
Their first images agree and exactly one support image
contains $p$. Mark $p$ and apply L-ALIGN-TESTS with
word $v$, target $v^{-1}\{p\}$, and the two positive
weights as colours. The prefixes and alignment together
cost at most $m\ell$ if the resulting representatives
differ at $m\ge1$ positions. Both representatives satisfy
(58) with the new common first state and allowance, by
(57) and preservation on **all** further inverse tests.
The union with the first state has the required independence.

Each remaining test now reads a multiset of size at most
two on this union of companion supports. Apply
[L-HALF-COVER-COST](../research/lem-half-cover-cost.md) with
$N=h$. A repeated position causes no problem. Both input
values there are at least $1/2$, and either rounding
keeps at least $1/2$. We get another cover with potential
decreased by at least $m/(2000 h^{2/3})$.

The initial potential is at most $3h/2$, so the support
size stays at most $3h$ and the sum of completed $m$'s
is at most $3000h^{5/3}$. The preliminary word, all
completed steps, another prefix pair and a full alignment
of two sets of size at most $3h$ fit in
$(h+3000 h^{5/3}+1+6h)\ell$, leaving at least $\Delta$
in $R_0$. Thus a route to $q$ excludes an empty cover
at every stage. Indefinite strict decrease by the stated
amount is impossible. This proves the assertion.

### 21. Separating several candidates in one round

Keep (AG1) and $\ell$ from Section 20. Label a nonempty
set $S$ of at most $h$ positions, independent through
$H\le B$, by points of a metric space with designated
zero. A list of images of $S$ gives each position in
their union a *signature*, the list of labels there
with zero for absence. Use the maximum metric on lists.

Let $m\ge1$ and $g\ge2$ be integers with $g^m>h$. Put
$N=m\binom g2$ and suppose $2Nh\ell\le H$. If some
label has distance greater than $4(m+1)\delta$ from zero,
$\delta\ge0$, there are at most $1+N$ images by words
of length at most $l\le2Nh\ell$ with union independent
through $H-l$, and a position $x$ in the first image with
$$
 \begin{aligned}
  \operatorname{dist}(\sigma(x),\sigma(y))&>\delta
                   &&\text{for all other positions in the union},\\
  \operatorname{dist}(\sigma_1(x),0)&>3(m+1)\delta .              \tag{59}
 \end{aligned}
$$
The number of rounds controls the necessary label
separation. The number of comparisons controls the word
length. We adapt [L-SEPARATE-SIGNATURE](../research/lem-separate-signature.md).

**One comparison.** Keep the first image as the reference,
initially $S$. Fix two distinct positions $u,y$ in it.
Use [L-SWITCH-INTERVAL](../research/lem-switch-interval.md)
with root $u$, mandatory set $\{y\}$ and extra set the
rest of the **reference alone**, excluding $u,y$. This
gives $s_1,s_0$ ending in $v$ with $us_1=us_0$, $ys_1=p$
and $p$ absent from the reference sent along $s_0$. Indeed
$us_0\ne p$ by independence on $s_1$.

Extend every old image by $s_1$ and add just the reference
extended by $s_0$. Make the union independent by routing
the at most $h$ added positions successively through $p$
as in Section 20, applying the same routes to all images.
In the new coordinate $u$ keeps its reference label and
$y$ gets zero. The first assertion uses the common image
of $u$ and independence of the added image. The second
uses protection at $p$ on $Qv$. Old signatures on the old
union persist by its independence. The whole comparison
costs at most $2h\ell$ including the longer branch.

**One round.** Start with the position of the large
label as centre, and all reference positions as candidates.
At the start of a round take the centre and up to $g-1$
other positions whose signatures are within $\delta$ of
its signature, taking all of them if fewer. They are
in the reference since its entry at the centre is far
from zero. Compare each unordered pair of the chosen
positions as above. Their signatures now have pairwise
distance greater than $2(m+1)\delta$. In fact every chosen
position is within at most $m$ successive changes of size
$\delta$ in the reference label from the initial centre.
Its reference label is therefore farther than
$3(m+1)\delta$ from zero.

If fewer than $g$ positions were chosen, the old centre
is now isolated as required. The old distances have not
decreased and positions outside the reference cannot
be close. Otherwise, for each of the $g$ positions take
the current candidates within $(m+1)\delta$ of it on the
coordinates added in this round. These $g$ sets are
disjoint. Retain a smallest one and make its defining
position the new centre. It belongs to the retained set.
Indeed on every earlier block of coordinates a prospective
centre is within $m\delta$ of the centre chosen on that
block, by the triangle inequality. This also proves that
all close positions considered at the start of each
round are still candidates. Previously imposed restrictions
are on fixed coordinates and do not change.

Each full round divides the candidate count by at least
$g$, so $m$ full rounds would leave fewer than one
candidate. At most $N$ comparisons suffice. This proves
(59). In particular the binary choice now costs
$O(h\log(2h)\ell)$ even when the union has grown much
larger than one reference image.

### 22. Three outputs with an arbitrary common reading

For $P\subseteq Q$ write $i_d(P)$ for the largest size
of a subset independent through $d$. In particular
$i_d(P)\le |Pt|$ if $|t|\le d$. Assume (AG1) as in
Section 20, $\varnothing\ne P\subsetneq Q$ and
$i_d(P)\le3$. Let $y$ be a real row, $|c|\ge c_0>0$,
$|E|\le h$, $h\ge1$, and suppose that for every $|w|\le H$
$$
 \left|y M_w b_P-c\right|\le\epsilon,\qquad
 \sum_{i\in w^{-1}P\setminus E}
            \operatorname{dist}(y_i,\mathbb Z)\le\eta .            \tag{60}
$$
For integers $m\ge1$, $g\ge2$, $g^m>2h$, put
$A=1+m\binom g2$, $L=30Ah\ell$, $\epsilon_0=\epsilon+\eta$,
$\theta=\min(1,c_0)$. Then it is impossible to have
$$
            L\le H,\qquad L+d\le B,\qquad
                  1000(m+1)\epsilon_0<\theta .                     \tag{61}
$$
This extends [T-THREE-RESIDUES](../research/thm-three-residues.md).
We first remove dependence on the value of $c$ modulo one.

**Taking a difference.** Assume (61). Round $y$ outside
$E$ to nearest integers to obtain $z$. The first error in
(60) is now at most $\epsilon_0$. Route the exceptional
positions through $p$ as in Section 20, using one word
$s$ of length at most $h\ell$. Label $S=Es$ by the
corresponding entries of $zM_s$ in $\mathbb R/\mathbb Z$.
Every other entry is integral. Any test through $n$
reads at most three members of $S$, by independence
through the test length plus $d$.

Some label has distance greater than $\theta/10$ from
zero. Otherwise round the row $zM_s$ to nearest integers.
Every test through $n$ reads an integer within
$3\theta/10+\epsilon_0$ of $c$. There is at most one such
integer and it is nonzero. This contradicts
[L-INCIDENCE](../research/lem-incidence.md).

Route a position of large label to $p$ by a word ending
in $v$. In a second image of $S$ avoid $p$ by a word
ending in $v$ of length at most $n+|v|$. Indeed $v$ cannot
reset, since appending a route outside $P$ contradicts
(60). Each test of $v^{-1}\{p\}$ through $n$ reads at
most one member of $S$, so L-INCIDENCE gives the required
avoidance. Make the two images jointly independent by
the common routes of Section 21. At the image of $p$
the large label and the absence both persist. Subtract
the second list of labels from the first on the union,
using zero for absence. This gives a labelled set of
size at most $2h$ with a label farther than $\theta/10$
from zero. The cost so far, including $s$, is at most
$3h\ell$. Each further test in budget reads a sum at
distance at most $2\epsilon_0$ from zero, since the two
readings of $z$ were within $\epsilon_0$ of the same $c$.

**Isolating a possible partner.** Apply (59) with
$\delta=4\epsilon_0$ to this difference. The cost is at
most $4(A-1)h\ell$. On the resulting independent union
$U$, $|U|\le2Ah$, every remaining test has
$$
       \operatorname{dist}\left(
          \sum_{u\in U\cap w^{-1}P}\sigma(u),0\right)
                                             \le2\epsilon_0 .     \tag{62}
$$
Each coordinate uses one further word on the difference
and hence two original tests. The errors do not add over
coordinates. Use $x$ from (59). If no other $b\in U$
satisfies $\operatorname{dist}(\sigma(x)+\sigma(b),0)
\le2\epsilon_0$, take $a=x$. Otherwise take $a=b$ for
one such $b$. In both cases $\sigma(a)$ is farther than
$2\epsilon_0$ from zero. Thus every test reading $a$
reads another position of $U$. In the first case it
must read at least two others. In the second, if it
reads only one other, that position must be $x$ by
(59) and the triangle inequality.

**Deleting positions.** Fix $q\in P$. We detail the
adaptation of [T-SINGLETON-PARTNERS](../research/thm-singleton-partners.md)
to $i_d(P)\le3$. In the second case above use a switch
at $a$ with mandatory set $\{x\}$ and all other companions
as extra set. On the main branch $x$ goes to $p$, on
the alternative no companion does. Adjoin the alternative
companions and stabilize the union by common routes.
Any later test sending the common first state to $q$
and reading only the indicated companion on the main
branch must have a further hit on the alternative branch,
different by protection at $p$. Thus at least two
companions in the union are read. In the first case we
already have this property.

The cost of this preparation is at most $2|U|\ell$ and
there are at most $2|U|$ companions. While two hits
are compulsory, use the two prefixes on the entire
companion set and the first state. The common first
image is the same, and $p$ occurs only on the first
branch. No remaining test sending the first image to $q$
can read $p$. Otherwise $q$, the image of $p$ and the
two hits on the second branch would be four positions
in $P$ independent through $d$. This uses independence
on the second branch and protection at $p$ across the
branches, with $d$ letters still reserved. Keep the
first branch and delete $p$. The two-hit condition
persists, so after at most $2|U|\ell$ letters a route
to $q$ gives a contradiction. All uses of (62) or its
consequences fit, since
$$
     3h\ell+4(A-1)h\ell+4|U|\ell+\Delta\le L .
$$
This proves (61).

For error $o(1)$, any fixed $\zeta>0$ permits fixed
$m\ge2/\zeta$ and $g=\lceil(2h+1)^{1/m}\rceil$, giving
$L=O_\zeta(h^{1+\zeta}\ell)$. For error
$o(1/\log(2h))$ take $g=2$ and
$m=\lceil\log_2(2h+1)\rceil$, giving
$L=O(h\log(2h)\ell)$. In both cases only the separation
budget pays for $d$, once.

**Calibrated nonnegative rows.** In the setting of
[R-LINEAR-TWO-OUTPUTS](../research/cor-linear-two-outputs.md)
let $h=1+|E|$, with $y\ge0$ reading $c+o(1)$ on $F$
through $B$, $0<c_0\le c\le M$ and all positive entries
outside $E$ uniformly $o(1)$ from positive integers.
For any fixed $\zeta>0$ we have
$$
  h^{1+\zeta}(n+|v|)+|u|+d=o(B)
                     \quad\Longrightarrow\quad
                   i_d(Qu\cap F)\ge4\quad\text{eventually}.        \tag{63}
$$
Indeed put $P=u^{-1}F$. This set is nonempty by the
test at $u$, and (60) holds through $B-|u|$ with error
$o(1)$ since each test reads at most $2(M+1)$ positive
entries outside $E$ eventually. Also $i_{|u|+d}(P)\le
i_d(Qu\cap F)$ by applying $u$. Thus (61) suffices unless
$P=Q$. In this case start with one state and adjoin $p$
three times. Before each addition send the current
independent set along a word ending in $v$ and missing
$p$, as in the difference argument. The word $v$ cannot
reset by calibration on the original proper set $F$.
The cost of the three steps plus $|u|+d$ fits within $B$.
Hence $i_{|u|+d}(Q)\ge4$ as required.

### 23. Keeping two of the three other parts

Keep (60) and the assumptions of Section 22 except
for the bound on $i_d(P)$. Suppose $P$ is the union
of four parts $D_0,D_1,D_2,D_3$ with
$$
    D_0\ne\varnothing,\qquad i_d(D_0),i_d(D_3)\le1,\qquad
                 |D_i t_i|\le1,\quad |t_i|\le d\quad(i=1,2).
$$
For example this holds when $|Pt|\le4$, $|t|\le d$.
Then (61) is still impossible upon replacing $L$ by
$$
                   L_4=\lfloor 200000(Ah)^{5/3}\ell\rfloor .      \tag{64}
$$

Indeed each independent test in the first rounding step
reads at most four positions. The rounding error bound
$4\theta/10+\epsilon_0$ is still less than both $1/2$
and $|c|$. The rest of the difference and signature
argument through (62) is unchanged. Choose $q\in D_0$
and make two companion hits compulsory as in Section 22.
Up to this point we have spent at most
$$
       (3+4(A-1))h\ell+2|U|\ell\le 8Ah\ell
$$
and have at most $4Ah$ independent companions. Their
first state must go to $q$ in a test. No companion
can then hit $D_0$, and at most one can hit $D_3$,
by the reserved $d$ letters of separation. Thus at
least one must hit $D_1\cup D_2$. Apply Section 20
with this union as forbidden set, the same $q$ and
the remaining independence horizon. Its cost is at
most $10000(4Ah)^{5/3}\ell$, which fits in (64) after
the preparation. The guaranteed word contradicts the
compulsory hit.

This argument needs neither a list of pairs whose
signatures sum to a specified value nor a common word
coalescing the four parts separately. It does use two
actual coalescing words for $D_1,D_2$.

In particular, in the setting of (63), for each fixed
$\zeta>0$ we obtain
$$
      h^{5/3+\zeta}(n+|v|)+|u|+|t|=o(B)
             \quad\Longrightarrow\quad
                   |(Qu\cap F)t|\ge5\quad\text{eventually}.       \tag{65}
$$
Use $P=u^{-1}F$, $d=|ut|$, $m\ge 10/(3\zeta)$ fixed and
$g=\lceil(2h+1)^{1/m}\rceil$. Then $A=O_\zeta(h^{2/m})$
and $(Ah)^{5/3}=O_\zeta(h^{5/3+\zeta})$. If $P=Q$,
adjoin $p$ four times as at the end of Section 22.

### 24. Successive output losses on power intervals

Use the profile notation of
[R-CAPACITY-WINDOWS](../research/cor-capacity-windows.md)
and the additional-output inequality in
[Part 2 of PR 41](pr-41.md#4-each-additional-unavoidable-output-costs-at-least-three).
Take $2+\gamma<q\le3$, a rank continuity point if $q<3$,
and put $A=R(q)$ for $q<3$, $A=\alpha$ for $q=3$.
Here $\gamma=\lim\log_n\Delta$. Take $1+\gamma<s<q-1$
at continuity points of the rank and capacity profiles
$R,B$. Use $r$ for the right endpoint of the rank interval
at $s$ and put
$$
 \begin{aligned}
       d&=1+s-r,\quad K=R(s)/A,\quad k=R(s)/B(s),\\
       j&=1+\lfloor(K-k)/3\rfloor,\\
       E_1&=1,\quad E_2=2,\quad E_3=3,\quad
                               E_i=2i-10/3\quad(i\ge4).
 \end{aligned}
$$
Then $K\ge k\ge3$ and
$$
            s+\left(E_j-\tfrac12\mathbf1_{\{j\ge2\}}\right)d
                                                  \ge q-1 .       \tag{66}
$$
For example the multiplier is at most $5/2$ for $K\le11$
and at most $25/6$ for $K\le14$. The case through $K=8$
is already in [PR 41](pr-41.md#5-the-two-output-inequality-through-ratio-eight).

**Cost of losing one output.** First drop the subtraction
of $1/2$ in (66). Follow the proof of R-CAPACITY-WINDOWS.
For arbitrarily small fixed $\eta>0$ the calibration holds
to $o(1)$ through $H_0=\lfloor n^{q-1-\eta}\rfloor$,
with a mass-$n$ row $x$, bounded target $F$ and centre
tending to $1/A$. The row $y$ coupled at $s$ is a mixture
of $xM_z/\rho$ for $|z|\le n^{s+o(1)}$, $\rho\to1/R(s)$,
with at most $n^{d+o(1)}$ exceptional positive entries at
tolerance $1/\log(2n)$. These are the estimates in
[T-RANK-WINDOW-COMPARISON](../research/thm-rank-window-comparison.md).
In particular $d\ge0$ by [R-WIDTH-ONE](../research/cor-width-one.md).

On a constant interval of the minimum number of outputs
just above $s$, each output at a minimizing word persists
under all prepends fitting in the interval. Part 2 of PR 41
therefore gives $K\ge k+3(i-1)$ for this minimum $i$.
As in R-CAPACITY-WINDOWS one obtains $u_j$ with
$|u_j|\le n^{s+o(1)}$ and $|Qu_j\cap F|\le j$.
This extraction uses the finite range of the minimum
and can be made on any subsequence. The bound $k\ge3$
is [T-CAPACITY-QUANTIZATION](../research/thm-capacity-quantization.md).

Suppose $s+E_jd<q-1$. For $1\le i\le j$ set
$s_i=s+(E_j-E_i)d$. Starting at $u_j$, successively
obtain $u_i$ of length at most $n^{s_i+o(1)}$ with
at most $i$ outputs in $F$. For the step $i\to i-1$,
$i\ge2$, suppose the count is exactly $i$ and no prepend
through $n^{s_{i-1}+\tau}$ reduces it for some sufficiently
small fixed $\tau>0$. The atom bound follows by routing
to $F$ and using calibration. Thus
[L-DIAMETER-PROTECTION](../research/lem-diameter-protection.md)
protects each such output on $Qu_i$ for a fixed fraction
of this time. Use $v=u_i$, with the same $u_i$ in
the count being tested. The costs in powers of $n$,
up to $o(1)$ in the exponent, are at most
$$
 \begin{array}{c|c|l}
 i& \text{cost exponent}&\text{bound used}\\ \hline
 2&s_i+d&\text{R-LINEAR-TWO-OUTPUTS}\\
 3&s_i+(1+\zeta)d&\text{(63)}\\
 4&s_i+(5/3+\zeta)d&\text{(65)}\\
 i\ge5&s_i+2d&\text{R-LINEAR-TWO-OUTPUTS, last conclusion}.
 \end{array}
$$
Here take $\zeta>0$ so small that $\zeta d<\tau/2$.
The first and last rows use
[R-LINEAR-TWO-OUTPUTS](../research/cor-linear-two-outputs.md)
with empty terminal word. The two middle rows also
take the terminal length zero. All these exponents
are strictly below $s_{i-1}+\tau$, which in turn is
below $q-1-\eta$. Thus preservation of all $i$ outputs
is impossible. Prepend a reducing word and let $\tau$
decrease slowly. A smaller count needs no prepend.
At $i=1$ use [T-OUTPUT-LIFETIMES](../research/thm-output-lifetimes.md)
for one output since $s_1+d=s+E_jd<q-1-\eta$ after the
initial choice of $\eta$. This proves the weaker bound,
including $d>0$.

**Saving half the last exponent.** Let $j\ge2$ and assume
(66) fails. Write $Q_0=q-1$ and $z=s_2$. Choose
$$
      \max(0,z+2d-Q_0)<a<d/2,\qquad
                          z+d-a<b<Q_0-d .
$$
In particular $z+d+a<Q_0$. On the interval
$(1+z+d,q)$ the rank equals $A$. Indeed if at a
continuity point $q'$ there it is larger, divisibility
by [T-INTEGER-RATIOS](../research/thm-integer-ratios.md)
gives $K'=R(s)/R(q')\le K/2$. Then
$$
    1+(K'-k)/3<1+(3j-k)/6\le(j+1)/2 .
$$
The corresponding integer $j'$ is at most $\lfloor j/2\rfloor$.
The weaker bound at $q'$ gives
$q'-1\le s+E_{j'}d\le z+d$, since
$E_j-E_{\lfloor j/2\rfloor}\ge1$. This is a contradiction.

We can now use the two calibration windows from
[T-RESIDUE-WINDOWS](../research/thm-residue-windows.md).
In detail, take a reference exponent strictly between
$1+z+d$ and $q-a$. Use
[T-LINEAR-DISCREPANCY](../research/thm-linear-discrepancy.md)
as in that proof, with $\eta$ smaller than all fixed gaps.
One choice of $x,F$ and common centre has errors $o(1)$ through
$H_0$ and $o(n^{-a})$ through $H_1=\lfloor n^{Q_0-a-\eta}\rfloor$.
Use the thinned image $X$ at $s$ in the coupling, so all
tests of $F$ through $H_0/2$ read at most $K$ points of
$X$. As in (4) of T-RESIDUE-WINDOWS this gives
$D=\sum_i\operatorname{dist}(y_i,\mathbb Z)\le n^{d+o(1)}$
with the same exception count as above. The scaled centre
is within $O(n^{-a})$ of $K$. Indeed $d+a<1$, so the
entries farther than $n^{-a}$ from integers form a set
of size $o(n)$, missed on some test of cost at most
$n\Delta$ by (8) with $T=n$ and comparison row $x$.
The other entries read on this test number at most $K$.

Use the output reductions above **only down to two**.
All needed exponents are at most $z$ up to arbitrarily
small excess. If $u_2$ has only one output, or some
prepend through $n^b$ reduces the count, use the one-output
case on the longer window since $b+d<Q_0-\eta$. Otherwise
both outputs are protected through $\Omega(n^b)$ by
L-DIAMETER-PROTECTION. The set $P=u_2^{-1}F$ is nonempty
by calibration and proper by the linear rank lower bound.
Use [T-BOUNDED-RESIDUES](../research/thm-bounded-residues.md)
at $P$, $v=t=u_2$, on the shorter window $H_1/2$.
The two costs are respectively at most $n^{z+d+o(1)}$
and $n^{z+d-a+o(1)}$, using $a<d/2$ for the second.
They fit in $o(H_1)$ and $o(n^b)$, which is impossible.
This proves (66).

### 25. A pair and a set of persistent points on different images

Return to the sequence with positive cubic delay. For a
word $d$ let
$$
             W(d,T)=\bigcap_{|r|\le T} Qrd .
$$
Fix $\rho,\gamma>0$. Let $a,d,q$ be words, $|a|=O(n)$,
and set $M=n+|a|+|d|+|q|$. Suppose
$$
   M=o(n^2),\qquad M=o(T),\qquad
   W(a,T)\ne\varnothing,\qquad |W(d,T)|\ge\rho n .                 \tag{67}
$$
Then eventually for **each** pair $b_1,b_2\in Qq$ there
is a word $r$ with
$$
         |r|\le\gamma n^2,\qquad
                     Qrq\cap\{b_1,b_2\}=\varnothing .              \tag{68}
$$
The two points may coincide. In particular, when $d$ has
linear length we can use $a=d$. The set $W(d,T)$ need not
have any intersection with the pair or even with $Qq$.

We use the marked neighbourhood argument of
[Su, Sections 6–7](https://hexagonmath.org/pdf/2612.08625v1#page=5)
as developed for [a common suffix in PR 41](pr-41.md#3-testing-histories-with-a-prescribed-suffix).
The additional point is that the suffix defining an edge
can change during transport. The linear cost of $a$ in (67)
is used at the initial triangle and to start the degree
comparison far enough above one.

**Three graphs.** Suppose a pair violates (68). Use the
fixed-price independent set and (32) with the same $v,p,F$
as in Section 18. Choose fixed positive quadratic budgets
$h,L$ from [Part 9, Section 1](pr-41.md#1-short-coalescence-of-a-required-set)
so that $h+L\le\min(B,\gamma n^2)$. No strict enlargement
of a set required through $h$ coalesces in $L$ letters.
For $c$ in the list $\{\epsilon,d,q\}$, with $\epsilon$
the empty word, use the graph $G^c_t$ on $Qc$ for
$0\le t\le3L/4$. The histories for this graph are words
$b$ **ending in $c$**, $|b|+t\le L$. Say $b$ holds $x$
if $x\in W(b,h)$. Join two vertices when every history
holding one misses the other in its full image, in both
directions. Write $N^c_t(x)$ for the open neighbourhood.

Each vertex can be held at cost at most $|v|+n+|c|=o(n^2)$
by routing $p$ to a preimage under $c$. Thus there are
no loops. Distinct points merging within $t$ are joined,
by strict enlargement applied to the inverse of the held
point under the history. If $f$ ends in $c'$ then, for
distinct $x,y\in Qc$,
$$
        xf=yf\quad\text{or}\quad yf\in N^{c'}_t(xf)
                    \quad\Longrightarrow\quad
                         y\in N^c_{t+|f|}(x)                     \tag{69}
$$
within the range of times. In the edge case append $f$
to a history ending in $c$. It now ends in $c'$ and
holds the image of any point it held.

In the graph on $Qq$ the two neighbourhoods of $b_1,b_2$
are disjoint and completely joined at each time. Indeed
holding a neighbour of $b_1$ excludes $b_1$, so the same
history holds $b_2$ by the assumed failure of (68) and
$h+L\le\gamma n^2$. It therefore excludes every neighbour
of $b_2$. Reverse the roles and use the absence of loops.

**Marks.** Choose $p_0\in W(a,T)$. Mark $p_0$ after any
occurrence of $a$, and all of $W(d,T)$ after any occurrence
of $d$, transporting each mark to the end of the word.
For an empty factor use every cut. Denote the set by
$S(z)$ on a word $z$. For costs $O(M)$, including any
fixed number of operations below, we have
$$
      S(z)\subseteq Qrz,\qquad S(z)\subseteq S(rz),
                         \qquad S(z)f\subseteq S(zf).              \tag{70}
$$
The first inclusion uses $M=o(T)$ at the marking cut.
Any $x\in Qz$ can be marked by prepending $a$ followed
by a route from $p_0$ to a preimage of $x$ under $z$.

Start with the empty word and mark three distinct members
of $F$, one at a time. By (49) there are at least three
in the current full image at each choice, since the first
two prepends have total length $O(n)$. Earlier marks
persist. This gives a triangle of marks in the graph
with empty suffix at time $|v|$, by coalescence. No
occurrence of the possibly longer $d,q$ is needed here.

**Comparing degrees.** For fixed positive integer $k$ set
$$
 D_k(t)=\max_{\substack{c\in\{\epsilon,d,q\},\ z\ {\rm ends\ in}\ c\\
                     |z|\le kM,\ x\in S(z)}}
                             |S(z)\cap N^c_t(x)|.
$$
For each $x\in Qd$ mark it by prepending to $d$, thus
retaining $W(d,T)$. Counting edges from this set gives
$$
             \sum_{y\in W(d,T)} |N^d_t(y)|\le nD_4(t).
$$
There is a $y$ in this set with degree at most $D_4(t)/\rho$.
For any $x\in Qz$ with $z$ ending in $c$, prepend $d$ and
a route from $y$ to a preimage of $x$ under $z$, obtaining
$d z'$ with $yz'=x$. By (69),
$$
              |Qd z'\cap N^c_j(x)|\le D_4(t)/\rho
                            \qquad (j+|z'|\le t).                 \tag{71}
$$
In particular this bounds the marked degree by (70).

Here one needs more than positivity of $D_4$. Route
$p_0$ into $F$ by a word $r$ of length at most $\Delta$.
By (49) the set $Qar$ has at least three points in $F$.
Thus some $y_0\in Qa$ different from $p_0$ merges with
it in at most $|rv|=o(n^2)$ letters. Put $T'=\min(T,L/8)$.
Apply (20) with initial image $Qd$, terminal word $a$,
points $p_0,y_0$ and
$l=\lfloor T'/(4(2n+|a|))\rfloor$ candidates. Its
presence hypothesis follows from $|d|=o(T')$ and (67).
Every vertex of $W(d,T)$ has at least $l$ neighbours
in $Qd$ at time $L/4$, by actual mergers. Thus the
double count above gives
$$
                  D_4(L/4)\ge \rho l=\Omega(T'/n).
$$
Choose $s$ in $[L/4,L/2]$ such that
$D_4(s+kM)=(1+o(1))D_4(s)$ for every fixed $k$.
Indeed the total logarithmic increase there is
$O(1+\log(n^2/T'))=o(n^2/M)$ since $M=o(T')$.
Subdivide into pieces of length $m_n M$, where
$m_n\to\infty$ slowly enough that the number of pieces
dominates this increase. Use the left endpoint of a
piece of least increase. Write $D=D_4(s)$. Pass
to a subsequence where $D_k(s+kM)/D$ converges for
each fixed $k\ge4$. The supremum $A$ of these limits
lies in $[1,1/\rho]$ by (71). Thus all marked degrees
at length $O(M)$ and time $s+O(M)$ are at most
$(A+o(1))D$ for fixed implied constants. For fixed
$\delta>0$ some such choice realizes at least
$(A-\delta)D$.

**Transport.** If $x\in S(z)$, $U\subseteq S(z)\cap N^c_j(x)$,
$z$ ends in $c$, $f$ ends in $c'$, $|z|+|f|=O(M)$ and
$j\le s+O(M)$, then
$$
          |Uf\cap N^{c'}_{j+KM}(xf)|\ge |U|-\delta D             \tag{72}
$$
for a fixed $K$ large enough in terms of $\delta,\rho$
and the length bounds. Take a route $r$ back from $xf$
to a preimage of $x$ under $z$. Set $g=frz$ and take
an integer $m>2/(\rho\delta)$. By (71) prepend to $z$
to obtain $z_0$ with at most $2D/\rho$ neighbours of $x$
in its image at time $j+m|g|$. Compare the sets
$$
       Qz_0g^i\cap\big(\{x\}\cup N^c_{j+(m-i)|g|}(x)\big)
                                  \qquad(0\le i\le m).
$$
Each contains $\{x\}\cup U$ by (70) since every word
ends in $z$. By (69) every point in the next set lifts
to the current one and passes the closed neighbourhood
test at $xf$ in graph $c'$ after $f$, at time at most
$j+m|g|$. The centre accounts for $xf$. Thus each
size drops by at least $|U|-|Uf\cap N^{c'}_{j+m|g|}(xf)|$.
Sum and take $KM\ge m|g|$ to obtain (72).

**Two extensions.** Start from the nearly maximal marked
degree and send its centre to $b_2$ by a route followed
by $q$. By (72) this gives a word $z_b$ ending in $q$
and $U\subseteq S(z_b)\cap N^q_{s+O(M)}(b_2)$ of size
at least $(A-2\delta)D$.

Let $z$ carry the marked triangle, using the empty
suffix graph. At a vertex $x$ take $f=rz$ sending
$b_1$ to $x$ by first routing to a preimage. Replace
$z$ by $z_b f$. The added marks $Uf$ avoid
$N^\epsilon_{s+KM}(x)$ for every fixed $K$ by (69)
and disjointness of the two neighbourhoods on $Qq$.
For each of the other vertices $y$, lift $y$ to
$y'\in Qz_b$ under $f$ by (70). Pullback puts $y'$
in $N^q_{s+O(M)}(b_1)$, so $U$ lies in the neighbourhood
of $y'$ by complete joining. Mark $y'$ in $z_b$ by an
auxiliary prepend, and apply (72) to $f$. The same
$Uf$ has at least $(A-3\delta)D$ neighbours of $y$
in the empty suffix graph at time $s+O(M)$. Only the
auxiliary prepend depends on $y$.

Perform this extension at two triangle vertices $x,y$.
Both new sets and all three vertices are marked in the
final word. At a common time $s+KM$ for the estimates,
at least $(A-6\delta-o(1))D$ members of the first set
are neighbours of both $y$ and the third vertex,
since the initial $|U|$ was at most $(A+o(1))D$.
At least $(A-3\delta)D$ members of the second set are
neighbours of the third vertex and avoid the neighbourhood
of $y$. This exceeds the marked degree bound for
$\delta=1/100$. This contradiction proves (68).

### 26. Comparing omission times for triples

For $x\in Qz$ let $b_z(x)$ be the least length of a word
$r$ such that $x\notin Qrz$, with value $+\infty$ if no
such word exists. For $0<\rho\le1$ put
$$
      T_\rho(d)=\max\big(\{0\}\cup
         \{t\in\mathbb Z:0\le t\le n^2,\ |W(d,t)|\ge\rho n\}\big).
$$
Fix $\gamma>0$. For $|d|=O(n)$ and **any** word $z$,
suppose $E\subseteq Qz$ has at most three elements and
meets $Qrz$ for every $|r|\le\gamma n^2$. Then uniformly
for every $x\in E$,
$$
                    n+|z|+b_z(x)=\Omega(T_\rho(d)).               \tag{73}
$$
Indeed on a violating subsequence $T_\rho(d)/n\to\infty$.
Take $r$ attaining $b_z(x)$ and put $q=rz$. At least one
point of $E$ survives in $Qq$. The at most two surviving
points meet every $Qwq$ through $|w|\le\gamma n^2/2$ by
nesting and $|r|=o(n^2)$. Apply (67)–(68) with $a=d$ and
$T=T_\rho(d)$, repeating a single survivor if necessary.

In particular take $z=d$ and let $V$ be the union of all
such sets $E$ of size at most three. If $|V|\ge2\rho n$,
write $b_*'=\min_{x\in V} b_d(x)$. Then
$$
         n+T_\rho(d)=\Theta\big(n+\min(n^2,b_*')\big).            \tag{74}
$$
For the lower bound all of $V$ survives through each
integer time below $b_*'$. The upper bound follows from
(73) and the cap on $T_\rho$. Thus, up to the linear
term, the first omission time on $V$ controls a fixed
upper quantile even over the entire image.

For the fixed-price word, this comparison applies if
$b_*<4\alpha$ in [D-RESET-SCALES](../research/def-reset-scales.md).
Take a linear word $d$ with $|Qd|\le(4\alpha-\delta)n$
for a fixed $\delta>0$. At least $(4R-|Qd|)/3$ fibres
of $u$ have at most three representatives on $Qd$, and
all are nonempty by (6). These disjoint intersections
meet every $Qrd$ for $|r|\le n^2/(2P)$ eventually.
Hence one can take fixed $\rho>0$ in (74). This leaves
open the possibility that the first omission and the
quantile have the same order.

### 27. Allowing losses on the larger set

Use the cubic sequence, the three graphs and the budgets
of Section 25 for a fixed $\gamma>0$. The graphs make sense
without the assumption that a pair violates (68). Take
$M\ge n+|d|+|q|$, $W\subseteq Qd$ of size at least $\rho n$
and define
$$
 \begin{aligned}
       e_K(W)&=\max_{|r|\le KM}|W\setminus Qrd|,\\
       D_0(t)&=\max_{x\in Qd}|W\cap N^d_t(x)|,\qquad
       D_* = D_0(\lfloor L/4\rfloor).
 \end{aligned}
$$
We allow the maximizing centre to be outside $W$. Suppose
$$
   D_*\ge 1,\qquad M\log(2n/D_*)=o(n^2),\qquad
                 e_K(W)=o(D_*)\quad\text{for each fixed }K.       \tag{75}
$$
Suppose some word $z$ of length $O(M)$ has three vertices
forming a triangle in $G^\epsilon_{\lfloor L/4\rfloor}$
that belong to $Qrz$ for **all** $|r|\le KM$ for every
fixed $K$ eventually. Then (68) holds for each pair on $Qq$.
This last hypothesis involves only three points, with no
relation to $W$.

Here is the proof with the changes to the transport step.
For a word $w$ designate a list of cuts $w=u_i d v_i$.
Give it the set of marks
$$
                S=\bigcup_i (W\cap Qu_i d)v_i \subseteq Qw .
$$
On appending $f$ the marks become $Sf$. On prepending $r$
the marks from the same cuts form a subset of $S$ missing
at most $k e_{2k}(W)$ points if the list has at most $k$
entries and both lengths are at most $kM$. In fact loss
at cut $i$ requires absence from $Qru_i d$. Lists can be
combined by union. For each fixed bound on costs and list
sizes the error is $o(D_*)$.

Let $D_k(t)$ now be the largest number of marks in
$N^c_t(x)$ over words $w$ ending in $c$, $|w|\le kM$,
lists of at most $k$ cuts and $x\in Qw$. The centre
need not be marked. We have $D_k(t)\ge D_0(t)$ for
$k\ge1$ by using $w=d$. Double counting gives
$$
         \sum_{y\in W}|N^d_t(y)|\le nD_0(t).
$$
As in (71), prepend $d$ and a route from a point of
degree at most $D_0(t)/\rho$ to a preimage of $x$ under
$w$. This retains $x$ and all but $o(D_*)$ marks. It bounds
the number of neighbours of $x$ in the **full** new image
at time $t-|w|-n$ by $D_0(t)/\rho$.

Choose $s\in[L/4,L/2]$ with
$D_0(s+kM)=(1+o(1))D_0(s)$ for every fixed $k$, by the
interval argument of Section 25 and (75). Put $D=D_0(s)$.
The preceding full-image bound shows that the supremum $A$
of subsequential simultaneous limits of $D_k(s+kM)/D$
over fixed $k\ge1$ lies in $[1,1/\rho]$. Here we first
pass to one subsequence with convergence for each $k$.

For (72) take $x\in Qw$, $U\subseteq S\cap N^c_j(x)$
and choose $g=frw$ fixing $x$. The initial prepend just
constructed gives a word $w_0$ ending in $w$ with at most
$2D/\rho$ neighbours of $x$ in the full image at time
$j+m|g|$. In each $Qw_0g^i$ the centre is present since
$xg=x$, and all but $o(D)$ points of $U$ are present
since the word ends in $w$. As before, the drop in the
closed neighbourhood count at each step is at least
$$
           |U|-o(D)-|Uf\cap N^{c'}_{j+m|g|}(xf)|.
$$
Indeed the images under $f$ that pass the intermediate
test must lift to the current closed neighbourhood.
Those from $\{x\}\cup(U\cap Qw_0g^i)$ contribute at most
one plus the last term. Sum with $m>4/(\rho\delta)$
fixed to obtain (72) for sufficiently large $n$.

If (68) fails, carry out the two extensions of Section 25.
The initial word $z$ has an empty list. Use its three
specified vertices, which survive every prepend used.
For each lift $y'$ the transport estimate applies directly
since $y'\in Qz_b$. At each extension keep the old list
and add the list in $z_b$. Among the first set of added
marks only $o(D)$ can be lost at the second extension.
At the third vertex this gives at least
$(2A-9\delta-o(1))D$ marked neighbours, again impossible.
This proves the assertion.

**A rank consequence.** Suppose $|a|=O(n)$,
$W(a,T)\ne\varnothing$, $M\ge n+|a|+|d|+|q|$ and
$M=o(T')$, $T'=\min(T,L/8)$. Suppose also that some pair
on $Qq$ violates (68). Then for any $W$ as above, there
is a fixed $K$ such that
$$
       e_K(W)=\Omega(D_*),\qquad D_*=\Omega(T'/n).                \tag{76}
$$
Use the triangle constructed in Section 25 with the
individual mark from $a$ alone. The degree lower bound
from (20) applies at each $y\in W$, so the double count
gives the second bound. This implies the logarithmic
condition of (75). If the first bound failed for every
$K$, select a subsequence with $e_j(W)<D_*/j$ at its
$j$-th term and use monotonicity to obtain (75).

In particular, take $|Qd|=r(l)$, $|d|\le l$, $W=Qd$
and $M=n+|a|+l+|q|=o(T')$. For some fixed $K$ this yields
$$
   r(l)-r(l+KM)\ \ge\ e_K(Qd)\
   =\Omega\!\left(\max\{T'/n,\
       \max_{x\in Qd}|Qd\cap N_{\lfloor L/4\rfloor}(x)|\}\right).   \tag{77}
$$
Here $N$ without a superscript is the actual merger
neighbourhood from Section 9. We used $|Qd|\ge R$ at
these lengths by (6), and actual mergers give edges of
$G^d$. The estimate only controls an interval shorter
than the persistence time of the individual mark.

### 28. A complete bipartite graph and a transversal

Keep the graphs of Section 25. Suppose a pair on $Qq$
violates (68). For any word $d$, with both $|q|,|d|=o(n^2)$,
put
$$
 \begin{aligned}
   Y&=Qd,\qquad k=\max(n,|q|),\qquad m=k+|d|,\\
   b&=\max_{|w|\le k}|Y\setminus Ywd|,\qquad
   D(t)=\max_{x\in Y}|N^d_t(x)|.
 \end{aligned}
$$
We will prove for every integer $0\le t\le L/4$ that
$$
     D(t)\le\max\left\{100b,\
                     n(100/101)^{\lfloor L/(8m)\rfloor}\right\}.     \tag{78}
$$
There is no assumption about an individual mark on any
image. The cost $k$ in $b$ is enough for one route or
one use of $q$. In particular if $|d|\le l$ and $|Y|=r(l)$,
then $b\le r(l)-r(2l+k)$.

We prove a finite alternative at each time $j$ with
$0\le j$ and $j+4m\le3L/4$. Write $D=D(j)$ and
$\lambda=1/100$. Suppose
$$
              b<\lambda D,\qquad D(j+4m)\le(1+\lambda)D.           \tag{79}
$$
We will derive a contradiction using only (69), monotonicity,
the disjoint completely joined neighbourhoods of the pair
and [L-INCIDENCE](../research/lem-incidence.md).

**Lifting the two sides.** Every point of $Y$ has degree
at least $D-b$ at time $j+m$. Route the point to a preimage
under $d$ of a maximum-degree point at time $j$ and append $d$.
Lift all but at most $b$ neighbours by (69).

For $i=1,2$, lift the neighbours of $b_i d$ in $Y$ at time
$j+m$ through $d$ to $Yq$, losing at most $b$ since
$|Y\setminus Yqd|\le b$. These lifts belong to
$N^q_{j+m+|d|}(b_i)$. Thus two sets, each of size at least
$D-2b$, are disjoint and completely joined. This already
rules out $b_1=b_2$. Lift both sets through $q$ to $Y$.
Choosing one preimage per point gives a complete bipartite
subgraph with both sides of size at least $D-2b$ in
$G^d_{j+2m}$. Edges within a side are allowed.

Put $G=G^d_{j+3m}$, with open neighbourhoods $N(x)$.
For **each** $x\in Y$ take a route followed by $d$ mapping
$x$ to one vertex on the first side. Lift both sides once
more, including $x$ as that vertex's lift. We get disjoint
sets $C_x,B_x$ completely joined in $G$, with
$$
     x\in C_x,\quad
     \min(|C_x|,|B_x|)\ge (1-3\lambda)D,\quad
     B_x\subseteq N(x),\quad |N(x)\setminus B_x|\le4\lambda D.
                                                                    \tag{80}
$$

**A gap in intersection sizes.** If $|N(x)\cap N(y)|>8\lambda D$,
then $B_x\cap B_y$ is nonempty. A point in the intersection
is adjacent to $C_x\cup C_y$, so
$|C_x\cap C_y|\ge(1-7\lambda)D>0$. A point in this last
intersection is adjacent to $B_x\cup B_y$, giving
$$
                |N(x)\cap N(y)|\ge(1-7\lambda)D.                  \tag{81}
$$
Thus intersection size greater than $D/2$ defines an
equivalence relation. Reflexivity follows from (80).
For transitivity, two such intersections inside a common
neighbourhood overlap in at least $(1-15\lambda)D>D/2$
points. There are at least two classes. If $y\in B_x$,
then $N(y)$ contains $C_x$, disjoint from $B_x$, so the
intersection is at most $8\lambda D$.

**A transversal.** For any $f=wd$ with $|w|\le n$, if
$xf,yf$ belong to the same class, lift their common
neighbours through $f$ to $Y$. At least $(1-7\lambda)D-b$
common neighbours of $x,y$ result at time $j+4m$. Going
back to $G$ costs at most $4\lambda D$ at each endpoint
by (79) and (80). Thus $x,y$ were in the same class.
This reflection of equivalence suffices. Choose a set
$X$ of one representative per class. Each $Xwd$ meets
each class exactly once for $|w|\le n$. For any one class
$C$, the set $d^{-1}C$ is nonempty and proper. We have
$$
           |X\cap w^{-1}(d^{-1}C)|=1\qquad(|w|\le n),
$$
contrary to L-INCIDENCE. This rules out (79).

If $D(t)>100b$, monotonicity now forces growth by a factor
greater than $101/100$ at each of $\lfloor L/(8m)\rfloor$
steps of size $4m$ starting at $t\le L/4$. The maximum
degree is at most $n$, proving (78). In particular, for
$m=o(n^2/\log n)$ the exponential term tends to zero.
For the assumptions of (77) it is $o(T'/n)$, so the rank
drop there holds already with later time $2l+k$.

### 29. Controlling the largest degree by prepending

Use the graphs of Section 25 and suppose again that a pair
on $Qq$ violates (68). In this section put $k=n+|q|$.
Use the graph with empty suffix on the full state set, and
define
$$
       A(s,t)=\min_{|w|\le s,\ x\in Q}|Qw\cap N^\epsilon_t(x)|.
$$
The root may be outside the image. We claim that, for an
absolute $c>0$ and all integers $k\le U\le L/100$,
$$
            A(U,\lfloor L/4\rfloor)
                  \le 2n\exp(-c\sqrt{\log(U/k)}).                 \tag{82}
$$
Use $|q|=o(n^2)$ as in Section 28, so the graphs have no
loops throughout the argument. The key is a word on which
every remaining vertex has small degree. The rank of its
image can be far above the rank at twice the length.

**One change of scale.** Let $D_0=A(U,\lfloor L/4\rfloor)>0$,
$K=\lceil 10^5 n/D_0\rceil$, $\eta=1/1000$ and
$t(s)=\lfloor L/2\rfloor-2s$. We show that for integers
$s\ge k$ and $S=Ks\le U$,
$$
             A(s,t(s))>(1+\eta)A(S,t(S)).                         \tag{83}
$$
Assume otherwise. Put $\tau=t(S)$ and $D=A(S,\tau)\ge D_0$.
Choose a word $v_0$ and an external or internal root $p_0$
attaining $A(s,t(s))$.

Start with the empty word $d$. While the current $Y=Qd$
has a vertex $x$ with
$$
             |Y\cap N^\epsilon_{\tau+S}(x)|>(1+2\eta)D,
$$
prepend $v_0 r$, routing $p_0$ by $r$ to a preimage of $x$
under $d$, with $|r|\le n$. The new image is nested in $Y$.
Each remaining neighbour of $x$ has a lift in $Qv_0$
adjacent to $p_0$ at time $t(s)$ by (69), since
$\tau+S+|rd|\le t(s)$. Thus at most $(1+\eta)D$ of
these neighbours remain. No survival of $x$ is needed.
Each step removes more than $\eta D$ vertices and costs
at most $2s$. The total length is at most
$2sn/(\eta D)\le S/50$, which verifies the time inequality
inductively. The procedure terminates with
$$
           |Y\cap N^\epsilon_{\tau+S}(x)|\le(1+2\eta)D
                                           \qquad (x\in Y).       \tag{84}
$$

**Loss inside a neighbourhood.** If $f=wd$, $|w|\le n$,
then $Yf\subseteq Y$, $|df|\le S$, and
$$
       |Yf\cap N^\epsilon_\tau(x)|\ge D\qquad(x\in Q).
$$
Consequently at any time in $[\tau,\tau+S]$ the loss
from $Y$ to $Yf$ in any one neighbourhood centred in $Y$
is at most $2\eta D$. The same estimate holds for the
increase of the neighbourhood in $Y$ across that interval.

Each $Yq\cap N^q_\tau(b_i)$ has at least $D$ points by
$|dq|\le S$ and the inclusion of the empty-suffix edges
on $Qq$ in the graph with suffix $q$. As in Section 28
lift these two sides through $q$ to disjoint completely
joined subsets of $Y$ at time $\tau+|q|$, in the graph
with empty suffix. Each side lies in the neighbourhood
of any point of the other side. Thus on going from $Y$
to $Yf$ each side loses at most $2\eta D$ points.

For any $x\in Y$ choose $f$ as above sending $x$ to a
member of the first side. Lift the two remaining sides
back through $f$, using $x$ as one lift. Since
$|q|+|f|\le S/2$, this proves (80) with $\lambda=1/100$
on the graph $G^\epsilon_{\tau+\lfloor S/2\rfloor}[Y]$,
using (84) for its maximum degree. We have (81) and the
same nontrivial partition. If $xf,yf$ are equivalent for
any $f=wd$, $|w|\le n$, at most $2\eta D$ of their common
neighbours are missing in $Yf$. Lifting keeps time at most
$\tau+S$ and returning to the partition graph costs at
most $2\eta D$ at each endpoint. We again have reflection
of equivalence since $(1-7\lambda-6\eta)D>D/2$. The
transversal contradiction proves (83).

Apply (83) successively with $s=k,Kk,K^2 k,\ldots$.
There are $\lfloor\log(U/k)/\log K\rfloor$ steps, with
initial value at most $n$ and last value at least $D_0$.
It follows that
$$
       \log(U/k)\le
        \left(1+\frac{\log(n/D_0)}{\log(1+\eta)}\right)\log K
                    =O\big(\log^2(2n/D_0)\big).
$$
This proves (82), also immediate if $D_0=0$.

### 30. A compulsory pair gives a shorter isolation time

Use $I=L(\lfloor L/16\rfloor)$ in the notation of Section 9.
Here the function $L(\cdot)$ measures the least cost to
isolate one output and the argument uses the fixed quadratic
budget of Section 25. We have $I=o(n^2)$ by (32) and $L\le B$.
If a pair on $Qq$ violates (68), then for some absolute
$c_1>0$,
$$
               I=O\big((n+|q|)n\exp(-c_1\sqrt{\log n})\big).       \tag{85}
$$
The pair need not itself be coalescible by a short word.

Put $k=n+|q|$ and $U=\lfloor I/100\rfloor$. We may
assume $U\ge 10k$, as otherwise the conclusion holds.
Both members of the pair must belong to $Qrq$ for all
$|r|\le 2U$. Indeed, if one is missing, the history $rq$
holds the other through $h$ since $h+L\le\gamma n^2$.
It then isolates that point through $\lfloor L/16\rfloor$
by strict enlargement, as $|rq|+\lfloor L/16\rfloor\le L$.
This contradicts $|rq|<I$. A repeated member would give
the same contradiction directly on $Qq$.

In $Qq$ the first member has a partner mergeable within
$\lfloor L/16\rfloor$ letters by $|q|<I$. Apply (20) with
terminal word $q$, this pair of merging points and
$\lfloor U/(4k)\rfloor$ candidates, to every initial word
of length at most $U$. The extension budget for presence
is at most $U$ since $2n+|q|\le2k$. The resulting mergers
cost at most $L/16+U\le L/4$, so
$$
        \lfloor U/(4k)\rfloor\le A(U,\lfloor L/4\rfloor).
$$
Use (82). For $U/k\ge\sqrt n$ the exponential factor is
at most $\exp(-(c/\sqrt2)\sqrt{\log n})$. Smaller ratios
already give (85).

Under (2), [Part 15, Section 3](pr-41.md#3-the-cost-of-isolating-a-point)
gives $I=\Omega(n^2/\log n)$. Thus for some absolute
$c_2>0$, for every fixed $\gamma>0$ and eventually for
every word $q$ with
$$
                    |q|\le n\exp(c_2\sqrt{\log n}),                \tag{86}
$$
every pair on $Qq$ can be missed by a prepend of length
at most $\gamma n^2$. For example take $c_2=c_1/2$.
In particular each fibre of the fixed-price word $u$
meets every such $Qq$ in **at least three points**.
Otherwise its at most two representatives would give a
compulsory pair by (6), with $\gamma=1/(2P)$. Hence
$r(n\exp(c_2\sqrt{\log n}))\ge 3R$ under (2), including
when $m<2\alpha$. This conclusion uses the lower bound
on $I$ and leaves open the case of a shorter isolation time.

### 31. Changing the price on the last power interval

Let $A_*$ denote the last value of $R(p)$ on open intervals
in $(2,3)$, in the notation of
[T-INTEGER-RATIOS](../research/thm-integer-ratios.md).
The integer comparison ensures that $R(p)=A_*$ throughout
some $(p_0,3)$, and $A_*/\alpha$ is a positive integer.
Then at arbitrary state diameter,
$$
     \liminf r(n^s)/n\ge 2 A_* \qquad(1\le s<2).                   \tag{87}
$$
In particular a value below $3\alpha$ anywhere in (87)
implies $A_*=\alpha$. In that case for some $\delta>0$
the original fixed price satisfies
$$
                           e=O(n^{1-\delta}).                      \tag{88}
$$

Fix $s$ as in (87) and $0<b<(2-s)/6$ so small that
$3-b>p_0$. Put $K=\lfloor n^{3-b}\rfloor$. Minimize
$|Qw|+2n|w|/K$ and write $u',Z',R',e',H'$ as for $u$
with $P'=2n^3/K$. Thus $|u'|\le K/2$,
$H'=\lceil K/(2n)\rceil-1$, $R'/n\to A_*$ and $e'=o(n)$.
For the last two assertions compare with $r(K)$ from
below and a minimizer through $n^p$ from above, for
$p_0<p<3-b$.

Suppose along a subsequence some $|a|\le n^s$ has at least
$\sigma n$ singleton intersections with the $u'$-fibres
for fixed $\sigma>0$. First,
$$
                       e'=O_\sigma(n^b\log n).                    \tag{89}
$$
Here are the details of the contraction, allowing the
price to vary. Let $C'$ consist of those singletons.
For a word $w$ of length $O_\sigma(n^2)$, put $X=Qw$ and
$E=X\setminus Z'w$. By (8) with $E,Q$ and $T=n$, if
$E\ne\varnothing$ there is a word $g$ of length at most
$n^2$ sending at least
$$
     \frac{|E|d_n}n \big(|C'|-2P'\big)
$$
inputs of $E$ into $C'$ after appending $a$. Indeed every
comparison suffix $f$ has $|C'\setminus Qfa|\le2P'$
by (7) at the new price. At most $e'+O_\sigma(P')=o(n)$
points of $C'$ are missing in $Z'wga$, again by (7).
The number of hits minus this last bound is a lower
bound for $|X|-|Xga|$. Thus while $|X|\ge R'+A_* n/1024$
the drop is $\Omega_\sigma(n)$. Starting with $Q$, a
bounded number of steps gives $l=O_\sigma(n^2)$ with
$r(l)\le R'+A_* n/1024$.

Apply [T-FINITE-RANK-LOSS](../research/thm-finite-rank-loss.md)
from $l$ to $K$ with $T=n$. For large $n$ the total loss
$D=r(l)-r(K)$ is at most $r(K)/128$ and meets the
theorem's hypothesis since $d_n>1/2$. For
$t_0=\lceil 2(l+n\Delta)\log_2(2n)\rceil$ and
$t_0\le h\le K$ we have
$$
                  r(t_0)-r(h)\le n^{-2}+10Dh/K .
$$
If $|u'|\ge t_0$, optimality gives
$e'\le 2nt_0/K+n^{-2}+10D|u'|/K$. The last term is at
most $e'/2$ by $D\le n/128$. Shorter words already have
the desired cost. This proves (89).

Every point in $C'$ is required on $Qa$ under prepends
through $\lfloor H'/2\rfloor$. Its protection there lasts
through $B'=\lfloor c n^{2-2b}\rfloor$ for some fixed $c>0$.
Indeed the row uniform on $Z'$ of mass $n$ has bounded
atoms through $H'$. In
[L-UNAVOIDABLE-MASS](../research/lem-unavoidable-mass.md)
at $\lfloor H'/2\rfloor$ we have $G=O(n^b)$ and the
available length is $\Omega(n^{2-b})$. Thus
[T-PROTECTED-OUTPUT](../research/thm-protected-output.md)
applies, since $s<2-2b$. Use any one of these points
and $v=a$ in [Part 1, (4)](pr-41.md#1-a-finite-bound-on-occupied-fibres)
at the new price, with $j=0$,
$T=\lfloor B'/(4n)\rfloor$ and
$h=\lfloor B'/(4(n+|a|))\rfloor$. The budget fits,
$d_T=\Omega(n^{-2b})$ and $h=\Omega(n^{2-2b-s})$.
This gives
$$
             |C'|\le(e'+1)(1+R'/(h d_T))=o(n)
$$
by (89) and $2-s>5b$. The contradiction excludes a
linear number of singleton intersections. Every fibre
is hit, proving (87).

If $A_*=\alpha$, take fixed $2<p<3$ with $R(p)=\alpha$.
Repeat the finite rank estimate with $l=\lfloor n^p\rfloor$
and end time $\lfloor c n^3\rfloor$ for the small constant
$c$ of [Part 1, Section 2](pr-41.md#2-a-partition-with-many-singleton-intersections-has-small-price-cost).
Now $r(l)/n\to\alpha$ already. The same absorption using
$P>40/c$ gives $e=O(n^{p-2}\log n)$, which proves (88).

### 32. Counting exceptions on a fixed quadratic interval

Assume (88) and let $p$ be isolated on $Qv$ through
$B=\lfloor\beta n^2\rfloor\le H$ for fixed $\beta>0$.
Put $h=\lfloor B/(4(n+|v|))\rfloor$ and assume $h\to\infty$.
For any word $a$ with $|a|\le B/4$ let $M=|C(a)|$.
Uniformly over all these words,
$$
         M/n=O\left(n^{-\delta/3}+
                          \sqrt{(\log n)/h}\right),                \tag{90}
$$
decreasing $\delta$ to at most one in (88).

Indeed put $\sigma=M/n$ and assume $\sigma\ge n^{-\delta/3}$.
Repeat the contraction of Section 31 with the original price
and target rank $R+\alpha n/1024$. While the rank is above
target, $|E|\ge\alpha n/1024$. The hits number at least
$c_0\sigma n$ for a fixed $c_0>0$, by (7) and (8). For the
first $\lceil 3/(c_0\sigma)\rceil$ steps the lost allowance
is at most $e+O(1/\sigma)=o(\sigma n)$ by (88). Thus the
target is reached within $O(n^2/\sigma)$ letters. The
finite rank estimate and absorption at fixed price give
$e=O((\log n)/\sigma)$, with constants independent of
$\sigma$. Apply Part 1, (4) with $v,p$ above, $j=0$,
$T=\lfloor B/(4n)\rfloor$ and the indicated $h$.
It gives $\sigma=O((e+1)/h)$, proving (90).

In particular suppose, on a subsequence, that
$$
          |q|\le n\exp(c_2\sqrt{\log n}),\qquad
                |Qq|\le(3\alpha-\epsilon)n                        \tag{91}
$$
for fixed $\epsilon>0$ and $c_2$ as in (86). Then for
some constants $c_3,\beta'>0$, uniformly for $|a|\le\beta'n^2$,
$$
       |C(a)|\le n\exp(-c_3\sqrt{\log n}),\qquad
       |Qa|\ge 2R-n\exp(-c_3\sqrt{\log n}).                        \tag{92}
$$
Indeed (87) forces $A_*=\alpha$ and hence (88).
Some fixed-price fibre meets $Qq$ in at most two points
and the intersection is compulsory through $n^2/(2P)$.
By (85) take $|v|=I$ at the corresponding fixed quadratic
isolation budget, decreasing $\beta$ if necessary. Thus
$h\ge\exp(c_4\sqrt{\log n})$ for some $c_4>0$, giving (92)
by (90) and (6).

Let $W$ be the union of the two-point intersections of
$Qq$ with the fixed-price fibres. Under (91), (92) implies
that at least $(\epsilon-o(1))n$ fibres contribute such
intersections. For every $|w|\le\beta'n^2/2$,
$$
             |W\setminus Qwq|\le n\exp(-c_3\sqrt{\log n}).         \tag{93}
$$
Each missing member leaves its mate as a singleton in
$Qwq$ by (6). The bound is per word. It does not bound
the union of all the exceptional sets as $w$ varies.

### 33. Two different coalescing words on the longer interval

The hypothesis of Sections 29–30 can be weakened. Let
$E_1,E_2\subseteq Qq$ satisfy
$$
   Qrq\cap(E_1\cup E_2)\ne\varnothing\quad(|r|\le\gamma n^2),
   \qquad |E_i h_i|\le1\quad(i=1,2).                              \tag{94}
$$
Then (82) and (85) hold with
$k=n+|q|+\max_i |h_i|$ in place of $n+|q|$, for $k=o(n^2)$.
The same $L$ and the same graph on the full state set work.
Duplicate a nonempty part if the other is empty.

Write $E_i h_i=\{b_i\}$. At time $\tau$ of Section 29 use
$$
       V_i=\{x\in Qq:xh_i\in N^\epsilon_\tau(b_i)\}.
$$
These sets are disjoint and completely joined in the
suffix-$q$ graph at time $j=\tau+\max_i|h_i|$. In fact
every history $g$ ending in $q$ with $|g|+j\le L$ that
holds $x\in V_1$ must miss $E_1$. Otherwise $gh_1$ holds
$xh_1$ and hits $b_1$ in its image. Therefore $g$ holds
$E_2$ as a set, by (94) and $h+L\le\gamma n^2$.
Now $gh_2$ holds $b_2$ and so has no image point of
$V_2 h_2$. This excludes $V_2$ from $Qg$. Reversing
the indices gives the other direction. Disjointness
uses the existence of a history holding any one point.

In the proof of (83), $|dqh_i|\le S$. Thus each $Yq$
meets $V_i$ in at least $D$ points, by applying the
lower bound at time $\tau$ to $Yqh_i$ with external
root $b_i$ and lifting. On $Y$ we obtain the two sides
at time $j+|q|\le\tau+k$. The next lift still costs
at most $n+|d|$, well within the allowance $S/2-k$.
This proves (82) with the new $k$.

For (85) again take $U=\lfloor I/100\rfloor\ge10k$,
the other case being immediate. If $Qrq$ misses $E_i$
for $|r|\le2U$, it holds $E_{3-i}$ as a set. Appending
$h_{3-i}$ gives a held point, isolated by strict enlargement
through $\lfloor L/16\rfloor$ at cost less than $I$.
Consequently $b_1\in Qrqh_1$ for every such $r$.
Since $|qh_1|<I$, use (20) with the terminal word $qh_1$
and a neighbour of $b_1$ on that image. This gives the
same lower bound $\lfloor U/(4k)\rfloor$ as in Section 30,
proving (85).

Under (2), decrease $c_2$ in (86) if needed. Whenever
$|q|,|h_1|,|h_2|\le n\exp(c_2\sqrt{\log n})$, for every
fibre $F_0$ of $u$ there are three points in $Qq\cap F_0$
on which **both** $h_1,h_2$ are injective. Indeed a cover
by two fibres from the two words would satisfy (94) with
$\gamma=1/(2P)$ by (6), contrary to (85). Use the bipartite
matching argument of Section 19. In particular a
three-point intersection stays injective under every
individual word in this range. The same argument gives
(54)–(55) with these larger length bounds under (2),
using (32) for the inverse targets instead of (6).

### 34. Increasing the probability along a triple

Return to the original fixed-price word. We give the
counting argument with its own parameters. Put $X=Qa$,
$m_0=|X|$, $s=|a|$, and take an integer $T\ge1$.
For some $j\ge1$ suppose that
$$
       2(T\Delta+s)+j\le H,\qquad
       b=\max_{|w|\le T\Delta}(m_0-|Xwa|).
$$
Suppose $X$ has $M\ge1$ disjoint triples mergeable through
$j$, by possibly different words. Let $W$ be the union
of its two-point intersections with the fibres of $u$.
On $W$ write $\bar x$ for the other point of the pair.
If $T\ge c_0 n$ with $c_0>0$ fixed, there are fixed
$c,C>0$ such that
$$
             |X\setminus W|+b+e+1
                          \ge c n (M/n)^C .                       \tag{95}
$$

**One law.** Apply (8) with $Z,X$ and set
$p_x=\Pr(x\in Zga)$ for $x\in X$. Write
$d=R d_T/m_0$, bounded below by a positive constant.
The maps $ga$ are injective on $Z$. The comparison
suffix $f$ loses at most $b$ points on $X$ after appending
$a$. Thus
$$
           \sum_{x\in X}[d-p_x]_+\le db,\qquad
           \sum_{\{x,\bar x\}\subseteq W}
                [1-p_x-p_{\bar x}]_+\le e+1,                     \tag{96}
$$
where the second sum counts each designated pair once.
Indeed in any realization at most $e+1$ fibres are
missed by $Zga$ by (6). For **any** triple $x,y,z$
of distinct points in $X$ coalescing within
$j+T\Delta+s$ we also have
$$
                           p_x+p_y+p_z\le1.
$$
This follows by independence on each realization,
using the total length in the hypotheses.

Fix $\theta>0$ with $4\theta\le d$ and $\theta<1/8$,
independent of $n$. Delete $X\setminus W$ and both
members of every pair where a probability is below
$2\theta$ or the sum is below $1-\theta$. The deleted
set $E_0$ has size $O(|X\setminus W|+b+e+1)$ by (96).
Among the remaining points, for any such triple,
$$
              p_{\bar y}\ge1-\theta-p_y
                              \ge p_x+p_z-\theta\ge p_x+\theta.   \tag{97}
$$
This estimate only uses the triple and the mate of one
of its vertices.

**Transport of a disjoint family.** For $E\subseteq X$ let
$V(E)$ consist of points outside $E$ belonging to no
triple in $X\setminus E$ mergeable within $j+T\Delta+s$.
If $b\le M$ then
$$
                        |V(E)|=O((n/M)(b+|E|)).                  \tag{98}
$$
Write $V=V(E)$, assumed nonempty, and let $D$ be the
union of the $M$ given triples. By (8) with $V,X$
there is a word $g$ of length at most $T\Delta$ sending
at least $(|V|d_T/m_0)(3M-b)$ inputs from $V$ into $D$
after appending $a$. This uses $|Xfa\cap D|\ge3M-b$
for every comparison suffix $f$.

At most $b+|E|$ of the triples in $D$ fail to lie in
$(X\setminus E)ga$. No point of $V$ can reach a member
of a fully covered triple. Otherwise, choosing that point
as one lift and two more lifts outside $E$ gives a
forbidden triple through $j+T\Delta+s$. At most
$3(b+|E|)+b$ inputs of $X$ can hit the remaining triples,
since the total excess multiplicity in $Xga$ is at most
$b$. This proves (98).

Set $E_{i+1}=E_i\cup V(E_i)$ together with the mates
of all the new points. If the points outside $E_i$
have probability at most $1-i\theta$, then those left
outside $E_{i+1}$ have probability at most
$1-(i+1)\theta$ by (97). The mate used there lies
outside $E_i$ since each $E_i$ is closed under taking
mates in $W$. After $\lfloor1/\theta\rfloor+1$ steps
we must have deleted all of $X$. As $m_0\ge R=\Omega(n)$,
iterating (98) proves (95). The case $b>M$ is immediate
after taking $C\ge1$.

### 35. A finite gap above twice the reference rank

On the cubic sequence, for an absolute $c_2>0$ as in (86)
and some fixed $C_0>0$, we have eventually
$$
              r(n\exp(c_2\sqrt{\log n}))
                          \ge 2R+\frac{n}{(\log n)^{C_0}} .        \tag{99}
$$
No singleton-density assumption is used. For the proof
only the case of (91) with $\epsilon=\alpha/2$ needs work.
Take a minimizer $q$ in that range. If it has higher rank
the gap from $2R$ is already linear.

In fact in case (91) we prove the gap on a larger interval.
Use (88), (92) and write $E_*=n\exp(-c_3\sqrt{\log n})$.
Take any $|a|\le n^2/\log n$. Fix $T=\lceil c_0 n\rceil$
and $j=\lfloor c_0 n^2\rfloor$ for $c_0>0$ sufficiently
small in terms of $\beta',P$. Then Section 34 applies,
with $2|a|+T\Delta\le\beta'n^2$, and (46) gives
$M=\Omega(n/\log n)$. Write $g=|Qa|-2R$, allowing negative
values. By (92) the return loss is at most $g+E_*$.
The sum of the excesses above two over fibres meeting
$Qa$ at least three times is $g+|C(a)|$. Each such fibre
contributes at most three times its excess to $|X\setminus W|$,
so
$$
            |X\setminus W|\le 3g+4E_*,\qquad b\le g+E_*.
$$
Apply (95). Since $E_*+e+1=o(n/(\log n)^A)$ for every
fixed $A>0$, we obtain $g\ge n/(\log n)^{C_0}$ after
increasing the exponent. All the estimates are uniform
on this longer interval in case (91). This proves (99).

For this argument a fixed positive lower bound on the
probability in (96) matters. A smaller merger budget
reduces the allowed $T$, which can increase the number
of iterations before (97) exhausts the probabilities.
The conclusion still allows rank density $2\alpha$.

### 36. Transporting a set of points with high probability

There is a stronger argument for the logarithm in (99).
It also works when $W$ is much smaller than the ambient
image. Take $L_1=\lfloor\lambda n^2\rfloor\le H/4$ for
fixed $\lambda>0$, $1\le E\le n$, and $W\subseteq Qa$.
Suppose
$$
          |W\setminus Qra|\le E\qquad (|r|\le L_1).               \tag{100}
$$
There exist fixed $c,\delta>0$, depending only on the
sequence and $\lambda$, for which $|a|\le\delta n^2$
implies
$$
     |W|-|Wf|=O\big(n(E/n)^c\big)\qquad (|f|\le\delta n^2).        \tag{101}
$$
Suppose further that $W$ is partitioned into pairs, with
$$
   \#\{\text{pairs missed by }Zra\}\le E\qquad (|r|\le L_1).       \tag{102}
$$
Then every collection of disjoint triples in $W$ mergeable
through $\delta n^2$ has size
$$
                             O\big(n(E/n)^c\big).                  \tag{103}
$$
The merging words in (103) may all differ. In (101) the
same word must incur the whole loss.

**Probabilities measured after a variable word.** Use (8)
with $Z,Q$ and $T_0=\lfloor L_1/(4n)\rfloor$, fixing the
law of $g$ and its comparison suffix. For any $|w|\le L_1/2$
write $p_w(x)=\Pr(x\in Zgw)$ on $Q$. For $w$ ending in
$a$ we have
$$
          \sum_{x\in W}[d-p_w(x)]_+\le dE,\qquad
                              d=R d_{T_0}/n .
$$
Indeed use (100) with the comparison suffix and the part
of $w$ preceding its last $a$. The count on $Z$ is a hit
indicator by (6). Under (102) the second sum of (96), with
these probabilities and the designated pairs, is at most
$E$ by the length of $gw$.

Choose a fixed $\theta>0$ with $4\theta\le d$ and
$\theta<1/8$. Except at $O(E)$ points of $W$ we have
$p_w(x)\ge2\theta$ and in the paired case also
$p_w(x)+p_w(\bar x)\ge1-\theta$. Delete both endpoints
of a failing pair. These exceptions can depend on $w$.
Put $J=\lfloor1/\theta\rfloor+1$ and now choose
$\delta>0$ with $(3J+2)\delta<\lambda/2$.

**Moving many points at once.** Suppose we have a
deterministic word $w$ and a set $U\subseteq Q$ on which
$p_w\ge i\theta$ for some $i\ge1$. Start with $w$ empty
and $U=\{x:p_w(x)\ge\theta\}$. Its size is $\Omega(n)$
since $\sum_x p_w(x)=R$ and $\theta\le R/(4n)$.
Take $M$ disjoint groups of two or three points each in
$W$, with union $D$, and assume $M\ge E$.

Choose one realization with $V=U\cap Zgw$ of size at
least $\theta|U|$. Use (8) with $V,Q$ and
$T=\lfloor\delta n\rfloor$. There is a word $r$ of
length at most $\delta n^2$ such that
$$
              |Vra\cap D|\ge
                  (|V|/n)d_T(|D|-E)
                   \ge c_0 |U| M/n
$$
for a fixed $c_0>0$. The lower bound on the comparison
side is (100). The map $ra$ is injective on $V$ by
the remaining price budget. Fix this $r$ before
computing the new probabilities. At $w'=wra$ each hit
has probability at least $i\theta$, since every sample
containing its chosen supplier at $w$ makes that hit.
In particular there is no conditioning of the original
law on the event used to choose $V$.

At least $c_0 |U| M/(3n)-O(E)$ distinct groups have a
hit and no exceptional points for $p_{w'}$. We now give
two ways to obtain points of probability at least
$(i+1)\theta$.

* For (103), use the given triples as groups. Each triple
  $x,y,z$ has $p_{w'}(x)+p_{w'}(y)+p_{w'}(z)\le1$ by its
  merger and (6). With $x$ a hit, take $\bar y$ at $w'$.
  Equation (97) gives the increase. The new points are
  distinct by disjointness and the matching of mates.
* For (101), use pairs with the same image under $f$,
  chosen disjointly within the fibres on $W$. There are
  at least $(|W|-|Wf|)/2$ such pairs. In a successful
  pair $x,y$ the two events at $w'$ are disjoint by
  injectivity of $gw'f$ on $Z$. Hence
  $p_{w'f}(xf)\ge p_{w'}(x)+p_{w'}(y)\ge(i+2)\theta$.
  At most $1/\theta$ successful pairs give any one
  output, since all their input events are disjoint
  and each pair contributes at least $\theta$.

Each operation adds at most $3\delta n^2$ letters.
This verifies all length conditions through $J$ steps.
The set sizes satisfy $u_1=\Omega(n)$ and
$$
              u_{i+1}\ge c_1(M/n)u_i-C_1 E ,
$$
with fixed $c_1\le1,C_1>0$. As $J\theta>1$ we have
$u_J=0$, whence $n(M/n)^{J-1}=O(E)$. This proves both
bounds with $c=1/(J-1)$, including $M<E$ directly.

**Application to the rank.** The conclusion of (99)
improves to
$$
           r(n\exp(c_2\sqrt{\log n}))
                         \ge 2R+\Omega(n/\log n).                 \tag{104}
$$
As in Section 35, assume (91) with $\epsilon=\alpha/2$
and take any $|a|\le n^2/\log n$. Let $W$ consist of
the paired intersections of $Qa$ with the fibres of $u$.
By (92) we have (100) for $L_1$ a sufficiently small
fixed multiple of $n^2$. Every lost point leaves a
singleton in $Qra$. Equation (102) follows from (6)
with allowance $e+1$. Thus $E/n\le\exp(-c_5\sqrt{\log n})$
for some $c_5>0$ by (88) and (92).

By (46) there are $\Omega(n/\log n)$ disjoint triples
on $Qa$ mergeable through $\delta n^2$. By (103) only
$o(n/\log n)$ of these can lie in $W$. Thus
$|Qa\setminus W|=\Omega(n/\log n)$, and the count in
Section 35 gives $|Qa|\ge2R+\Omega(n/\log n)$ throughout
this larger interval under (91). This proves (104).

### 37. Lifting whole sets through a long word

Write $G(t)$ for the graph on $Q$ joining distinct states
mergeable within $\lfloor tn^2\rfloor$ letters. Fix $0<s<t$,
let $X\subseteq Q$ and take a word $w$ of length $O(n^2)$
such that
$$
             \max_{z\text{ prefix of }w}
                           |E(G(t)[Xz])|=o(n^2).                 \tag{105}
$$
There exists $D\subseteq Xw$ of size $o(n)$ such that
$$
    X\cap w^{-1}C\text{ is a clique of }G(t)
    \quad\text{for every clique }C\text{ of }G(s)[Xw\setminus D].
                                                                    \tag{106}
$$
The exceptional set is common to all terminal tests and all
choices of initial labels. In particular, a terminal point
outside $D$ has an entire fibre which is a clique on $X$.

Take an inclusion-maximal family of disjoint one- or two-point
subsets of $Xw$, each a clique of $G(s)$ whose preimage in $X$
contains a nonedge of $G(t)$. Let $D$ be their union. This
gives (106) by considering the images of two offending inputs.
Choose one witnessing pair per selected subset. The two
trajectories of one pair may coincide eventually, but trajectories
of different pairs are disjoint at every cut, since their final
points are disjoint.

If there are $\Omega(n)$ pairs, each sees at least
$g=\lfloor tn^2\rfloor-\lfloor sn^2\rfloor$ distinct ordered
physical pairs in $G(t)$ along the word, orienting each
witness once. Indeed merger distance drops by at most one
per letter. As in [Part 12, Section 1](pr-41.md#1-a-weighted-comparison-at-the-cuts-of-a-word),
even after forbidding $g/2$ ordered pairs we have
$\Omega(n^3)$ remaining pair-cut incidences. At a common cut
we get a matching of size $\Omega(n)$ since $|w|=O(n^2)$.
Repeat $n$ times, retaining $\lfloor c n\rfloor$ ordered
pairs each time and forbidding all previous choices, with
$c>0$ sufficiently small. On two copies of $Q$ and the $n$
indices this gives $\Omega(n^2)$ edge-disjoint triangles.
Every triangle at any index uses an edge in the image at
its chosen cut, so (105) bounds the total number by $o(n^3)$.
This contradicts the [triangle removal lemma](https://doi.org/10.1017/CBO9781139506748.002).
It proves (106) directly for each fixed bound on $|w|/n^2$.
This use of common trajectories follows
[Su, Lemma 3](https://hexagonmath.org/pdf/2612.08622v1#page=1).

### 38. A rank bound across several quadratic intervals

Suppose for some fixed $\beta>0$ there is an isolated output
on $Qv$ through $B=\lfloor\beta n^2\rfloor\le H$ with
$$
                          (n+|v|)\log n=o(n^2).                    \tag{107}
$$
This holds under (91) by (85). Fix $0<s<t<\beta/4$ and
$a$ of length $o(n^2)$, and use (105) with $X=Qa$.
For every such $w$ of length $O(n^2)$,
$$
 \begin{aligned}
  &\#\{F_0\text{ fibre of }u:|Qaw\cap F_0|\le1\}=o(n),\\
  &\hspace{44mm}|Qaw|\ge2R-o(n).                                 \tag{108}
 \end{aligned}
$$
If also $e=o(h)$ for $h=\lfloor B/(4(n+|v|))\rfloor$,
the first line holds with the test that $Qaw\cap F_0$
is a clique of $G(s)$, allowing the empty set and singletons.
Uniformity holds over families with common length and sparsity bounds.
The second line follows from the first by counting. Note
that (107) does not require (91).

Suppose first there are linearly many fibres as in the first
line. Empty intersections number $O(1)$ by (6). Let
$\mathcal D$ consist of the singleton intersections' fibres.
Start with a current word $z$ of length $O(n^2)$, initially
empty. As in Section 31 put $E=Qz\setminus Zz$.
Use (8) with $E,Q$, $T=n$, when $E$ is nonempty. There is
some $|g|\le n^2$ such that at least
$$
                     (|E|d_n/n)(|\mathcal D|-O(1))
$$
inputs of $E$ reach $\bigcup\mathcal D$ under $gaw$.
Indeed $Qfaw$ misses only $O(1)$ fibres by (6). At most
$e+O(1)=o(n)$ fibres are missed by $Zzgaw$. By uniqueness,
each hit reaches a point of $Zzgaw$ except for at most
$e+O(1)$ distinct outputs. Thus while $|Qz|\ge R+\alpha n/1024$
one application of $gaw$ drops the rank by $\Omega(n)$.
A bounded number of applications and the finite rank
estimate in Section 31 give $e=O(\log n)=o(h)$ by (107).

Thus in either contrary case we have $e=o(h)$ and a linear
family $\mathcal D$ of fibres whose terminal intersections
are cliques of $G(s)$. Remove those containing any point of
$D$ from (106). The remaining family still has size
$\Omega(n)$ and **all** $X\cap w^{-1}F_0$ for its members
are cliques of $G(t)$.

Use the enlargement in [Part 1, Section 1](pr-41.md#1-a-finite-bound-on-occupied-fibres)
to obtain $Zb\ \dot\cup\ W$ with $|W|=h$, $|b|\le B/4$,
independent through $\lfloor B/2\rfloor$. Apply (8) with
$W,Q$ and $T=\lfloor\beta n/8\rfloor$. By the same count
some $g$ sends $\Omega(h)$ inputs of $W$ under $gaw$ into
the specified fibres. At the cut just after $ga$, two
inputs of $Zb\cup W$ headed to the same such fibre would
be equal or adjacent in $G(t)$ by (106). This is impossible
since $|ga|+tn^2\le B/2$. Thus all the hits by $W$ use
different fibres missed by $Zbgaw$. There are at most
$e+O(1)=o(h)$ such misses by (6), a contradiction.

The singleton argument uses a common rank drop. For a
general clique the individual merger words might all differ,
so we used the separate condition on $e$.

### 39. The intermediate integer when a short rank is below three

Use (107) and choose the word $a$ at the minimum subquadratic
density $m$ by the [stable image obstruction](../research/lem-stable-obstruction.md).
Thus $|a|=o(n^2)$, $|Qa|/n\to m$, and for some fixed $t$
as in Section 38 the graph $G(4t)[Qa]$ has $o(n^2)$ edges.
For each fixed $j$ use the family
$$
   \mathcal W_j=\{a f_1 a\cdots f_j a:
                            |f_i|\le\lfloor tn^2\rfloor\}.
$$
For $c\in\mathcal W_j$, (105) holds after its first $a$.
Indeed each subsequent cut has image in $Qa z$ with
$|z|\le tn^2+|a|$. Lifting one input per state sends the
edges at that cut to distinct edges of $G(4t)[Qa]$.
Thus (108) holds on $Qc$. If $q$ is any suffix of $c$,
then
$$
 \big|\{x\in Qq\setminus Qc:
        x\text{ belongs to a two-point intersection of }
                     Qq\text{ with a fibre of }u\}\big|=o(n).      \tag{109}
$$
In fact each affected fibre has at most one point in $Qc$.
The bound permits a different exceptional set for every $c$.
Any prescribed word of length $o(n^2)$ can be included
as a final suffix by omitting the last $a$ after this word.
The cut argument and (109) still apply in this case.

Pass to limits $\rho_j=\lim\min_{c\in\mathcal W_j}|Qc|/n$
and put $\rho=\lim_{j\to\infty}\rho_j$ as in
[Part 12](pr-41.md#transporting-clique-weights-through-quadratic-time),
decreasing $t$ to meet its hypotheses. For each fixed $j$,
(108) gives $\rho_j\ge2\alpha$. Therefore
$$
           \rho/\alpha\text{ is an integer at least two}.         \tag{110}
$$
Integrality is Part 12, (6), using the comparison with
copies of $a$ inserted. In particular under (91),
$\rho\le m\le3\alpha-\epsilon$, so $\rho=2\alpha$.
There are only two possibilities for the initial value of the
normalized clique program of Part 12, namely $\alpha$ and
$2\alpha$. This uses $\rho/b(t')\in\mathbb N$ at sufficiently
small positive continuity points $t'$ and $b(t')\ge\alpha$.

Here is a further description in the case $\rho=2\alpha$.
One can choose $c$ in these families by a slow diagonal,
$Y=Qc$, $|Y|=2R+o(n)$, so that for **every** word $z$
of length $o(n^3)$,
$$
         \sum_{F_0\text{ fibre of }u}
                    \big||Y\cap z^{-1}F_0|-2\big|=o(n).           \tag{111}
$$
Indeed [Part 12, Section 3](pr-41.md#3-coupling-with-the-copies-of-the-short-word-in-place)
with $x=\mathbf1_Z$ gives laws on words $g$ with
$\|\mathbb E\mathbf1_Z M_g-\tfrac12\mathbf1_Y\|_1=o(n)$.
Take $j$ and the number of groups of routes to infinity
slowly enough that all these words and $c$ have length
$o(n^3)$. For any such $z$, (6) gives
$R-|Zgzu|\le e+P|gz|/n^2=o(n)$ uniformly over the law.
Thus $\mathbf1_Z M_{gzu}$ has distance $o(n)$ from
$\mathbf1_Z$ in $\ell^1$. Apply $M_{zu}$ to the approximation
and use contraction to obtain (111). The law and $Y$ do
not depend on $z$. Multiplicities in (111) are counted on
the inputs, so the two inputs can have the same image.

### 40. A merger creates a triangle of persistent points

Return to the notation of Sections 25 and 27. Suppose one
pair on $Qq$ violates (68). Let $d$ be another word and take
an integer $T$ such that
$$
   T\log n=o(n^2),\qquad n+|q|+|d|=o(T),\qquad
                            |W(d,T)|\ge\rho n                      \tag{112}
$$
for fixed $\rho>0$. Then for every $x\in W(d,T)$ and
$y\in Qd\setminus\{x\}$,
$$
                             \mu(x,y)=\Omega(T).                   \tag{113}
$$
The conclusion is uniform. In particular the larger word
length $|d|$ here need not be linear. A more general comparison
allows $x\in W(a,T)$ and $y\in Qa\setminus\{x\}$ for any
$|a|=o(T)$.

Suppose such $x,y$ merge under $f$ of length $o(T)$ and
put $M=n+|q|+|d|+|a|+|f|$. Prepend $d$ and a route to
$a$ to mark $y$ from a member of $W=W(d,T)$. Call the word
$z$. The original $x$ survives. Both points belong to every
$Qrz$ for $|r|\le KM$ for every fixed $K$ eventually.
They are adjacent in the graph with empty suffix at time
$|f|$.

Use marks as in Section 27. We have
$e_K(W)=0$ for fixed $K$. Also $D_*\ge1$ in (75). Indeed
prepend another $d$ and a route to $z$ sending a member
of $W$ to $x$. The point $y$ survives, so lifting its
preimage gives a neighbour of that member of $W$ in $Qd$
by a merger of cost $O(M)$. Thus the comparison of marked
degrees and the transport estimate (72) in Section 27 apply.
They do not use the triangle hypothesis.

For clarity, take $s,D,A$ there, with $D\ge1$ and $A\ge1$.
At cost $O(M)$ some word $w$ has a centre with at least
$(A-1/8)D$ marked neighbours at time $s+O(M)$. Send this
centre to $x$ by a route followed by $z$. Apply (72) with
error $D/8$. On the resulting word $w'$ the point $x$
has a set $U$ of at least $(A-1/4)D$ marked neighbours
in the empty suffix graph at time $s+O(M)$. The point $y$
still survives. Apply (72) again at $x$ with the word $f$.
There is a $u_0\in U$ with $u_0 f$ adjacent to $xf=yf$
at time $s+O(M)$, since $(A-3/8)D>0$. By (69) this
$u_0$ is distinct from and adjacent to both $x$ and $y$
at time $s+O(M)$.

In this last application it matters that the graph time can
be kept below $L/4$ for the triangle hypothesis in Section 27.
Run the interval selection there on $[L/8,3L/16]$ instead,
starting the degree comparison at $\lfloor L/8\rfloor$.
The lower bound one above holds there too, $M\log n=o(n^2)$
still suffices, and the finitely many $O(M)$ increments
stay below $L/4$. Thus $x,y,u_0$ on $w'$ satisfy the triangle
hypothesis. Their persistence follows from their marking
cuts or the final $a$, since all costs including any fixed
$KM$ are $o(T)$. Section 27 now contradicts the assumed
failure of (68). This proves (113).

For example, under (91) take $I$ as in Section 30 for
$\gamma=1/(2P)$. If $n+|q|=o(I)$, all points of the
two-point intersections on $Qq$ persist through
$T=\lfloor I/2\rfloor$. Indeed a missing endpoint would
isolate its mate at a smaller cost, as in Section 30.
These points number $\Omega(n)$ by (92), and (85) gives
$I\log n=o(n^2)$. Hence they are simultaneously isolated
on $Qq$ through $c I$ for a fixed $c>0$. Each also has
a neighbour through $I+\Delta$. It has one through
$\lfloor L/16\rfloor$ by minimality of $I$, so can be
removed by a prepend consisting of an isolating word of
length $I$ and a route to that neighbour. Routing the
removed point to a preimage of the isolated output of
the same word and appending that word gives a partner
by requiredness. Here requiredness follows from (35) for
the isolating word, using the longer budget of (32).
Thus the minimum merger time at each of these points
is of order $I$.

### 41. Two alternatives on different word images

The argument of Section 36 permits a change of word when
passing to a mate. Use the required protected point of (32)
and a nonnegative row $\mu$ of mass $R\ge\alpha_0 n$ with
$\alpha_0>0$ fixed. Write
$$
        s_w(x)=(\mu M_w)_x,\qquad
        s_w(x)\le1 \quad (x\in Q,\ |w|\le H).
$$
One can take $\mu=\mathbf1_Z$ for a set independent through
$H$. In this section $B$ in (32) may itself be subquadratic.
Take $1\le L_0\le L\le B\le H$ with $n+|v|=o(L)$. The two
length bounds play different roles. The triple argument
uses $L$, whereas the repeated tests use only $L_0$.

There are constants $c,\delta>0$ depending only on $\alpha_0$
with the following property. Fix words $a,b$ with
$|b|\le\delta L_0$. Write $A=|a|+n\Delta$. On $Qa\times Qb$
take weights $\omega_{xy}\ge0$ with row and column sums at
most one. Let $m=\sum_{x,y}\omega_{xy}$. Suppose for every
$|r|\le L_0$ we have
$$
 \begin{aligned}
         \sum_{x\notin Qra,\,y}\omega_{xy}&\le E,\\
         \sum_{x,y}\omega_{xy}
             [1-s_{ra}(x)-s_{rb}(y)]_+&\le E                      \tag{114}
 \end{aligned}
$$
with $1\le E\le n$. Then
$$
      \frac{m}{n}=O\left(
          \frac{A\log n}{L}+\frac{A}{L_0}+(E/n)^c\right).         \tag{115}
$$
For $\mu=\mathbf1_Z$ the second sum counts simultaneous
absences, with weights. A set $W\subseteq Qa$ with an
injective assignment of mates in $Qb$ corresponds to unit
weights on that assignment. The two alternatives need not
coalesce.

There is also a one-word case. For weights $0\le t_x\le1$
on $Qa$ with $m=\sum_x t_x$ assume only
$\sum_x t_x[1-s_{ra}(x)]_+\le E$ for $|r|\le L_0$.
Then (115) holds with $c=1$, with no word $b$ needed.
This uses a deficit from one at the single output.

**Covering an image by marks at several cuts.** Put
$t_x=\sum_y\omega_{xy}$ in the two-word case. Use (8)
with $\mu,\mathbf1_Q$ and $T=n$, and write $g_0$ for the
random word. For a deterministic $w$ put
$p_w(x)=\mathbb E s_{g_0 w}(x)$. Fix $0<\theta<1/8$ with
$4\theta\le\alpha_0 d_n$, put $J=\lfloor1/\theta\rfloor+1$
and take $\delta=1/(100J)$. We can take $\theta$ depending
only on $\alpha_0$ since $d_n\ge1-\exp(-1)$.

Assume $m\ge2E$. Take $k=\lceil K n/m\rceil$ with a
sufficiently large constant $K$. We may suppose
$$
         (k+1)A\le \frac{\delta}{8}
                      \min\{L/\log n,L_0\},                       \tag{116}
$$
since otherwise the first two terms in (115) suffice.
Use the first line of (114), automatic in the one-word
case, on the comparison suffix in (8). This gives
$\sum_x t_x p_a(x)\ge 4\theta(m-E)$.
Hence $V=\{x:p_a(x)\ge\theta\}$ has $t$-mass at least
$\theta m$. Whenever $|g_0|+|a|+|z|\le H$ throughout the
law, at most $1/\theta$ members of $V$ can have the same
image under $z$. Indeed their $p_a$ values sum to at most
one at that image.

Start with $d$ empty. Prepend $ag$ to $d$ a total of $k$
times, with $|g|\le n\Delta$. At the cut after each
designated $a$ mark $x\in Qa$ with weight $t_x$. Follow
marks by the remaining suffix even if a longer prefix
would not supply their origins. For a final point $z\in Qd$
let $h_z$ be the sum of weights of its marks and put
$u_z=[1-h_z]_+$, extending $u$ by zero outside $Qd$.
On prepending, this row can only decrease coordinatewise.

If some $|g|\le n\Delta$ has $u(Qgd)<u(Q)/2$, use it.
Otherwise apply (8) with first row $t$ restricted to $V$,
second row $\mathbf1_Q$ and $T=n$. Append $d$ and test the
column of $u$ values. For every comparison suffix $f$ the
contribution from $Q$ is at least $u(Qfd)\ge u(Q)/2$.
Thus some $g$ satisfies
$$
              \sum_{x\in V} t_x u_{xgd}
                         \ge \theta m d_n u(Q)/(2n).
$$
At each output the added weight from $V$ is at most
$1/\theta$ by (116) and the multiplicity bound. For
$0\le u_z\le1$ and $0\le h\le1/\theta$ we have
$\min(u_z,h)\ge\theta u_z h$. Thus in either case $u(Q)$
decreases by a factor at most $1-c_0 m/n$ with $c_0>0$
fixed. At the end $u(Q)\le n\exp(-c_0K)$.

By (45) there are at least $c_1 n$ disjoint triples on
the final $Qd$ mergeable within $j=\lfloor\delta L\rfloor$
letters, for a fixed $c_1>0$. In (42) use $T=n$ and
$\lceil\log n\rceil$ iterations. The length there is at
most $\delta L/2$ by (116), $n+|v|=o(L)$ and the base in
(45) is at least $1/(4(n+1))$. The same proof of (45)
works with $\mu$ in place of $\mathbf1_Z$. Its use of
independence is just the unit bound on the tested output
in the common prepend. Thus $c_1$ can be fixed before $K$.
Choose $K$ with $2\exp(-c_0K)<c_1/2$. Keep $M\ge c_1 n/2$
triples whose endpoints all have $h_z\ge1/2$.

In the one-word case, for each retained endpoint $z$,
$s_d(z)$ is at least $s_{d_1a}(x)$ for each of its marks
from $x$ at a cut $d=d_1 a d_2$. Multiply $1-s_d(z)$ by
the mark weights and sum. Across all endpoints this gives
$\sum_z (1-s_d(z))\le2kE$, summing over retained endpoints
only. The three readings on each triple sum to at most one
because $d$ followed by its merger fits through $H$.
Thus $2M\le2kE$, proving the one-word bound.

**Changing the branch.** In the two-word case split the
weight $t_x$ at each cut into its parts $\omega_{xy}$. At
a designated cut $d=d_1 a d_2$ and for $|w_0|\le L_0/2$,
all but $O(E)$ weight satisfies
$$
 \begin{aligned}
    p_{w_0d_1 a}(x)&\ge2\theta,\\
    p_{w_0d_1 a}(x)+p_{w_0d_1 b}(y)&\ge1-\theta.                  \tag{117}
 \end{aligned}
$$
For the first inequality use (8). Failure requires
$x\notin Q f w_0d_1 a$ with probability at least $1/2$
for the comparison suffix $f$. Apply the first line of
(114). For the second inequality use the same realization
of $g_0$ on both branches and the second line of (114).
Both prefix tests fit through $L_0$ by (116).
Call an endpoint regular if at least $1/4$ weight at its
cuts satisfies (117). Since $h_z\ge1/2$, at most $O(kE)$
retained endpoints fail to be regular for any fixed $w_0$.

Start with $w$ empty and $\Omega(n)$ points with
$p_w\ge\theta$, using total mass $R$. Suppose $U_i$ is a
set of $u_i$ points with $p_w\ge i\theta$. For any
$|f|\le n\Delta$ at most $2kE$ retained endpoints are
missing from $Qfd$, by the first line of (114) applied
to $fd_1$ at every cut. If $2kE>M$ then (115) follows
directly. Otherwise apply (8) to $U_i,Q$ with $T=n$,
testing the retained endpoints after appending $d$.
Some $|r|\le n\Delta$ sends at least a fixed positive
fraction of $U_i$ by $rd$ to these endpoints. Every
output has at most $1/\theta$ such inputs by the unit
bound on $p_{wrd}$. This gives at least $c_2u_i$ distinct
hits, each with $p_{wrd}\ge i\theta$.

At least $c_2u_i/3-O(kE)$ triples have such a hit $X$
and are regular at all three endpoints for $w_0=wr$.
Call the two other points $Y,Z_0$. By the merger their
three $p_{wrd}$ values sum to at most one. The value at
$Z_0$ is at least $2\theta$ by its regularity. For each
mark satisfying (117) at $Y$, originating at $x$ with
alternative $y$, we have $p_{wrd}(Y)\ge p_{wr d_1a}(x)$.
Hence
$$
       p_{wr d_1 b}(y)\ge1-\theta-p_{wrd}(Y)\ge(i+1)\theta .
$$
These alternatives have total weight at least $1/4$ per
triple. Choose a cut carrying at least a $1/k$ fraction
of this weight. At this cut each $y$ receives weight at
most one, and all readings use the **same** new word
$wr d_1 b$. The suffix $d_2$ is dropped. The length
increase in a step is at most $3\delta L_0$, so throughout
$J$ steps the prefix $wr$ fits through $L_0/2$ and all
unit bounds including the mergers fit through $H$.

Thus $u_{i+1}\ge(c_3/k)u_i-C_3E$ for fixed $0<c_3\le1$
and $C_3>0$. Since $u_J=0$, this gives $n/k^{J-1}=O(E)$.
Substitution of $k$ proves (115) with $c=1/(J-1)$.

### 42. Three representatives for two prescribed maps

Keep the hypotheses on $\mu,B,L$ in Section 41. Let
$q,h_1,h_2$ be fixed words for the instance. Give a finite
family $F_i\subseteq Qq$ weights $\lambda_i\ge0$ such that
$\sum_{i:x\in F_i}\lambda_i\le1$ for every $x$. Write
$s_w(F)=\sum_{x\in F}s_w(x)$. Suppose
$$
      \sum_i\lambda_i[1-s_{r q}(F_i)]_+\le E
                         \qquad (|r|\le L),\qquad 1\le E\le n .    \tag{118}
$$
For disjoint sets with unit weights and $\mu=\mathbf1_Z$
this says that $Zr q$ misses at most $E$ sets for each $r$.
Put $D=|q|+\max_j|h_j|+n\Delta$ and $\eta=D\log n/L$.
With $J,c$ from Section 41, all but total weight
$$
              O(n\epsilon),\qquad
              \epsilon=\eta^{1/J}+(E/n)^c                         \tag{119}
$$
admit a triple inside $F_i$ on which **both** $h_1,h_2$
are injective. Outputs for different indices may coincide.
The exceptional indices may depend on the two maps.

The total weight is at most $n+E$ by the pointwise load
bound and (118) on empty sets. Assume $\epsilon$ smaller
than a sufficiently small constant and set
$L_1=\lceil D/\epsilon\rceil$. Then
$$
    D/L_1\le\epsilon,\qquad
    (L_1+D)\log n/L=O(\eta/\epsilon)=O(\epsilon^{J-1}).
$$
In particular $L_1\le L/4$. The point of (116) is that
$n+|v|=o(L)$ suffices even when $L_1$ is smaller than $|v|$.

For each failing index, the bipartite graph of edges
$(xh_1,xh_2)$ for $x\in F_i$ has a vertex cover of size
at most two by the matching theorem. Partition $F_i$
accordingly into $A_i,B_i$, with one output per nonempty
part under its respective map. Discard weight at most $2E$
where $s_q(F_i)<1/2$. Arrange the sides so that
$s_q(A_i)\ge1/4$, and group the remaining indices by the
ordered pair $a,b$ of chosen maps, allowing the same map
twice. A part may be empty on the second side.

Within one group write $A_i a=\{x_i\}$, and
$B_i b=\{y_i\}$ when $B_i$ is nonempty. Put
$t_x=\sum_{i:x_i=x}\lambda_i$. Then $t_x\le4$, since
$$
      t_x/4\le\sum_{i:x_i=x}\lambda_i s_q(A_i)
                        \le s_{qa}(x)\le1.
$$

**A missing endpoint forces the other branch.** For any
$|r|\le L_1$ let $I$ consist of indices with
$x_i\notin Qrqa$. Every $s_{trq}$ vanishes on their $A_i$.
Discard weight at most $2E$ from $I$ to have
$s_{rq}(B_i)\ge1/2$ by (118). On the remaining sublist
$I'$ we have $\sum_{i\in I':y_i=y}\lambda_i\le2$ by
$s_{rqb}(y)\le1$. For $|t|\le\lfloor L/2\rfloor$,
$$
             \sum_{i\in I'}\lambda_i[1-s_{trqb}(y_i)]_+
                          \le E
$$
by (118) at $tr$. Use the one-word case of (115) at
$L_0=L'=\lfloor L/2\rfloor$ with $L'$ in place of $L$,
terminal word $rqb$, and weights at $y$ divided by two.
This gives, uniformly for $|r|\le L_1$,
$$
      \sum_{x\notin Qrqa} t_x\le E_1,\qquad
                    E_1=O\big(n\epsilon^{J-1}+E\big).             \tag{120}
$$

**Repeated endpoints.** Fix any $|r_*|\le L_1$. Give
the pair $(x_i,y_i)$ weight
$\lambda_i s_{r_*q}(B_i)/4$ and sum repeated entries.
Use weight zero if $B_i$ is empty. The first marginal is
at most $t_x/4$ since $s_{r_*q}(B_i)\le s_{r_*qb}(y_i)\le1$.
The second is at most $s_{r_*qb}(y)/4$ by the original
pointwise load bound. Apply (115) to $qa,qb$ with
$L_0=L_1$, keeping the original $L$. The first condition
in (114) is (120). The second follows from (118), since
$s_{rqa}(x_i)+s_{rqb}(y_i)\ge s_{rq}(F_i)$ for every
term of positive weight. Here $|qb|\le\delta L_1$ and
$(E_1/n)^c=O(\epsilon)$, so
$$
                  \sum_i\lambda_i s_{r_*q}(B_i)=O(n\epsilon).
$$
Together with (118) this gives
$\sum_x t_x[1-s_{r_*qa}(x)]_+\le E+O(n\epsilon)$
for every $|r_*|\le L_1$. The one-word case of (115)
for $qa$ and $t_x/4$, again at $L_0=L_1$ with the original
$L$, bounds the group weight by $O(n\epsilon)$.
There are at most four groups. This proves (119).

### 43. Allowing a long word after the two tests

Take the fixed price and (32) at their original fixed
quadratic horizons. If
$$
        (|q|+\max_j|h_j|+n\Delta)\log n=o(n^2),
                  \qquad |z|=o(n^3),                              \tag{121}
$$
then for all but $o(n)$ fibres $F_0$ of $u$, the set
$$
                            Qq\cap z^{-1}F_0                       \tag{122}
$$
contains a triple on which both $h_1,h_2$ are injective.
Apply (119) to the disjoint sets (122) with unit weights,
$\mu=\mathbf1_Z$ and $L=B$. They meet
(118) with $E=\lceil e+P(L+|q|+|z|)/n^2\rceil=o(n)$
by (6). The word $z$ is used to specify the input sets.
There is no injectivity requirement on $z$. In particular
$|Qq|\ge3R-o(n)$ in (121). Compare the rank conclusion
of [T-THIRD-CAPACITY](../research/thm-third-capacity.md),
which also uses one logarithm. Here the assertion controls
the individual sets and allows a long shift of the partition.

There is a power estimate on the final interval of Section 31.
Suppose $\Delta=n^{\gamma+o(1)}$ with $\gamma<1$. Fix
$1\le s<2$ and $\nu>0$. For a sufficiently small fixed
$b>0$ in that section, take $K=\lfloor n^{3-b}\rfloor$
and the corresponding minimizer $u'$ of price $2n/K$
per letter. For some $\kappa>0$, uniformly for
$$
     |q|,|h_1|,|h_2|\le n^s,\qquad |z|\le n^{3-\nu},
$$
all but $O(n^{1-\kappa})$ fibres of $u'$ have the
property in (122) for $u'$ in place of $u$. In particular
$$
                    r(n^s)\ge3R'-O(n^{1-\kappa}).                 \tag{123}
$$

Choose $0<b<\min(2-s,1-\gamma,\nu)/4$ small enough that
$3-2b>p_0$. Since $r(n^{3-2b})/n$ and $r(K)/n$ both
tend to $A_*$, the absorption argument of Section 31
with $l=\lfloor n^{3-2b}\rfloor$ gives
$e'=O(n^{1-b}\log n)$. To check the use of (32) take
[T-POLYNOMIAL-RELATION](../research/thm-polynomial-relation.md)
with $n+|v|=O(n^{2-\xi})$ and budget $n^{2-o(1)}$.
Decrease $b$ so that $b<\xi/2$ and use
$L=B=H'=\lceil K/(2n)\rceil-1$. These lengths are
within that budget, $n+|v|=o(L)$ and $Z'$ is independent
through $H'$. The value of $\eta$ in (119) is polynomially
small. The price comparisons give
$$
                  E=O(1+e'+n^{1+b-\nu})
                      =O(n^{1-\kappa_0})
$$
for some $\kappa_0>0$. This proves (123) and the asserted
fibre bound. All choices of the power $b$ and of the
constants are along the extracted subsequence.

### 44. Replacing the reference image between blocks

Return to (2), write $C=C(a)$, and use the insertion
rule of (3) with protection through $\lfloor\beta n^2\rfloor$.
We give a bound for constructions in which one can choose
connecting words. The initial occupied set may be arbitrary.

In each of $m$ rounds run a block of length at most
$\beta n^2/3$, with any allowed insertions. Require each
suffix certifying an insertion to lie within its block.
Then apply a connector $ga$ without insertions. Suppose
there is a law for the connector with
$$
               \Pr(xga\notin C)\le \rho<1\qquad(x\in Q).          \tag{124}
$$
Assume $|ga|$ plus the block length is always at most $l$,
where $l\le C_0 n^2$ for fixed $C_0$. Set $b=l/n^2$.
No independence between the events for different $x$ is
needed. Sample a fresh connector after each block. Blocks
and insertions may depend on previous connectors. Let $M$
be a deterministic upper bound on the number of occupied
positions at round boundaries, including initially.

Let $\mathcal L$ count all losses, including those inside
connectors. For every integer $j\ge1$,
$$
     \mathbb E\mathcal L
        =O\left(m\left[1+jb+\frac{1+jb}{1-\rho}
                                      +M\rho^j\right]\right)
                \quad\text{if the initial set is empty}.         \tag{125}
$$
For an arbitrary initial set add $O(M/(1-\rho))$ to the
right. The constants depend on the fixed data in (2),
$\beta,C_0$ and the sequence. Section 1 and finite minimax
give (124) with a fixed $\rho<1$ and $l=O(n^2)$, since a
nonnegative starting row works in place of a set in that
comparison. Thus at empty start we can attain
$$
                  \mathcal L=O(m\log(2+M)).                       \tag{126}
$$
This estimate can be used even when $m$ is much larger
than $\log n$. It costs a choice of connector each round.

**One reference at a time.** For round $i$ start a
comparison at the beginning of round $\max(1,i-j)$,
using the law of $Zf$ from (10). This is an auxiliary
sample, independent of the construction. Fix the actual
word when evaluating probabilities for this sample. A
point at a cut is good if its probability of belonging
to the current comparison image is at least $3/4$.
Every subsequent position of a good point is good for
this same comparison.

In any block from the start of the comparison through
round $i$, at most
$O(1+jb)$ insertions are at points that are not good
at their birth. Indeed apply (9)–(12) to the insertion
positions at the block end. All competitors are in the
specified image at each insertion, since the certifying
suffix is internal to the block. The insertion positions
at block end are distinct and still protected through
a fixed positive quadratic time. Also, at the end of
each connector, all but $O(1+jb)$ points of $C$ are
good, by (7) and (10). Here the entire comparison word
after $f$ has length at most $(j+1)l$.

For this comparison let $U$ be the number of occupied
points that are not good at one round boundary. Just
before the next connector this number is at most
$U+O(1+jb)$, by monotonicity and the bound on insertions.
Every such position has conditional probability at most
$\rho$ of missing $C$ at the connector end. Its status
before the connector depends only on the actual prefix.
Thus the next count $U'$ satisfies
$$
              \mathbb E(U'\mid\text{past})
                         \le\rho U+O(1+jb).
$$
This remains valid if several trajectories coalesce.
At the beginning of round $i$ the expectation is therefore
at most
$$
       O\left(\frac{1+jb}{1-\rho}\right)+
       \begin{cases}
          M\rho^j,& i>j,\\
          |S_0|\rho^{i-1},&i\le j ,
       \end{cases}                                               \tag{127}
$$
where $S_0$ is the initial occupied set.

**Charging just this round.** Keep the good positions at
the start of round $i$ and the good insertions in it.
By the last argument of Section 3, their losses in the
round are $O(1+jb)$. In detail, two distinct incoming
positions that meet are jointly supplied with probability
at least $1/2$. The sum of the sampled losses is bounded
by the price from the start of the comparison, including
$|f|=O(n^2)$. Restoring all other positions costs at most
their starting count plus the number of other insertions.
Use (127) and sum over $i$. This proves (125).
The auxiliary sample need not agree from one round to
the next. The term $M\rho^j$ accounts for the older
positions in each new comparison.

### 45. Charging positions that have lost protection

There is an improvement when the rounds are short. Use (124)
and take $\beta$ small enough that the members of $C$ also
have protection through $B=\lfloor\beta n^2\rfloor$ on $Qa$.
Let $k\ge0$ satisfy $(k+1)l\le B$. Assume the initial
set is empty and $m$ is a multiple of an integer $j\ge1$.
Then
$$
 \frac{\mathbb E\mathcal L}{m}
   =O\left(\left(\frac1j+\rho^k\right)
            \left(\frac{1+jb}{1-\rho}+M\rho^j\right)\right).       \tag{128}
$$
Here $\rho^0=1$. The second term pays for a stretch of
consecutive misses. In particular we do not have to renew
every currently occupied position.

Group the rounds into epochs of $j$ rounds. For each epoch
use one comparison started at the beginning of the preceding
epoch, or the beginning of the word for the first epoch.
The expected number of positions that are not good at any
round boundary in the current epoch is at most a constant
times
$$
                   U_*=\frac{1+jb}{1-\rho}+M\rho^j .
$$
Indeed the argument of (127) holds over $2j$ rounds, and
the first epoch starts empty. Over the current epoch the
losses among good incoming positions cost $O(1+jb)$ in
total by price. One can test goodness at the actual cut
just before each letter. All such tests use the same law
and goodness is preserved going forward.

In a merging group keep a good incoming position if there
is one, and otherwise choose any survivor. The remaining
loss to be charged consists of discarded positions that
are not good. In the first $k$ rounds of the epoch these
can be charged to distinct positions that were not good
at its start. Every new insertion is still protected and
a good trajectory cannot account for such a loss.
This costs $O(U_*)$ in expectation, also when $k>j$.

In any later round, trace a discarded position back to the
beginning of the preceding $k$ complete rounds. It must
have been present and not good there. A later birth is
still protected. Also its trajectory must have missed $C$
at all $k$ connector ends. A hit gives protection against
the then present positions, since all are in $Qa$ at that
cut. Any later insertion has its own protection. The total
length considered is at most $(k+1)l$. Different discarded
positions of this round use distinct ancestors under the
survivor convention. Conditional on the earlier boundary,
the probability for any one trajectory of missing $C$ on
all $k$ checks is at most $\rho^k$, by successive conditioning
before the connectors. Thus this round costs $O(\rho^k U_*)$
in expectation. Summing all three charges proves (128).

For example, suppose each block is one attempt from Section 4
with $v=a$ and $p\in C$, and $l$ includes this attempt.
If $\rho$ is bounded away from one, the right side of (128)
cannot tend to zero with $M=n$, for any choice of $j,k$.
Take $m\ge 3n$ a multiple of $j$. An attempt gives one
insertion or at least one loss by incidence. On the empty
set use the empty test followed by $a$. Thus
$m\le N+\mathcal L\le n+2\mathcal L$ on every realization.
In particular for $0<b=o(1)$ and $0<\rho\le\rho_0<1$ take
$$
          j=\lceil1/b\rceil+
                  \lceil\log n/\log(1/\rho)\rceil,\qquad
          k=\lfloor B/l\rfloor-1 .
$$
This gives the necessary condition
$$
      \rho^k\left(1+\frac{b\log n}{\log(1/\rho)}\right)
                                =\Omega_{\rho_0}(1).              \tag{129}
$$
The estimate uses the probability of renewal per connector
and the number of rounds of protection. It still permits a
small $k$ relative to $\log\log n$. The argument of
(128) measures the losses of the actual
occupied set and requires no bound on the price cost $e$
other than $e=o(n)$ in (10).

### 46. Three representatives in a minimum fractional cover

Here is an application to the dual program for
[fibre capacity](../research/lem-fibre-capacity.md) $C(t)$.
Keep the protection and length assumptions of Section 41
with $R=C(H)\ge\alpha_0 n$. Let $\mu$ attain $C(H)$.
Take **any** minimum fractional cover of $Q$ by fibres
$G_i$ of words through $t$. The nonnegative weights
$\lambda_i$ have
$$
     l_x=\sum_{i:x\in G_i}\lambda_i\ge1,\qquad
     \sum_i\lambda_i=C(t)
$$
by finite linear programming duality. The individual
coalescing words may differ. Take $q,h_1,h_2,D,\eta$
as in Section 42, and a further word $z$ with
$$
                   L+|q|+|z|+t\le H.
$$
Set
$$
   \tau=\left(\frac{1+C(t)-C(H)}{n}\right)^{1/J},\qquad
   X=\{x\in Qq:l_{xz}\le1+\tau\}.
$$
Then all but total weight
$$
                           O\big(n(\eta^{1/J}+\tau)\big)           \tag{130}
$$
of the cover have three representatives in $X\cap z^{-1}G_i$
kept distinct by both $h_1,h_2$. In particular
$$
            |X|\ge 3C(t)-O\big(n(\eta^{1/J}+\tau)\big).           \tag{131}
$$
This controls the part of the image with low load even
if the total unweighted overlap on $Q$ is large.

Indeed for $|r|\le L$ set $y=s_{rqz}$. The two terms in
$$
       \sum_i\lambda_i(1-y(G_i))+
                 \sum_x y(x)(l_x-1)=C(t)-C(H)                    \tag{132}
$$
are nonnegative by feasibility and the budget for $G_i$.
On $l_x>1+\tau$ we have $l_x\le(1+1/\tau)(l_x-1)$.
Restricting to $X$ therefore gives
$$
    \sum_i\lambda_i\big(1-s_{rq}(X\cap z^{-1}G_i)\big)
                  \le (1+1/\tau)(C(t)-C(H)).
$$
The weights $\lambda_i/(1+\tau)$ now form a fractional
packing on the restricted sets. Use (118)–(119) with
$E=1+(C(t)-C(H))/\tau\le 1+n\tau^{J-1}$, or use the
trivial bound if $\tau$ is bounded away from zero.
Since $c=1/(J-1)$, this proves (130).
Summing the cardinalities with the packing weights
gives (131).

For example, if $|Qq|=3C(t)+o(n)$, $\eta=o(1)$ and
$C(t)-C(H)=o(n)$, all but $o(n)$ points of $Qq$ belong
to $X$. All but weight $o(n)$ of the cover have
**exactly** three representatives in $X$, with both
maps injective there. Indeed (130) also bounds the
deficit below three in the weighted cardinality sum
up to a factor of three. The total excess above three
is then $o(n)$ by the load bound on $X$. The set $X$
does not depend on either prescribed map.

### 47. Sparse merger graphs on nested images

Here we dispense with compulsory sets altogether. The
argument combines the degree reduction of Section 29 with
the matching proof of [T-SMALL-CORANK](../research/thm-small-corank.md).
The images for the different degree estimates can have
different ranks. We use a minimum over roots **outside**
as well as inside the current image.

Take a complete strongly connected automaton with $n\ge2$.
Let $Z$ be independent through $H$, $|Z|\ge\rho n$ with
$0<\rho\le1$. There are $C,m$ depending only on $\rho$
with the following property. Take any finite list of
integer time intervals with
$$
 \begin{gathered}
      n\le a_i<b_i\le H,\qquad b_i\le a_{i+1},\\
      b_i/a_i\ \ge\ M_i\exp\big(C\log^2(2g_i)\big),
                      \qquad M_i\ge1,\quad g_i\ge2 .              \tag{133}
 \end{gathered}
$$
Start at any $d_0$ of length at most $a_1$. There are
successive prepends giving $d_i$ ending in $d_{i-1}$,
$Y_i=Qd_i$, such that
$$
   a_i+|d_i|\le b_i/(8M_i),\qquad
   \max_{x\in Y_i}|Y_i\cap N_{\lfloor b_i/4\rfloor}(x)|
                           \le n/g_i                              \tag{134}
$$
with at most $m$ exceptions to the **degree** inequality.
Here $N_t$ denotes actual merger neighbours as in Section 9.
The length bound holds at every index.

**One interval.** Temporarily omit the index and fix
$0<\varepsilon<1/10$ to be chosen in terms of $\rho$.
For any integers $s,t\ge0$ write
$$
          A(s,t)=\min_{|w|\le s,\ x\in Q}|Qw\cap N_t(x)|.
$$
Take $F=\lceil64g/\varepsilon\rceil$,
$J=1+\lceil\log(2g)/\log(1+\varepsilon)\rceil$ and
$$
      s_j=aF^j,\qquad
      t_j=\lfloor b/2\rfloor-2\sum_{\nu=1}^j s_\nu
                         \qquad(0\le j\le J).
$$
Choose $C$ so large that $128Mg s_J\le b$, possible
since $\log(128g F^J)=O_\varepsilon(\log^2(2g))$.
In particular $t_J\ge b/3$.

For a word $w$ and root $p$ attaining $A(s,t)$, take any
$x\in Qd$. Prepend $wr$, where $|r|\le n$ routes $p$
to a preimage of $x$ under $d$. Then
$$
       |Qwrd\cap N_{t-|rd|}(x)|\le A(s,t)
                             \qquad(|rd|\le t).                   \tag{135}
$$
Each neighbour lifts to a different neighbour of $p$
in $Qw$ by concatenating $rd$ with its merger. The
image is nested and $x$ need not survive.

Start $d$ at the preceding word, of length at most $a$.
If $A(s_J,t_J)\le n/(2g)$, use (135) whenever a current
vertex has more than $n/g$ neighbours in the image at time
$\lfloor b/4\rfloor$. Each step removes more than $n/(2g)$
points and costs at most $2s_J$. Thus there are at most
$2g$ steps. The bound $|d|\le a+4g s_J$ verifies
$|rd|+\lfloor b/4\rfloor\le t_J$ throughout by induction
and gives (134).

Otherwise $A(s_j,t_j)$ decreases from at most $n$ to
more than $n/(2g)$. For some $j<J$ we have
$$
         A(s_j,t_j)\le(1+\varepsilon)D,\qquad
         D=A(s_{j+1},t_{j+1})>n/(2g).
$$
Put $S=s_{j+1}$ and $t=t_{j+1}$. Use (135) with
$s_j,t_j$ whenever a current vertex has more than
$(1+2\varepsilon)D$ neighbours at time $t+S$.
Each step removes more than $\varepsilon D$ points
and costs at most $2s_j$. The total bound
$$
             |d|\le a+2s_j n/(\varepsilon D)\le S/4
$$
verifies $|rd|\le S$ for the route in each step and
$t+S+|rd|\le t_j$. This also gives the length in (134).
Writing $Y=Qd$, we have obtained
$$
 \begin{aligned}
       \max_{x\in Y}|Y\cap N_{t+S}(x)|&\le(1+2\varepsilon)D,\\
       \min_{x\in Q}|Yw\cap N_t(x)|&\ge D
                                      \qquad(|w|\le S/2).
 \end{aligned}                                                     \tag{136}
$$
The last line uses $|dw|\le S$. Call this second outcome
a regular interval.

**Why only boundedly many regular intervals occur.** Choose
$h$ with $2^h\rho>2$. Set $u_0=0$ and
$u_{k+1}=4u_k+8\varepsilon$ for $0\le k<h$, and choose
$\varepsilon$ small enough that $u_h+2\varepsilon\le\rho/16$.
If there are at least $h\lceil16/\rho\rceil$ regular
intervals, divide that many in order into groups of $h$,
ignoring all intervening intervals of the first kind.
The images are nested even across these gaps. The total
drop from first to last in the groups is at most $n$.
Choose a group with drop at most $\rho n/16$ and relabel
its indices $1,\dots,h$.

Work now on the single set $Y=Y_h$. Write $G_i$ for
the merger graph at time $t_i+S_i$ on $Y_i$, using
the parameters of (136) for regular interval $i$.
If $x,y\in Y$ merge by a word $w$ of length at most
$t_i$ and $j>i$, then
$$
          |N_{G_j}(x)\mathbin{\triangle}N_{G_j}(y)|
                                          \le4\varepsilon D_j.    \tag{137}
$$
Indeed $|w|\le b_i\le a_j\le S_j/2$. In $Y_jw$ the
common output has at least $D_j$ neighbours by (136).
Lift one preimage per neighbour to $Y_j$, obtaining
$D_j$ common neighbours in $G_j$. Use the upper bound
in (136). Restricting both neighbourhoods to $Y$ can
only decrease their symmetric difference.

For $U,V\subseteq Y$ let $P_j(U,V)$ be the ordered edge
count from $U$ to $V$ in $G_j$. Start with $B_0=Z d_h$,
of size at least $\rho n$. It has no internal edges in
any of the $G_j$, since $|d_h|+t_j+S_j\le H$. At step
$i$ write $B=B_{i-1}\subseteq Y$ and assume
$$
                 P_j(B,B)\le u_{i-1}nD_j
                                         \qquad(i\le j\le h).
$$
Match from $B$ to $Y_i\setminus B$ at time $t_i$.
For $X\subseteq B$ its outside neighbourhood has size at least
$$
            \frac{|X|D_i-P_i(B,B)}{(1+2\varepsilon)D_i}
                      \ge |X|-(u_{i-1}+2\varepsilon)n
$$
by (136). Hall's theorem with this deficiency gives a
matching missing at most $(u_{i-1}+2\varepsilon)n$
vertices of $B$. Discard edges whose second endpoint
lies outside $Y$. This costs at most $\rho n/16$ edges
by the choice of the group.

Let $V$ be the remaining second endpoints and $B_i=B\cup V$.
For $j>i$ substitute the matched parents of $V$ in each
ordered edge count. By (137) and injectivity, replacing
one argument costs at most $4\varepsilon |V|D_j$.
In particular
$$
 \begin{aligned}
     P_j(B,V)&\le P_j(B,B)+4\varepsilon |V|D_j,\\
     P_j(V,V)&\le P_j(B,B)+8\varepsilon |V|D_j .
 \end{aligned}
$$
The direct sum of these bounds gives
$P_j(B_i,B_i)\le4P_j(B,B)+16\varepsilon |V|D_j$.
Since $|V|\le |B|$ and $B,V$ are disjoint, $|V|\le n/2$.
This proves the induction bound with $u_i$. On the other
hand $|B_i|\ge2|B|-\rho n/8$. After $h$ steps
$|B_h|\ge(7/8)2^h\rho n>n$, a contradiction. This proves
(134) with $m=h\lceil16/\rho\rceil-1$.

**A single scale chosen in a prescribed range.**
For $n\le a\le H$ with $H/a$ tending to infinity, fix
any word $d_0$ of length at most $a$. There exist
$\delta,c>0$ depending only on $\rho$, a word $d$ ending
in $d_0$ and an integer $T$ such that
$$
 \begin{aligned}
      4T&\le H,\qquad
      a+|d|\le T(a/H)^\delta,\\
      \max_{x\in Qd}|Qd\cap N_T(x)|
                        &\le n\exp(-c\sqrt{\log(H/a)}).           \tag{138}
 \end{aligned}
$$
Use $m+1$ intervals between successive integer parts of
$a(H/a)^{i/(m+1)}$ for $i=0,\ldots,m+1$. Take
$M_i=(H/a)^{1/(3(m+1))}$ and
$g_i=\exp(c\sqrt{\log(H/a)})$ with $c$ small enough.
Equation (133) holds eventually. Take $T=\lfloor b_i/4\rfloor$
at any successful index. The constants leave room for
rounding. In particular on a hypothetical cubic sequence
one can prescribe a suffix of length at most $n^{2-\xi}$
for fixed $0<\xi\le1$, and obtain $|d|/T\le n^{-\delta'}$
and maximum degree at most $n\exp(-c'\sqrt{\log n})$
with fixed $\delta',c'>0$. Take $a=\lfloor n^{2-\xi}\rfloor$
and the independent set from (6).

The bound concerns every **neighbour** of every point
in the chosen image. It allows the witnesses for those
neighbours to be different words. The time $T$ is selected
inside the range. The estimate does not assert sparsity
on the full state set or at a prescribed fraction of $H$.

### 48. Comparing the number of pairs with the selected time

In (138) the degree saving may be much smaller than $H/T$.
Choosing the intervals in reverse order addresses this.
Retain the hypotheses of Section 47 with $H\ge\gamma n^2$
for fixed $\gamma>0$, $n\le a=o(H)$, $|d_0|\le a$.
Let $L=\log(H/a)$ and fix any $p>1$. For some $c>0$
depending only on $\rho,p$, one can choose $d$ ending in
$d_0$ and $T$ with $f=H/T$ such that
$$
 \begin{gathered}
        L^c\le\log f\le 2\sqrt L,\qquad Y=Qd,\qquad
        D=\max_{x\in Y}|Y\cap N_T(x)|,\\
        \frac{a+|d|}{T}+\frac{D}{n}
                        \le \exp\big(-(\log f)^p/2\big).          \tag{139}
 \end{gathered}
$$
In particular $nD=o(T)$, with room for any fixed power
of $f$. This compares with the qualitative sparse interval
in [L-STABLE-OBSTRUCTION](../research/lem-stable-obstruction.md).
Here we obtain rates in $H/a$ and may prescribe the suffix.

Indeed take $k=m+1$ from Section 47, $u=2p+1$ and
$c=1/(2u^k)$. Start with $\lambda_0=L^c$ and set
$\lambda_{j+1}=\lambda_j^u$ through $\lambda_k=\sqrt L$.
Take $b^{(j)}=\lfloor H\exp(-\lambda_j)\rfloor$.
Use the $k$ intervals $[b^{(j+1)},b^{(j)}]$ in increasing
time order, with
$$
                        M_j=g_j=\exp(\lambda_j^p).
$$
They start above $a$, and (133) holds since the logarithm
of its right side is $O(\lambda_j^{2p})$ whereas the
logarithm of the ratio of the two endpoints is asymptotic to
$\lambda_j^u$. At a successful index take $T=\lfloor
b^{(j)}/4\rfloor$. Then $\log f=\lambda_j+\log 4+o(1)$
and (134) gives (139). Also $n^2/T\le f/\gamma$.

**Paths through several images.** Put
$K=\lfloor\exp((\log f)^p/10)\rfloor$. Fix at most $K$
words $r_i$ of length at most $T/4$, including the empty
word. Count a visit when either condition holds.

* both states in one $Yr_i$,
* at least one state in an arbitrary fixed set $U$ of size
  at most $n/K^3$.

As in [T-SHORT-RETURNS](../research/thm-short-returns.md)
allow an arc of cost at most $K$ between such positions
and a last arc to coincidence anywhere. For large $n$
**no pair in $Z d$ can reach coincidence** by this rule.
The choices of $r_i$ and $U$ are unrestricted within the
bounds and can depend on the automaton and the path.

Indeed the number of allowed pairs with merger time at
most $T/2$ is at most
$$
                     N=K nD/2+n|U|.
$$
For $Yr_i$ choose one lift per state in $Y$. Each pair
lifts to a distinct pair mergeable through $T$.
By (139), $K(N+1)=o(T)$, using also $f/K\to0$.
For the additive term use $\log K=O(\lambda_{k-1}^p)
=O(L^{p/(2u)})=o(L)$ and $\log T\ge L-2\sqrt L$.
A shortest path in number of arcs has distinct starting
pairs. If it uses more than $\lfloor N\rfloor$ arcs,
its last $\lfloor N\rfloor+1$ starting pairs all have
merger time at most $K(N+1)<T/2$, impossible. A shorter
path also costs less than $T/2$, contradicting independence
through $H$ after including $d$.

Consequently on **every** word merging a pair of $Z d$
there is a stretch of at least $K$ consecutive cuts before
the first merger at which both states avoid $U$ and no
one $Yr_i$ contains the pair. Otherwise consecutive visits,
including the initial cut and the terminal arc to coincidence,
would give the forbidden path. For $a\le n^{2-\xi}$,
$0<\xi\le1$, we can take $K\ge\exp((\log n)^{c'})$
for some fixed $c'>0$. The argument gives no bound yet on
the number of pairs in such stretches outside the images.

### 49. A common exceptional set for all cuts and all neighbours

On a sequence with positive cubic delay the separation of
powers in [T-POLYNOMIAL-RELATION](../research/thm-polynomial-relation.md)
gives a stronger version of the path conclusion of Section 48.
We can also preserve labels of **edges** along all the cuts
of one word. The argument uses two minimizations as in
[P-PRICED-INCIDENCE](../research/prop-priced-incidence.md)
and [T-PERSISTENT-TESTS](../research/thm-persistent-tests.md).
Here the cost of the protected word can be superlinear.

Use (32) on the polynomial scale, so for some
$0<\xi\le1$ on a subsequence
$$
     |v|\le n^{2-\xi},\qquad B=n^{2-o(1)},\qquad B\le H .
$$
Put $\theta=\xi/8$ and $T=\lfloor B/8\rfloor$. Any word
$q$ of length at most $n^{2-\theta}$ may be prescribed.
There is a word $d$ **containing** $q$ with
$$
 \begin{aligned}
        |d|&\le 6 n^{2-\theta},\qquad Y=Qd,\\
        \max_{x\in Y}|Y\cap N_{2T}(x)|&\le 2n^{1-7\theta}.
 \end{aligned}                                                     \tag{140}
$$
Here and below $\theta$ is local to this section.
The path conclusion of Section 48 holds with this $Y,T$,
$K=\lfloor n^{2\theta}\rfloor$ and even $|U|\le n^{1-3\theta}$.
Indeed with the degree bound in (140),
$K^2nD+Kn|U|+K=O(n^{2-\theta})=o(T)$ and
$|d|+T/2\le H$. The path argument is unchanged.

For any word $z$ of length at most $B/2$ put
$h(z)=\lfloor B/2\rfloor-|z|$. Write $G(z)$ for the
graph on $Qz$ with edges mergeable through $h(z)$ and
$e(z)$ for its edge count. For **any** $u,w$ of total
length $l=|u|+|w|\le T$, the same $d$ satisfies
$$
 \begin{gathered}
    0\le |Y|-|Qudw|\le n^{-1+\theta} l,\\
    0\le e(d)-e(udw)\le n^{-5\theta} l .                          \tag{141}
 \end{gathered}
$$
There is a set $E\subseteq Y$, common to **all prefixes**
$s$ of $w$, with
$$
                  |E|\le 3 n^{-5\theta} l                         \tag{142}
$$
such that each $x\in Y\setminus E$ belongs to $Qud$ and
has a singleton fibre on $Y$ under $s$. Moreover
$$
        N_{G(uds)}(xs)= N_{G(d)}(x)s,                               \tag{143}
$$
and the right side uses distinct neighbours all present
in $Qud$. Thus the whole neighbour list is preserved at
the indicated moving times. For $l\le n^{1+4\theta}$ the
exceptional set has size $O(n^{1-\theta})$. For
$l<n^{5\theta}$ no exceptions are needed.

**First minimization.** Among words ending in $q$ minimize
$$
                  |Qz|+n^{-1+\theta}|z|,
$$
obtaining $d_0$ of length at most $2n^{2-\theta}$. For
each $x\in Qd_0$ prepend $vr$ with $|r|\le n$ routing
$p$ to a preimage of $x$ under $d_0$. Every other point
in the resulting image comes from a different member of
$Qv$, so no neighbour of $x$ through $B/2$ survives, by
$|rd_0|+\lfloor B/2\rfloor\le B$. Thus the maximum degree
through $B/2$ on $Qd_0$ is at most
$$
                    n^{-1+\theta}(|v|+n)\le2n^{1-7\theta}.
$$

**Keeping local incidence spaces.** For $z$ containing
$d_0$ with $|z|\le B/2$, form the following spaces over
any one field, fixed before choosing $d$. For $x\in Qz$
let $V(z,x)$ be the span of indicators on $Qz$ of sets
$$
              Qz\cap (t v)^{-1}\{p\}\ \ni x,
                         \qquad |tv|\le h(z).
$$
Use the zero space for an empty list. Write
$r(z,x)=\dim V(z,x)$. Each vector is supported on $x$
and its neighbours. Thus
$$
                    \sum_{x\in Qz} r(z,x)\le |Qz|+2e(z).
$$
The same exceptional set in (142) can be chosen to ensure
that at every retained $x$ and every prefix $s$ the
following original indicators span **all** of $V(d,x)$.
$$
     \mathbf1_{Y\cap(st v)^{-1}\{p\}},
                  \qquad xst v=p,\quad |tv|\le h(uds).             \tag{144}
$$
In particular any member of the original list outside the
span of all other distinct members is realized as an
individual test in (144).
This asserts preservation of a space. It allows a change
of generating sets.

**Second minimization.** For $z$ containing $d_0$ and
$|z|\le B/2$ use the nonnegative quantity
$$
                P(z)=n^{1-6\theta}|Qz|+e(z)+\sum_{x\in Qz} r(z,x).
$$
An extension $uzw$ within the horizon only decreases
each term. Indeed lift one input per output of $Quzw$
through $w$ to $Quz\subseteq Qz$. Each edge on the
outputs lifts to an edge of $G(z)$ since
$h(uzw)+|w|\le h(z)$. Any vertex chosen as the lift
of its image inherits this maximum degree bound on its
new neighbours. This also transfers the degree bound
at $d_0$ to $G(z)$ by choosing one lift per output.

For each chosen lift $x\in Quz$ we also have
$r(uzw,xw)\le r(z,x)$. Pull the terminal indicators back
first to $Quz$ through $w$. This preserves their rank by
surjectivity. They are restrictions of the original tests
with $w$ prepended to the testing word. These belong to
$V(z,x)$ on the full $Qz$. Hence the rank inequality and
the monotonicity of the sum.

Minimize $P(z)+n^{-5\theta}|z|$ in this domain.
Since $P(d_0)\le2n^{2-6\theta}$, the minimizer $d$
has $|d|\le4n^{2-\theta}$, and $h(d)\ge2T$ for large $n$.
This proves (140), with slack, and comparison with $udw$
gives (141).

**One deletion for the whole path.** Choose a set
$A\subseteq Qud$ lifting $Qudw$ bijectively via $w$.
Pull the final edges back to pairs in $A$. Exclude
$Y\setminus A$ and both endpoints of every original edge
not in this list. Also exclude
$x\in A$ whenever $r(udw,xw)<r(d,x)$. Each such strict
drop costs at least one. Thus (142) follows by the same
price comparison, since the rank deficit of $A$, the edge
loss and the sum of the local dimension losses together
cost at most $n^{-5\theta}l$ before the factor of two for
edge endpoints.

At any prefix $s$ of $w$, the points of $A$ still have
distinct images. Any collision of a retained $x$ with
a different member of $Y$ by $s$ would be an original
edge excluded from the list. Each original edge at $x$
survives through every prefix by pulling its final merger
back through the remaining suffix. Conversely every
neighbour at $xs$ lifts to an original neighbour at $x$
since $h(uds)+|s|\le h(d)$. This proves (143).

Finally for a retained $x$ the terminal tests pulled back
to $Y$ have rank at least $r(udw,xw)=r(d,x)$ even after
restriction to $Qud$. On $Y$ they all belong to $V(d,x)$.
Writing $w=sw'$ and including $w'$ in the remaining test
shows that all of them occur in (144), proving the claim.
The excluded set can depend on both $u$ and $w$.

**Many retained triples.** For $l\le n^{1+4\theta}$,
all but $O(n^{1-\theta})$ vertices are retained. There are
$n^{1-o(1)}$ disjoint triples among them, each lying in one
test through $h(d)$. Indeed in (42)–(45) take the initial
word $d$, $\lceil\log n\rceil$ iterations and
$\lfloor B/(64 n\log n)\rfloor$ routes per iteration.
The length in (42) is at most $B/16$ for large $n$ by
(140), and $n+|v|=o(B)$. The factor $R d_T$ there is
$n^{1-o(1)}$ and the factor raised to the reciprocal of
the iteration count is bounded away from zero. Discard
triples meeting $E$.

Each of the three pairs in a retained triple still lies
in a test at every cut. For a pair $x,y$ use the nonzero
$y$ coordinate on $V(d,x)$ and (144). The three tests
could now differ. An original triple inside a test
satisfying the independence condition after (144) stays
together in one test. These conclusions concern the
remaining continuations from each cut.

### 50. A fractional matching that survives lists of words

Here is a different way to keep the three inputs in
**one** test. It applies without a polynomial separation
of lengths. One can prescribe a whole list of left and
right extensions after choosing the fractional matching.
The estimates use the total number of added letters over
the list.

We start with a finite observation for $n\ge2$. Fix
$1\le j\le n$, an integer $L>0$ and $|q|\le L/4$.
For each word $z$ containing $q$ with $|z|\le L$, let
$\mathcal U_z$ be a family of $j$-subsets of $Qz$.
Require the following lifting rule within this domain.
For $uzw$, choose any one preimage in $Quz$ per output of
$Q u z w$ under $w$. Then every member of $\mathcal U_{uzw}$
lifts to a member of $\mathcal U_z$. Assume each family admits
a fractional matching of mass $m>0$. Thus there are weights
of sum $m$ with load at each point at most one.

There exist $d$ containing $q$, $|d|\le L/2$, and one
fractional matching $\omega$ of mass $m$ on $\mathcal U_d$
with the following property. For each $u,w$ of total length
$l\le L/2$, call $U\in\mathcal U_d$ successful when

* $U\subseteq Qud$,
* every point of $U$ is alone in its fibre on $Qud$ under $w$,
* $Uw\in\mathcal U_{udw}$.

Then
$$
     \sum_{U\ \text{unsuccessful}}\omega_U
                        \le \frac{8 j m\log n}{L}\,l .             \tag{145}
$$
These conditions imply the same success for every prefix
of $w$ with $u$ fixed. For the last condition lift the
terminal set through the remaining suffix, choosing the
actual positions of the $j$ points. There is no extra
factor for the number of cuts.

**Proof by maximum entropy.** For each family take
$$
               S(z)=\max_\lambda\sum_{U}\lambda_U\log(1/\lambda_U)
$$
over the fractional matchings of mass $m$, using zero
at zero. A maximizer exists by compactness. Each coordinate
is at most one, so $S(z)\ge0$. We may assume $m\ge1$ by
taking mass one when $m<1$ and rescaling (145) back down.
Each family is nonempty and a single member then suffices
for feasibility at mass one. For $m\ge1$ we have
$S(z)\le m\log(\binom nj/m)\le jm\log n$.
Minimize
$$
                    S(z)+\lambda_0|z|,\qquad
                    \lambda_0=4jm\log n/L
$$
in the domain. Comparison with $q$ gives $|d|\le L/2$.
Fix any maximizing $\omega$ at this $d$.

Choose a section as in the lifting rule and lift a maximizing
matching at $udw$, with its weights, to $\mathcal U_d$.
This gives a feasible matching $\nu$ at $d$ with unchanged
entropy $S(udw)$. The same section is used on all sets.
The support of $\nu$ lies in that of $\omega$, since otherwise
moving a small distance toward $\nu$ increases the entropy
with infinite right derivative at zero. The derivative on
the support is nonpositive at the maximum. Thus
$$
  \begin{aligned}
       \lambda_0 l &\ge S(d)-S(udw)\\
       &\ge\sum_{U:\omega_U>0}
                \left(\nu_U\log(\nu_U/\omega_U)-\nu_U+\omega_U\right)
        \ge\sum_{U:\nu_U=0}\omega_U .                             \tag{146}
  \end{aligned}
$$
Indeed the middle sum is the entropy difference plus
the directional derivative toward $\nu$. Its terms are
nonnegative by convexity. A zero coordinate of $\nu$
contributes the whole original weight.

Choose the preimage of each output uniformly in its fibre
on $Qud$. A set containing an absent point or having two
of its points coincide has no lift equal to it. The same
holds if its image is outside the terminal family. If one
of its points has another preimage in $Qud$ at that output,
the section omits that point with probability at least
$1/2$. Thus every unsuccessful $U$ has $\nu_U=0$ with
probability at least $1/2$. Taking expectations in (146)
proves (145).

For any list $(u_i,w_i)$ satisfying
$$
                   \sum_i(|u_i|+|w_i|)\le L/(16 j\log n),          \tag{147}
$$
at least $m/2$ weight is successful throughout. Greedy
selection gives at least $m/(2j)$ pairwise disjoint members
successful on this **same** list. Each selection removes
at most $j$ weight by the load bound. The final integral
packing can depend on the list, whereas $d$ and $\omega$
precede it.

**Triples on a cubic sequence.** Now use (32) at its
original fixed quadratic scale. Let $k\ge1$ be an integer
with $k\le\lceil\log n\rceil$ and put
$$
        L=\lfloor B/(64(k+1))\rfloor,\qquad
        j=3,\qquad h(z)=\lfloor B/2\rfloor-|z|.
$$
Use all triples sent to $p$ by some one word $tv$ of length
at most $h(z)$. These families satisfy the lifting rule by
prepending $w$ to the witnessing word. Uniformly on the
domain in Section 50 they admit a disjoint packing of size
at least
$$
           m=c_0 \min\{n,B/(k\Delta)\}\,(4(n+1))^{-1/k}           \tag{148}
$$
for a fixed $c_0>0$. To see this, take $k$ iterations in
(42) and $T=\lfloor B/(64k\Delta)\rfloor$. The total length
in (42) is at most $B/32$. Even after adding $n+|v|=o(B)$
this fits through $h(z)$. In (45), $R d_T$ is bounded below
by a fixed positive multiple of $\min\{n,B/(k\Delta)\}$,
and $B/(4b)\ge1$. Thus (148) follows. We may scale a
disjoint packing down to that mass.

With $k=\lceil\log n\rceil$, for every sufficiently short
prescribed factor $q$, $|q|\le L/4$, this gives a word
$d$ of length $O(n^2/\log n)$ and a fixed fractional
matching of mass $\Omega(n/\log n)$. For **each list** of
extensions of total length at most $c_1 n^2/(\log n)^2$
with a sufficiently small fixed $c_1>0$, there are
$\Omega(n/\log n)$ disjoint triples in $Qd$ successful
at every cut of every extension. For example the list
can contain $\lfloor c_2n/(\log n)^2\rfloor$ independently
prescribed words of length at most $n$, with a common
packing chosen after the list is known. At any cut of
any one word, the three current positions of each triple
can be sent together to $p$. Different triples and
different words can require different continuations.
Taking $k$ fixed instead gives total length of order
$n^2/\log n$ in (147), with the smaller mass in (148).

One may strengthen the singleton fibre condition to be
on $Qd$ for the whole list. Include $(\epsilon,w_i)$
for each $(u_i,w_i)$, where $\epsilon$ denotes the empty
word, halving the allowed total length.

### 51. Simultaneous isolation needs constraints of growing size

Here we study a single selector with parameters $v,p,B$ as in
[(AA13)](../research/cor-quadratic-protection.md), with
$|Qv|\ge2$. Write $P_v=v^{-1}\{p\}$. We count **sets of
points that can be isolated together** by one prepend. Even
if every pair in a set can be isolated together, the whole
set may fail this requirement. We give a finite sufficient
condition for such obstructions with a prescribed lower
bound on their size.

Use integer budgets and put
$$
 \begin{aligned}
 b&=n+|v|,\qquad J=\lfloor B/(16b)\rfloor\ge1,\qquad
 h=\lfloor B/4\rfloor,\qquad D=1+\lfloor16nb/B\rfloor .
 \end{aligned}
$$
Prescribe any word $q$ with $|q|\le B/16$. Among words
containing $q$ minimize $|Qd|+16n|d|/B$. Then $|d|\le B/8$.
Put $X=Qd$ and use the tests
$$
         \mathcal U=\{X\cap t^{-1}P_v:|t|\le h\}.
$$
Call $S\subseteq X$ feasible at level $i$, $0\le i\le J$,
if some $|u|\le ib$ satisfies
$$
 S\subseteq Qud,\qquad
 U\cap Qud=\{x\}\quad(x\in S,\ U\in\mathcal U,\ x\in U).           \tag{149}
$$
Write $\mathcal F_i$ for the feasible sets. Both the ground
set and the test family stay fixed as $i$ changes.

**Claim.** Put $\lambda=4n/J$. Take $2\le k<n$ and
$1\le s\le J$ with
$$
              s n\log(1+\lambda)
                        <(J-s+1)\log(n/k).                         \tag{150}
$$
For every $W\subseteq X$ with $|W|\le J/4$, there are
$0\le i\le J-s$ and $C\subseteq X\setminus W$ with
$$
 \begin{gathered}
       k<|C|\le D(k-1),\\
       A\in\mathcal F_i\quad(A\subseteq C,\ |A|\le k),
       \qquad C\notin\mathcal F_{i+s-1}.                           \tag{151}
 \end{gathered}
$$
Thus $C$ remains an obstruction over $s$ consecutive levels.
One may take it minimal among subsets of itself infeasible
at the last level. In particular there are at least
$\lfloor J/(4D(k-1))\rfloor+1$ disjoint examples, possibly
at different levels. This follows by adding the chosen sets
to $W$ until its size exceeds $J/4$.

**Two uses of actual words.** Each test meets every $Qud$
with $|u|\le Jb$, by the first part of (AA13). Every point of
$X$ lies in a test by strong connectivity. Given $x\in Qud$
at level $i<J$, route $p$ by $r$ of length at most $n-1$
to a preimage of $x$ under $ud$ and prepend $vr$. Now every
test containing $x$ meets $Qvrud$ just at $x$. Otherwise
$rudtv$ would merge $p$ with a different point of $Qv$,
contrary to the second part of (AA13), since
$b+Jb+|d|+h\le B$. Any previously isolated points remain
present because their tests remain nonempty. Applied with
$u$ empty this proves $|U|\le D$ for all $U$, since the
price bounds the number of removed points by $16nb/B$.

In the other order of composition, for **every** $E\subseteq X$
of size at most $J$ the tests avoiding $E$ have inconsistent
count-one equations by
[T-FORWARD-ERASURE](../research/thm-forward-erasure.md).
Indeed $Jb+n\le h$ and $|d|+Jb+n+|v|\le B$. In particular
if $S$ meets every test at most once, some test misses
both $S$ and $E$. Otherwise the indicator of $S$ solves all
those equations.

**Counting single additions.** For $V=X\setminus W$ let
$\mathcal K_i$ be the sets $S\subseteq V$ for which all
subsets of size at most $k$ belong to $\mathcal F_i$. Put
$$
 Z_i(V)=\sum_{S\in\mathcal K_i}\lambda^{|S|},\qquad
 A_j(S)=\{x\in V\setminus S:S\cup\{x\}\in\mathcal K_j\}.
$$
These families are hereditary and increasing in the level.
Choose $S\in\mathcal K_i$ with probability proportional to
$\lambda^{|S|}$. For $i\le j\le J$,
$$
             \mathbb E|A_j(S)|\le
                 \frac n\lambda+
                    \frac{k}{\lambda}\frac{Z_j(V)}{Z_i(V)}.        \tag{152}
$$
To prove this, count $T=S\cup\{x\}$. Each $T\in\mathcal K_i$
can arise at most $n$ times. For $T\in\mathcal K_j\setminus
\mathcal K_i$, fix one subset of $T$ of size at most $k$
infeasible at level $i$. Every deletion giving a member of
$\mathcal K_i$ must remove a point of this subset. This
bounds the multiplicity by $k$ regardless of the number of
other infeasible subsets. Each contribution has weight
$\lambda^{|T|}/\lambda$ before normalization.

Now $1\le Z_i(V)\le(1+\lambda)^n$. Summing the differences
$\log Z_{i+s}(V)-\log Z_i(V)$ over $0\le i\le J-s$ gives
at most $sn\log(1+\lambda)$. By (150) some $i$ has ratio
at most $n/k$. By (152) there is an $S\in\mathcal K_i$ with
$|A_{i+s}(S)|\le J/2$. Every pair of $S$ satisfies (149),
so $S$ meets each test at most once. Take
$E=W\cup A_{i+s}(S)$ in the second use of actual words.
This gives a test $U$ disjoint from $S\cup E$.

For each $y\in U$ choose $C_y\subseteq S$ of size at most
$k-1$ such that $C_y\cup\{y\}\notin\mathcal F_{i+s}$.
This is possible because $S$ itself is in $\mathcal K_{i+s}$
but $y$ cannot be added. Put $C=\bigcup_{y\in U}C_y$.
If (149) held for $C$ at level $i+s-1$, choose any
$y\in U\cap Qud$ in that witness. One more prepend would
isolate $C\cup\{y\}$, a contradiction. Since $C\subseteq S$
and $|U|\le D$, this proves (151). Taking a minimal subset
still infeasible at the last level preserves (151).

**A common interval.** There is also a version with $i$
chosen before $W$. If
$$
   \left(\frac{sn}{J-s+1}+w\right)\log(1+\lambda)
                        \le\log(n/k),\qquad 0\le w\le J/4,         \tag{153}
$$
one interval works simultaneously for all $|W|\le w$.
Choose $i$ by averaging with $V=X$. Deleting $W$ from
the ground set reduces $Z_i$ by a factor at most
$(1+\lambda)^{|W|}$, by heredity and summing over subsets
of $W$. The numerator $Z_{i+s}$ can only decrease. Thus
the ratio on every restricted ground set is at most $n/k$
and the rest of the proof applies unchanged.

There are at least $\lfloor w/(D(k-1))\rfloor+1$ disjoint
sets on this common interval. For instance, if
$B=\Theta(n^2)$ and $b=o(n\log n/\log\log n)$, then
$(n/J)\log(1+4n/J)=o(\log n)$, so every fixed
$0<\eta<1$ permits $k\le n^{1-\eta}$ and $s\to\infty$.
At $k=2$ this gives sets on which every pair passes the
initial test of feasibility but the full set fails even
after allowing $(s-1)b$ further letters. These estimates
are conditional on the parameters. In particular
[Su, Corollary 2](https://hexagonmath.org/pdf/2612.08622v1#page=2)
already excludes $b=O(n)$ with quadratic protection,
even without cubic delay. The selector in (32) can cost
too much for (150).

### 52. One row for all short words and all changes of weights

Here we return to the general case. We need an output on
some $Qv$ with $|v|=o(n^2)$ isolated there through
$\lfloor\beta n^2\rfloor$, for fixed $\beta>0$. On a cubic
sequence use (32). We do not need that output to be required.

We use the clique inequalities of
[L-FRACTIONAL-CLIQUES](../research/lem-fractional-cliques.md)
and the lifting argument of Section 37. The operations on
sets are related to the transfers in
[Su, Sections 3–4](https://hexagonmath.org/pdf/2612.08622v1#page=3).
The change of weights below need only pass a test on the
current row. It can decrease its mass and can depend on
everything done so far.

Fix $0<\delta<\beta/12$, $M=\lfloor\delta n^2\rfloor$.
Take either real weights in $[0,1]$ or weights in
$\{0,1/r,\ldots,1\}$ for some positive integer $r$. The
choice, including $r$, may depend on $n$. A row is admissible
at time $l$ if its mass on every clique of the graph of
pairs mergeable through $l$ is at most one. Write $a(l)$
for the maximum total mass with the chosen weights.

There is a row $z$ admissible at $M$, of mass at least
$a(3M)$, and a number $\varepsilon_n\to0$ such that the
following holds for **every** finite sequence starting at
$z$ and using at most $M/2$ letters in total.

* A word moves the current weights by the ordinary action.
* At no letter cost one can change a row $y$ to $y'$ with
  weights in the chosen range. For each point $x$ with
  $y'_x>y_x$, every clique through $x$ at time $4M$ must
  have $y'$-mass at most one.

If $z'$ is the final row and $l$ the number of letters,
then
$$
                        z'(Q)-z(Q)\le\varepsilon_n l/n .           \tag{154}
$$
All rows in the sequence remain admissible at
$\lfloor M/2\rfloor$. For fixed denominator and bounded
$l/n$ even one unit of net increase is impossible for
large $n$. No bound is needed on the number of changes.

**A sparse initial image.** Put $b=n+|v|$ and minimize
$|d|+\lceil\sqrt b\rceil |Qd|$. Then $|d|=o(n^2)$.
On $Y=Qd$ each point has at most $\sqrt b$ neighbours
through $5M$. Indeed prepend $v$ followed by a route
taking the isolated output to a preimage of that point
under $d$. All its neighbours disappear by isolation since
$n+|d|+5M\le\lfloor\beta n^2\rfloor$. The price comparison
bounds their number by $b/\lceil\sqrt b\rceil$.
Consequently every $Yf$ for $|f|\le M$ has $o(n^2)$ edges
through $4M$, uniformly, by lifting one point per output.

**Bounding the total possible gain.** First work on a
subsequence where $a(\lfloor t n^2\rfloor)/n$ has a
monotone limit $A(t)$ at continuity points. Fix a continuity
point $2\delta<t<3\delta$ and $T=\lfloor t n^2\rfloor$.
Push an optimizer at $T+|d|$ through $d$ to obtain $z_0$
supported on $Y$ and admissible at $T$. Every clique pulls
back to a clique on the longer budget. In particular
$z_0(Q)/n\to A(t)$ and $z_0(Q)\ge a(3M)$ eventually.

Consider all sequences from $z_0$ of length in letters
at most $M$. After paying $l$ letters the row is admissible
at $T-l$. For a change of weights, any violated inequality
would have to involve an increased coordinate. For a word,
use the pullback rule. These observations also ensure
that no coordinate leaves the chosen range on a word step.

Fix any continuity point $s$ with $0<s<t$. Let $w$ be
the concatenation of the actual words in such a sequence.
Apply (106) to $Y,w,s,t$. For the resulting $D\subseteq Yw$
of size $o(n)$, **the entire final row** after deleting $D$
is admissible at $\lfloor s n^2\rfloor$, even though new
mass may now occur outside $Yw$.

To check this take a final clique $C$ avoiding $D$.
At each step use its preimage under the remaining word.
Every pair in a preimage can merge within
$\lfloor s n^2\rfloor+M\le4M$ letters, by first applying
the remaining word. Moving a row by a word
preserves its reading on the corresponding preimages.
If any change increases a coordinate in the then current
preimage, the last such change bounds the reading by one,
and it can only decrease afterwards. Otherwise the final
reading is bounded by $z_0(w^{-1}C)$. The set $C\cap Yw$
is a clique disjoint from $D$ and (106) says that its
preimage on $Y$ is a clique at $T$. This gives the bound
in the remaining case.

Thus the largest final mass is at most
$a(\lfloor s n^2\rfloor)+o(n)$, uniformly over all such
sequences, since each deleted coordinate costs at most
one. Let $s$ increase to $t$ through continuity points.
The supremum $g$ of the gain over $z_0$ satisfies $g=o(n)$.

**Choosing the starting row.** Maximize final mass minus
$\lambda$ times total letter length on the same domain,
where $\lambda=4(g+1)/M$. A maximum exists also with real
weights. Consecutive changes can be combined into one.
If a coordinate finishes higher than it started, use the
last increase of any coordinate in each clique containing
it. Thus there is at most one change per cut. The conditions
on two consecutive rows are closed, since for each clique
and point either the coordinate did not increase or the
new clique mass is at most one. There are finitely many
words after identifying letters with equal actions.

Comparison with the starting row shows that the maximizing
sequence costs at most $M/4$ letters. Denote its final row
by $z$. It is admissible at $M$ and has the asserted mass.
Appending any sequence of cost $l\le M/2$ gives (154) with
$\varepsilon_n=n\lambda=o(1)$. This proves the conclusion
on the extracted subsequence. An infinite subsequence on
which the least possible coefficient stayed bounded away
from zero would permit the same extraction and contradiction.
Thus the assertion holds on the full sequence.

### 53. A matching into every short translate

Use Section 52 with $r=1$, writing $S$ for the support of
$z$. Then $S$ is independent through $M$ and
$|S|\ge a(3M)$, now the integral independence number.
In particular $|S|\ge R$ in (6) if $3M\le H$.
Write $N[A]$ for the closed neighbourhood of $A$ through
$4M$. For every word $w$ of length $l\le M/2$ and every
$A\subseteq Q$ independent through $4M$,
$$
                  |A|-|Sw\cap N[A]|\le\varepsilon_n l/n .         \tag{155}
$$
Indeed $w$ is injective on $S$. Delete $Sw\cap N[A]$
and add $A$. This is a valid change of weights. Applying
the inequality to all subsets of $A$, Hall's theorem
matches all but at most $\lfloor\varepsilon_n l/n\rfloor$
points of $A$ to different points of $Sw$ at merger
distance at most $4M$. The **same** $S$ works for every
word and every set $A$. For $l=O(n)$ there is no deficit.
The statement also holds with $Sw$ replaced by the result
of any sequence of the same total cost **and no net loss**
from $S$, by appending the same change in (154).

In particular if $I$ consists of points isolated on $Qw$
through $4M$, then
$$
                          |I\setminus Sw|\le\varepsilon_n l/n .    \tag{156}
$$
This compares a fixed set with all the isolated outputs
at once. If $w$ has length bounded by a fixed multiple
of $n$, (156) and the incidence lemma also recover the
exclusion of an isolated output when $|Qw|\ge2$.
Indeed take any such point $p$ and apply (155) to $A=\{p\}$
and each word $uw$, $|u|\le n$. All $Suw$ must hit $p$,
and $uw$ is injective on $S$. The indicator of $S$ reads
one on all inverses of $w^{-1}\{p\}$ through $n$,
a contradiction. The exclusion itself already follows
from [Su, Corollary 2](https://hexagonmath.org/pdf/2612.08622v1#page=2).

There is a bound for an entire list of cuts of one word.
Move $S$ along a word of length $l\le M/2$. At any cuts
ending in a suffix $v_i$, add any missing outputs isolated
on $Qv_i$ through $5M$. The total number of additions is
at most $\lfloor\varepsilon_n l/n\rfloor$. At the current
cut all previous trajectories belong to $Qv_i$ if each
chosen suffix starts at or after the previous insertion
cut. More generally they may lie outside $Qv_i$. To see
that an addition is still valid, let $x$ be a former
addition at a cut ending in $v_j$, followed by segment
$f$ to the current cut. If $v_i$ is a suffix of $v_j f$,
then $xf\in Qv_i$. Otherwise $v_j f$ is a suffix of $v_i$,
and any new point in $Qv_i$ has a preimage in $Qv_j$
under $f$. Isolation through $5M$ at the earlier cut
gives at least $4M$ remaining separation from a different
output. This is the suffix comparison in Section 3.
Thus each insertion is a valid change and no moving
step loses a point. Now use (154). Under the first
ordering $4M$ suffices throughout.

For a local expansion statement let $A\ne\varnothing$
be independent through $4M$. If $l=|v|+n\le M/2$,
$\varepsilon_n l<n$ and $v^{-1}N[A]$ is nonempty and
proper, then for some $|u|\le n$ we have
$$
                       |Suv\cap N[A]|\ \ge\ |A|+1 .               \tag{157}
$$
Otherwise the counts through $n$ would all be $|A|$ by
(155). The row $\mathbf1_S/|A|$ would contradict the
incidence lemma. These representatives are independent through
$\lfloor M/2\rfloor$ because they lie in $Suv$.

The factor $l/n$ in (154) still allows an unbounded
number of misses at the selector lengths in (32).
To rule out a cubic sequence by (156) it would suffice
to get a deficit strictly below one just for the words
$uv$ with $|u|\le n$ and one such $v$.

### 54. A fractional partition controlling all short words

Keep the assumptions and $M$ of Section 52. Use real
weights in $a(l)$, and write $\mathcal C$ for the nonempty
cliques at time $4M$. There is a row $y$ admissible at
$M$, a fractional partition $\lambda$ of $Q$ by members
of $\mathcal C$ and $\eta_n\to0$ such that
$$
 \begin{aligned}
    y(Q)&\ge a(3M),&
    \lambda_C&\ge0,\qquad
    \sum_{C\ni x}\lambda_C=1\quad(x\in Q),\\
    D_\lambda(yM_w)&\le \eta_n |w|/n
                         &&(|w|\le M/2),\\
    D_\lambda(x)&=\sum_{C\in\mathcal C}\lambda_C[1-x(C)]_+ .
 \end{aligned}                                                   \tag{158}
$$
We take the deficit below one before summing, so excess
on a different clique cannot pay for it. **Both** the row
and the partition precede the choice of the word. Write
$xM_w(C)$ for $(xM_w)(C)$.

**Initial row.** Use the extraction, $Y,T,t,z_0$ of
Section 52 with real weights. Write $m_0=z_0(Q)$.
Choose $s_n<t$ tending to $t$ so slowly that for
$L=\lfloor s_n n^2\rfloor$ we have
$$
   L\ge M,\qquad a(L)-m_0=o(n),\qquad
   z_0 M_w(C)\le 1+e_w(C)
       \quad(C\text{ a clique at }L,\ |w|\le M),                  \tag{159}
$$
where $e_w\ge0$ and $\max_w e_w(Q)=o(n)$.
Indeed use (106) on $Y$ at any fixed continuity point
$s<t$ near $t$, and take $e_w$ to be the restriction
of $z_0M_w$ to the deleted set. Each entry is at most
one by admissibility of $z_0$ at $T$. Now take a diagonal
sequence of these continuity points. Set
$$
         g=a(L)-m_0+\max_{|w|\le M}e_w(Q)=o(n).
$$

**Operations on rows.** For a nonempty set $C$ let
$r(C)$ be the least time at which it is a clique, zero
for a singleton. Use
$$
 \begin{aligned}
    h(r)&=\min(1,4[r-M]_+/M),&
    b_l(r)&=\begin{cases}
           h(r)/h(r+l)&r>M,\\
           0&r\le M,
            \end{cases}\\
    \theta_l&=\exp(-Kl/M)
 \end{aligned}                                                   \tag{160}
$$
for $K>0$ to be chosen. The ratio $b_l$ is nondecreasing
in $r$. On the linear portion of both arguments this
follows from monotonicity of $(r-M)/(r+l-M)$, and once
the denominator reaches one it is immediate.

Build rows by finite rooted trees. Every leaf carries
$z_0$. At an internal vertex choose probabilities $p_i$
on its children, with rows $x_i$, and words $w_i$ of
lengths $l_i\le M/2$. The vertex can carry any nonnegative
row $z$ satisfying, for every $C\in\mathcal C$,
$$
 z(C)\le 1+\sum_i p_i\left(
    \theta_{l_i} b_{l_i}(r(C)) [x_i M_{w_i}(C)-1]_+
       +(1-\theta_{l_i}) [z_0(C)-1]_+\right).                    \tag{161}
$$
Every row is admissible at $M$ by (160) and the choice
of $z_0$. In particular every row has mass at most $n$.
A restart at $z_0$ occurs without using the edge word.
The ratio in (160) will let us enforce the short-time
inequalities while paying very little for this restriction.

**The total gain.** From the root follow a path downwards
independently of the tested clique. Sample $i$ with
probability $p_i$, then with probability $1-\theta_{l_i}$
stop and use $z_0$. Otherwise prepend $w_i$ to the word
accumulated so far. Stop on reaching a leaf, or as soon
as the accumulated length exceeds $M$. In the latter case
use the row at that child. A crossing at a leaf counts
as an overrun too.

For a root clique $C$ at time $L$, its preimage under
any accumulated word of length at most $M$ is a clique
at $L+M\le4M$ when nonempty. Taking the positive part
of the excess on the left in (161), and bounding $b_l$
by one on the right, gives
$$
                 [z(C)-1]_+\le\mathbb E[x M_w(C)-1]_+,            \tag{162}
$$
where $x,w$ are the stopping row and accumulated word.
An empty preimage contributes zero excess.

The probability of overrun is at most $e^{-K}$. First
sample a full path using just the $p_i$. If it passes
length $M$, the product of continuation probabilities
through the first crossing is at most $e^{-K}$. With
no overrun use (159) in (162). On overrun bound the
positive part by $x M_w(C)$. Averaging the corresponding
error rows gives **one** nonnegative row $e$ satisfying
$$
   z(C)\le1+e(C)\quad(C\text{ a clique at }L),
   \qquad e(Q)\le\max_w e_w(Q)+ne^{-K}.                           \tag{163}
$$
The row $(z-e)_+$ is admissible at $L$. For a given
clique apply (163) just to the part where $z>e$.
Adding back at most $e(Q)$ shows that
$z(Q)\le m_0+g+ne^{-K}$.

**The cost of the ratios.** For any obtainable row $x$
and $|w|=l\le M/2$ there is a single nonnegative row
$f$ with
$$
 \begin{aligned}
   [x M_w(C)-1]_+&\le h(r(C)+l) f(C)
                      &&(r(C)<5M/4),\\
            f(Q)&\le ne^{-K/4}.
 \end{aligned}                                                   \tag{164}
$$
Start at $x$ with the word $w$ already accumulated.
Stop as in (162), now on crossing $M/4$ **additional**
letters. Before crossing, every relevant preimage is
a clique at time at most $5M/4+M/2+M/4=2M\le T$.
Thus all leaves and restarts before crossing contribute
zero excess. The probability of a crossing is at most
$e^{-K/4}$.

For $r=r(C)$ the preimage after $j$ additional letters
has clique time at most $r+l+j$. On an edge of length
$k$ the factor in (161) is at most $b_k(r+l+j)$ by
monotonicity. Their product through a crossing after
$J>M/4$ additional letters is at most
$$
                         h(r+l)/h(r+l+J)=h(r+l)
$$
if $r+l>M$, by cancellation. If $r+l\le M$ the starting
preimage has zero excess by admissibility. This proves
(164) by taking $f$ to be the expectation, restricted
to crossings, of the stopping row moved by the entire
accumulated word. The crossing rule was independent
of $C$. In particular, for every fractional partition
$\lambda$,
$$
  \sum_C \lambda_C (1-b_l(r(C))) [xM_w(C)-1]_+
                 \le (4l/M)\,ne^{-K/4}.                           \tag{165}
$$
Indeed terms with $r(C)\ge5M/4$ vanish, and
$(1-b_l(r))h(r+l)=h(r+l)-h(r)\le4l/M$.

**One dual choice.** The closure $\mathcal R$ of the set
of obtainable rows is compact, contains $z_0$, and the
bounds just proved extend to it. It is closed under
(161) by approximation. For example, shrink any proposed
parent by a factor tending to one to compensate for the
approximation of its children, since the right sides are
at least one. Choose a row $y$ of largest mass $m$ in
$\mathcal R$.

For any finite law on pairs $(x,w)$ with $x\in\mathcal R$,
$|w|\le M/2$, maximizing parent mass under (161) gives
at most $m$. By linear programming duality the minimum
cost of a fractional cover of $Q$ by the cliques, with
costs the right sides of (161), is at most $m$. An exact
fractional partition suffices. For any vertex with load
above one, remove the vertex from enough weighted cliques
to bring its load to one, splitting the weights as needed
and discarding empty cliques. Costs are monotone under
inclusion by (160). All other loads are unchanged.

Fractional partitions form a compact convex set. For any
finite list of pairs the cost is bilinear in the law on
the list and the partition. Finite minimax gives a single
partition of cost at most $m$ for every pair on the list.
By compactness **one** partition works for all pairs.

The weighted sum of $\max(1,x(C))$ under this partition
is $x(Q)+D_\lambda(x)$. Applying (165), the bound on the
cost of (161) gives for each pair
$$
 \begin{aligned}
   \theta_l\left(x(Q)+D_\lambda(xM_w)
                     -(4l/M)ne^{-K/4}\right)
       +(1-\theta_l)m_0&\le m,\\
   D_\lambda(xM_w)&\le m-x(Q)+(4l/M)ne^{-K/4}\\
       &\quad +(e^{Kl/M}-1)(g+ne^{-K}).                           \tag{166}
 \end{aligned}
$$
Take $K\to\infty$ slowly enough that $K e^{K/2}g=o(n)$.
Since $e^{Kl/M}-1\le (Kl/M)e^{K/2}$ on this interval,
the two error terms together are $o(1)l/n$, uniformly.
Use $x=y$ in (166) for (158). As in Section 52, extraction
from an arbitrary subsequence gives the assertion on the
full sequence.

In particular every clique of positive weight has reading
at least one at $y$. For words of length $O(n)$ each
clique of nonvanishing weight still has reading at least
$1-o(1)$. The partition may spread its weight over many
cliques. The proof also leaves open the control of readings
above one on cliques whose time exceeds $M$.

### 55. One inverse moment on an actual image

In the setting of [universal records](../research/thm-universal-records.md)
we can save a factor of order $\log n$ in (AA4).
Keep the contributions of all rounds to each trajectory.
The proof uses only strong connectivity and
[suffix domination](../research/lem-suffix-domination.md).

Fix an arbitrary nonnegative row $x$ of mass $n$, an initial
probability row $\pi$ and integers $D,T\ge1$. Put
$c=1-(1-1/n)^T$ and $L=DT\Delta$. There are an actual
word $d$ of length at most $L$ and a row $y$ in the convex
hull of the $xM_s$ with $|s|\le L$ such that
$$
          \sum_{q\in Q} (\pi M_d)_q (c/y_q)^D\le1 .               \tag{167}
$$
We omit zero weights. A positive weight at $y_q=0$ would
give infinity. The **same** inequality holds after moving
both final rows by any word $w$, since moving only adds
to the mass at the destination of each point.

Start with $r=\pi$. At step $i$, use (8) with $x,r$,
in its version for nonnegative rows. We obtain a row
$y_i=\mathbb E x M_u$ and a random suffix $f$ with
$$
            \mathbb E r M_f\le r(Q)y_i/(nc),
                           \qquad |u|,|f|\le T\Delta .
$$
Thus the expected sum of the entries of $rM_f$ multiplied
coordinatewise by $c/y_i$ is at most $r(Q)$. Where $y_i$
vanishes the suffix row vanishes almost surely. Choose a
realization $f_i$ with the bound and let the resulting
reweighted row be the next $r$. Its mass never increases.

Set $d=f_1\cdots f_D$ and
$$
           y=\frac1D\sum_{i=1}^D y_i M_{f_{i+1}\cdots f_D}.
$$
The stated length bound holds for each summand. An input
$a$ of positive initial mass contributes to the last $r$
the amount
$$
           \pi_a\prod_{i=1}^D
                       \frac{c}{y_i(af_1\cdots f_i)} .
$$
These contributions add even after trajectories meet.
The arithmetic mean of the denominators is at most
$y(ad)$. Their geometric mean is therefore at most
$y(ad)$ too. Summing the resulting lower bound for the
contributions proves (167).

**Uniform input.** Take $\pi=\mathbf1_Q/n$. For every word
$w$ and $C\subseteq Q$ put $k=|Qdw\cap C|$. Each point
of $Qdw$ has probability at least $1/n$. Convexity of
$t^{-D}$ in (167) gives
$$
                 (y M_w)(C)\ge c k (k/n)^{1/D}.                   \tag{168}
$$
This includes $k=0$. In particular $y_q\ge c n^{-1/D}$
on the entire image $Qd$. If $xM_s(F)\le M_0$ for every
$F$ in any given family and all $|s|\le H$, then
$$
 \begin{aligned}
    |Qd\cap w^{-1}F|&\le
          \left(n(M_0/c)^D\right)^{1/(D+1)}
                   &&(|w|\le H-L).                               \tag{169}
 \end{aligned}
$$
Use (168) with the empty word and $C=w^{-1}F$. Thus this
bound counts distinct inputs from the image even when
many coalesce under $w$. It also bounds the number of
fibres of $d$ from which inputs reach $F$ under $dw$.

For $D=\lceil\log n\rceil$, $1\le T\le n$ we have
$c\ge T/(2n)$ and $n^{1/D}\le e$, using the natural
logarithm and Euler's number here. Consequently a length
budget $l\ge D\Delta$ for $d$, $l\le H$, gives
$$
       |Qd\cap w^{-1}F|\le
           O\!\left(M_0\max\{1,n\Delta\log(n)/l\}\right)
                   \qquad(|w|\le H-l) .                           \tag{170}
$$
Take $T=\min(n,\lfloor l/(D\Delta)\rfloor)$.
In particular at $l=\Theta(n^2)$ with $M_0=O(1)$ this
gives $O(\log n)$ for arbitrary diameter. At the other
extreme $n\Delta\log n=o(l)$ one may take $D/\log n$
and $T/n$ both tending to infinity slowly, obtaining
$y_q\ge1-o(1)$ uniformly on $Qd$. This version gives
one dominating row without any assumption about rank
loss on returning to $Qd$.

For a cubic sequence use $x=n\mathbf1_Z/R$.
For every $|s|\le\lfloor H/2\rfloor$, $Zs$ is independent
through $\lfloor H/2\rfloor$ and $s$ acts injectively
on $Z$. Thus with the horizon in (169) taken to be
$\lfloor H/2\rfloor$ and $M_0=n/R$ we may use **all**
cliques through $\lfloor H/2\rfloor$ as the family.
The image obtained with $l=\lfloor H/4\rfloor$ has
size at least $R$. Each clique and every one of its
inverse sets through $\lfloor H/4\rfloor$ meets this
image in $O(\log n)$ points. Here $H$ again denotes
the fixed-price horizon of (6).

### 56. Charging the excess over one at the fixed rank price

Here the error for a word $w$ is $O(|w|/n^2)$, even for
the **sum** of the excesses at its outputs. A common law
on tests has a bound at this rate for positive deficits as
well. Its tests come from words of unrestricted length.
We prove a finite statement. The maximization is related to
the gradient method in
[L-FIBRE-PRICE](../research/lem-fibre-price.md).
We allow the initial mass to vary and choose a linear
penalty on each side of the threshold one.

Let a strongly connected action on $n\ge2$ states have
a set $Z$ of size $R>0$ and a number $p\ge0$ satisfying
$$
        R-|Zw|\le p|w|\qquad\text{for every word }w.              \tag{171}
$$
Choose $a>p$ and $0<\rho<1$ with
$\sigma=1-\rho-an\Delta/R>0$.
For a nonnegative row $z$ put
$$
       E(z)=\sum_i[z_i-1]_+,\qquad
       b(z)=\max_s\{E(zM_s)-a|s|\}.
$$
There exist a row $x\ge0$ of mass $m\ge R$ and a law on
pairs $(s,A)$ with $A\subseteq Qs$. Write $F_j=s^{-1}\{j\}$
for $j\in Qs$, and $\ell_i=\Pr(is\in A)$. Then
$$
 \begin{aligned}
      \rho\le\ell_i&\le\rho+an\Delta/R,&
      \ell_i&=\rho\quad(x_i>0),\\
       E(xM_w)&\le a|w|/\sigma
                    &&\text{for every }w.                         \tag{172}
 \end{aligned}
$$
In particular $x_i\le1$. For the very same law and every
$w$, with $z=xM_w$,
$$
 \begin{aligned}
    \sum_i z_i(\ell_i-\rho)
      &+\mathbb E\left(\sum_{j\in A}[1-z(F_j)]_+
                 +\sum_{j\in Qs\setminus A}[z(F_j)-1]_+\right)\\
      &\hspace{35mm}\le a|w| .                                    \tag{173}
 \end{aligned}
$$
Both sums in the expectation are nonnegative separately.

**Choice of the law.** Maximize
$$
 V(z)=\rho z(Q)-b(z)
       =\min_{s,\,A\subseteq Qs}
          \{\rho z(Q)-z(s^{-1}A)+|A|+a|s|\}
                       \quad(z\ge0).                              \tag{174}
$$
Only a shortest word for each transformation is needed.
The empty word gives $V(z)\le n-(1-\rho)z(Q)$, so a
maximizer $x$ exists. By (171), $b(\mathbf1_Z)=0$,
hence $V(x)\ge\rho R$ and $m=x(Q)\ge R$.

The dual of (174) minimizes $\mathbb E(|A|+a|s|)$
over laws with all loads $\ell_i\ge\rho$. Indeed put
one upper bound on the value variable for each term
of the minimum, keeping all $z_i$ nonnegative with no
upper bounds. By finite linear programming duality take
an optimal law. Complementary slackness gives
$\ell_i=\rho$ on the support of $x$ and
$$
       x(s^{-1}A)-|A|=E(xM_s)=b(x)+a|s|                            \tag{175}
$$
on each pair of positive probability. In particular,
$A$ includes every output of mass above one and no
output of mass below one.

**Cost of a change.** For any $z\ge0$, let $D(z)$ be
the expectation in (173). Expanding both positive parts
gives
$$
        V(x)-V(z)
          =\sum_i z_i(\ell_i-\rho)+D(z)
             +\mathbb E\big[b(z)+a|s|-E(zM_s)\big].              \tag{176}
$$
Indeed $D(z)=\mathbb E[E(zM_s)-z(s^{-1}A)+|A|]$
and $V(x)=\mathbb E(|A|+a|s|)$. The three terms on the
right of (176) are nonnegative. For $z=xM_w$ the
difference on the left is $b(xM_w)-b(x)\le a|w|$
by concatenation. This proves (173).

A largest atom of $x$ has mass at least $R/n$.
Route it to $i$ in at most $\Delta$ letters. The first
term in (173) implies the upper bound on $\ell_i$.
On an unselected fibre we have
$$
           [z(F_j)-1]_+\ge\sum_{i\in F_j}[z_i-1]_+ .
$$
Thus $D(z)\ge\sum_i(1-\ell_i)[z_i-1]_+\ge\sigma E(z)$.
This proves (172), including the exact bound for the
empty word.

**Lengths and mass.** If a word $u$ has rank $R$,
put $e_a=a|u|$. Since $b(x)\ge m-R-e_a$ and
$V(x)\ge\rho R$,
$$
  \begin{aligned}
      (1-\rho)(m-R)&\le e_a,&
                   b(x)&\le \rho(m-R),\\
      (a-p)\mathbb E|s|&\le V(x)-\rho R\le \rho e_a .
  \end{aligned}                                                   \tag{177}
$$
For the last line compare any dual pair against
$\mathbf1_Z$ using (171), then take expectations and
use $\ell_i\ge\rho$. For the upper bound combine
$V(x)\le\rho m$ with $V(x)\le \rho m-(m-R-e_a)$,
using the first up to $m=R+e_a$ and the second above
it. For every word $w$ there is also a two-sided
estimate on the selected fibres,
$$
 \mathbb E\sum_{j\in A}\big|xM_w(F_j)-1\big|
             \le b(x)+a\mathbb E|s|+2a|w|.                        \tag{178}
$$
The deficits have (173), and the excesses are bounded
by $E(xM_{ws})\le b(x)+a|ws|$.

Use (6) with $p=P/n^2$, $a=2p$ and $\rho=1/2$.
Then $\sigma=1/2-O(1/n)$, $m=R+O(e)$,
$b(x)=O(e)$, $\mathbb E|s|=O(|u|)$ and
$\mathbb E|A|=R/2+O(e)$. Every $|w|=o(n^2)$ has
both $E(xM_w)=o(1)$ and $D(xM_w)=o(1)$. In particular
with probability $1-o(1)$ **all** selected fibres meet
$Qw$, for each such choice of $w$. A union bound allows
any list of words of total length $o(n^2)$. The law
precedes the list.

The time scales differ from Section 54. The mean length
in (177) can be much larger than a quadratic protection
interval. Also the term $O(e)$ in (178) may be large
even when (173) is $o(1)$.

### 57. A law on sets and a law on terminal words

The initial row can also be integral in each realization.
We now optimize a law on sets. This gives a common price
for two different rank drops and for changes of arbitrary
subsets. The price for a fixed intervening word must be
used **before** seeing the set. The change made at its
output can depend on the set.

Use the finite hypothesis (171). Choose $0<\rho<1$,
$\delta=1-\rho$, $c>0$ and $a>(1+c)p$. Consider the
finite game with payoff
$$
      G(X,s)=|Xs|-\delta |X|+c|Qs|+a|s|,\qquad X\subseteq Q,        \tag{179}
$$
maximized in $X$ and minimized in the word $s$. For
each transformation it suffices to use a shortest word.
Take optimal laws $\pi,\mu$ on sets and words respectively,
with value $V$, using the same letter $G$ for averages.
Define the two nonnegative gaps
$$
        U(Y)=V-G(Y,\mu),\qquad J(t)=G(\pi,t)-V .
$$
The latter is nonnegative even for words longer than a
shortest representative. Throughout, $X,s$ are independent
samples from $\pi,\mu$.

**Identity.** For every word $w$,
$$
 \begin{aligned}
    &\delta\,\mathbb E_\pi (|X|-|Xw|)
     +c\,\mathbb E_\mu(|Qs|-|Qws|)\\
    &\qquad+\mathbb E_\pi U(Xw)+\mathbb E_\mu J(ws)
                              =a|w| .                             \tag{180}
 \end{aligned}
$$
Indeed subtract $G(Xw,s)$ from $G(X,ws)$. The terms
$|Xws|$ cancel and taking expectations gives the identity.
All four summands are nonnegative, and $U(X)=J(s)=0$
on the respective supports. For each individual $s$ in
the support and every $t$, comparison with $st$ gives
$$
       c(|Qs|-|Qst|)+\mathbb E_\pi(|Xs|-|Xst|)\le a|t|.            \tag{181}
$$
Thus each $Qs$ is independent through $\lceil c/a\rceil-1$.

**Changes after $w$.** For any $Y$ the gap has the formula
$$
       U(Y)=\max_{B\subseteq Q}
           \{\mathbb E_\mu(|Bs|-|Ys|)-\delta(|B|-|Y|)\}.           \tag{182}
$$
Consequently for $Y=Xw$ the expected value of this
maximum is at most $a|w|$, with the smaller budget
in (180) if some rank has been lost. In particular,
simultaneously for every $A\subseteq Q$, $D\subseteq Y$,
$$
 \begin{aligned}
         \mathbb E_\mu|As\setminus Ys|
                      &\le\delta |A\setminus Y|+U(Y),\\
         \mathbb E_\mu|Ys\setminus (Y\setminus D)s|
                      &\ge\delta |D|-U(Y).
 \end{aligned}                                                   \tag{183}
$$
Use $B=Y\cup A$ and $B=Y\setminus D$. Taking singletons
shows that the same law compares membership in $Y$ to
the probability of merging into the other points of $Y$:
$$
 \begin{aligned}
      q\notin Y\quad&\Longrightarrow\quad
             \Pr_\mu(qs\in Ys)\ge\rho-U(Y),\\
      q\in Y\quad&\Longrightarrow\quad
             \Pr_\mu(qs\in(Y\setminus\{q\})s)\le\rho+U(Y).
 \end{aligned}                                                   \tag{184}
$$
The same error works for all $q$ without a union bound.
For example, suppose $w$ ends in $v$ and $I\subseteq Qv$
is isolated point by point on $Qv$ through $L$. Then
$$
    \big[\rho-\Pr_\mu(|s|>L)\big]_+
                 \mathbb E_\pi|I\setminus Xw|\le a|w| .           \tag{185}
$$
In the first line of (183) take $A=I\setminus Y$.
For $|s|\le L$ the left side before averaging equals
$|A|$ by separation. This explains the relevance of the
length distribution, even if $I$ is a single point.

**Size estimates.** Suppose as in (6) there is a word
$u$ with $|Qu|=R$ and
$|Qs|+p|s|\ge R+p|u|$ for all $s$. Put $m=\mathbb E_\pi|X|$
and $b=(a-cp)|u|$. Then
$$
 \begin{aligned}
   (\rho+c)R+cp|u|&\le V\le(\rho+c)R+a|u|,\\
   R-b/\rho&\le m\le R+b/\delta,\\
    (a-(1+c)p)\,\mathbb E_\mu |s|&\le b .                         \tag{186}
 \end{aligned}
$$
For the lower bound use $G(Z,s)\ge(\rho+c)R+cp|u|
+(a-(1+c)p)|s|$ by (171). For the upper bounds use
$V\le G(\pi,u)\le\min(m,R)-\delta m+cR+a|u|$.

At the fixed price take $p=P/n^2$, $c=1$, $a=3p$
and $\rho=1/2$. Here $m=R+O(e)$, $\mathbb E_\mu|s|=O(|u|)$
and $\mathbb E_\mu|Qs|=R+O(e)$. The last estimate follows
from the rank price for the lower bound and from
$G(Z,\mu)\le V$ and (171) for the upper bound. Moreover
$$
   \mathbb E_\pi\big||X|-R\big|=O(e),\qquad
   \mathbb E_{\pi,\mu}
       \sum_{j\in Qs}\big||Xw\cap s^{-1}\{j\}|-1\big|
                                    =O(e+p|w|).                   \tag{187}
$$
For the first estimate retain $\mathbb E\min(|X|,R)$
in the upper bound using $u$ in (186). For the second,
the sum is $|Xw|+|Qs|-2|Xws|$ and (180) applied to the
word $ws$ with the independent $X$ bounds
$\mathbb E_{\pi,\mu}(|X|-|Xws|)$ by $a(|w|+\mathbb E|s|)/\delta$.

In particular for any prescribed list of words with
total length $o(n^2)$, with probability $1-o(1)$ both
$|Xw|=|X|$ and $Qws=Qs$ hold throughout the list and
the sum of the gaps $U(Xw)+J(ws)$ is $o(1)$.
This follows by summation and Markov's inequality.
For a word chosen as a function of $X$, (180) does
not directly give the bound with its expected length.
The list version charges all candidate words.

### 58. Simultaneous integer readings at a rank below twice the reference

We use (180) at the price in (6). Fix $0<\epsilon<1$
and take
$$
         c=1,\qquad p=P/n^2,\qquad a=3p,\qquad
         \delta=\epsilon/8,\qquad \rho=1-\delta
$$
in Section 57. All constants below may depend on
$\epsilon,P,\alpha$. Take **one** optimal pair $\pi,\mu$
in (179). The estimates on the means in Section 57 hold
with the changed fixed $\rho$.

For every $v$ put $A=Qv$ and
$$
  t_v(q)=\Pr_\mu(qs\notin(A\setminus\{q\})s),\qquad
  T_v=\{q\in A:t_v(q)\ge 2\delta\}.
$$
There is a constant $C_0$ for these parameters
such that
$$
 \begin{aligned}
   |T_v|&\ge
      \frac{2R-(1+2\delta)|A|-C_0(e+p|v|)}{1-2\delta},\\
   \mathbb E_\pi\sum_{q\in T_v}
        \left|\,|X\cap(wv)^{-1}\{q\}|-1\right|
      &\le a|wv|/\delta \qquad\text{for every }w .                \tag{188}
 \end{aligned}
$$
In particular for $|v|=o(n^3)$ and $|Qv|\le(2-\epsilon)R$
this gives $\Omega(n)$ specified outputs. If $|wv|=o(n^2)$,
with probability $1-o(1)$ the actual set $X$ hits **all**
of their inverse sets exactly once. That probability
estimate is for each prescribed $w$. The error in (188)
is linear in length, with no additive term involving $e$.

**Counting the outputs.** For each $s$ there are at least
$2|As|-|A|$ points of $A$ alone in their fibre on $A$.
By the fixed price and (186),
$\mathbb E_\mu|As|\ge R-O(e+p|v|)$. Sum the probabilities
$t_v(q)$, bounded by one on $T_v$ and by $2\delta$
elsewhere, to obtain the first bound in (188).

**Counting the errors.** For any $Y\subseteq A$, add
all missing points of $T_v$ at once. For fixed $s$ each
such point alone in its fibre on $A$ gives a different
new image. Hence (183) gives
$$
       \delta |T_v\setminus Y|
          \le\sum_{q\in T_v\setminus Y}(t_v(q)-\delta)
          \le U(Y).
$$
Apply this with $Y=Xwv$. The total excess above one in
the readings of (188) is at most $|X|-|Xwv|$. Charge
these two terms together in (180). This proves (188).
More generally the same argument for all points with
$t_v(q)>\delta$ gives
$$
 \mathbb E_\pi\sum_{q\in A\setminus Xwv}
          [t_v(q)-\delta]_+ + \delta\mathbb E_\pi(|X|-|Xwv|)
                              \le a|wv| .                          \tag{189}
$$

Each $q\in T_v$ belongs to $Qwv$ whenever $a|wv|<\delta$.
For $|v|=o(n^2)$ this gives protection on $Qv$ through a
common positive multiple of $n^2$ by the same argument
as in Section 5, using the fibre $v^{-1}\{q\}$. The new
information is the integer estimate for the smaller
random set before applying $wv$. The law works at every
choice of the terminal word $v$, and $T_v$ is determined
before sampling the set or choosing $w$.

**A restriction on concentration.** Suppose $T_v$ is
nonempty and $|Qv|\ge2$. In any field, take an affine
subspace $L$ of dimension $r$ in the row space on $Q$.
For every word $d$ we have
$$
             \Pr_\pi(\mathbf1_{Xd}\in L)
                 \le (r+1)a(|d|+n+|v|)/\delta .                  \tag{190}
$$
This also holds with $\mathbf1_X M_d$ in place of
$\mathbf1_{Xd}$, reading multiplicities in the field.

Indeed fix any one $q\in T_v$. The equations for a row
$z$ given by
$$
                 z((uv)^{-1}\{q\})=1 \qquad(|u|\le n)
$$
are inconsistent by [L-INCIDENCE](../research/lem-incidence.md)
at the nonempty proper target $v^{-1}\{q\}$. Its span
argument applies over the given field, since a reset can
be routed outside the target. Restricted to $L$, at most
$r+1$ equations already suffice for inconsistency. One
can successively lower dimension until the intersection
is empty. For each of these fixed $u$, failure of the
field equation for either random row requires the
ordinary integer count from $X$ under $duv$ to differ
from one. A single input reaching $q$ also gives exactly
one distinct point of $Xd$ reaching it. Use (188) and
a union bound.

For $|d|+|v|=o(n^2)$, every affine space carrying a fixed
positive fraction of the law has dimension at least
$\Omega(n^2/(|d|+|v|+n))$. This uses an actual distribution
on integral rows, so it applies simultaneously to changes
of the field. It does not show that any one sample passes
the tests for every $u$.

### 59. Two nested sets with a common set of exceptional inputs

For the next version of the game use the fixed price
$p=P/n^2$ of (6). We allow $0<d\le1/2$ to depend on $n$.
There is a law $\pi$ of pairs of subsets $I\subseteq O$
of $Q$ and a law $\mu$ of words $s$ with the following
properties. Use independent samples and put $a=4p$.
Then
$$
 \begin{aligned}
   d\,\mathbb E_\pi\big(\big||I|-R\big|+\big||O|-R\big|\big)
                     &\le 3e,&
   \mathbb E_\mu|s|&\le 3|u|,\\
   \mathbb E_\mu|Qs|&=R+O(e),&
                  \mathbb E_\pi|O\setminus I|&\le 3e/d .          \tag{191}
 \end{aligned}
$$
Every $Qs$ in the support is independent through
$\lceil1/a\rceil-1$. For every $w$ there is a nonnegative
error $U(Iw,Ow)$ satisfying
$$
 \begin{aligned}
  &(1-d)\mathbb E_\pi(|I|-|Iw|)+d\mathbb E_\pi(|O|-|Ow|)\\
  &\qquad+\mathbb E_\mu(|Qs|-|Qws|)
             +\mathbb E_\pi U(Iw,Ow)\le a|w|.                    \tag{192}
 \end{aligned}
$$
The following inequalities use this **one** error.
Write $B=Iw$, $C=Ow$. For each realization of the two sets
and all $D\subseteq B$, $E\subseteq Q\setminus C$,
$$
 \begin{aligned}
   &\mathbb E_\mu\big(|D|-|Bs\setminus(B\setminus D)s|
                            + |Es\setminus Cs|\big)\\
   &\hspace{32mm}\le d(|D|+|E|)+U(B,C).                           \tag{193}
 \end{aligned}
$$
In particular, simultaneously for every $q\in Q$,
$$
 \begin{aligned}
   q\in B\ &\Longrightarrow\
       \Pr_\mu(qs\in(B\setminus\{q\})s)\le d+U(B,C),\\
   q\notin C\ &\Longrightarrow\
       \Pr_\mu(qs\notin Cs)\le d+U(B,C).
 \end{aligned}                                                   \tag{194}
$$
Both tests now have the **small** upper bound. No constraint
is needed at points of $C\setminus B$, which all belong to
$(O\setminus I)w$. For example, choose $d\to0$ so slowly
that $e/d=o(n)$. For any prescribed list of words of total
length $o(n^2)$, with probability $1-o(1)$ one exceptional
set of $o(n)$ inputs suffices for the entire list, all its
images being taken by the given words. Both maps are
injective on their respective sets throughout the list
if the total length is also $o(d n^2)$. These statements
follow by Markov's inequality in (191) and (192).

**Proof.** The maximizing choices are the nested pairs.
Minimize in $s$ as in Section 57, using
$$
 G((I,O),s)= |Is|+|Os|-(1-d)|I|-d|O|+|Qs|+a|s| .
$$
Take saddle laws and use the same definitions of $V,U,J$
as in that section, so $U(B,C)=V-G((B,C),\mu)$.
Applying a word to both sets preserves nesting. Subtracting
the payoff after moving the sets from that after prepending
the word to $s$ gives (192) with equality after adding
$\mathbb E_\mu J(ws)$ on the left. Appending to each
active $s$ gives the asserted independence as in (181).
In the comparison for $U$ use $(B\setminus D,C\cup E)$,
which is always feasible, to prove (193).

For the sizes, (6) gives, for all $s$,
$$
       G((Z,Z),s)\ge 2R+e+p|s|.
$$
Testing $u$ against any pair and using
$|Tu|\le\min(|T|,R)$ separately for the two sets gives
$$
 G((I,O),u)\le 2R+4e
       -d\big(\big||I|-R\big|+\big||O|-R\big|\big).
$$
Average the first inequality against $\mu$, the second
against $\pi$, and compare with $V$. For the mean rank
retain $|Qs|$ in the first comparison to get the upper
bound. Use $|Qs|\ge R+e-p|s|$ for the lower bound.
This proves (191).

**Matching differences.** Take any two nested pairs
$(B,C),(B',C')$ with the same function $U$. In particular
they may be shifts by different words of different samples.
Put $D=B\setminus C'$ and $E=C'\setminus B$. For one
common word $s$ match points of $D$ to points of $E$ having
the same image. If $m_s$ is the maximum matching size,
$$
           \mathbb E_\mu m_s
              \ge (1-2d)|D|-U(B,C)-U(B',C').                     \tag{195}
$$
In fact $Bs\setminus(B\setminus D)s$ has expected size at
least $(1-d)|D|-U(B,C)$ by (193). These are distinct
images supplied by $D$. At most $|Ds\setminus C's|$ are
missing from $C's$, of expectation at most $d|D|+U(B',C')$
by the other half of (193). Every remaining image has a
supplier in $E$, as no point of $B\cap C'$ supplies it.
Take one edge per image. For each $s$ the lower count
works simultaneously for all subsets of $D$ by restricting
the resulting matching, at the cost of the same total
number left unmatched.

There is a limitation even when both errors vanish.
The matching uses a common terminal word drawn from
$\mu$. Its cost can exceed the quadratic interval of
protection in (32).

### 60. Complementary readings with many possible partners

Fix the laws of Section 59 and any word $v$. On $A=Qv$
weight a nonempty $F\subseteq A$ by
$$
       b_F=\Pr_\mu\big(F\text{ is a fibre of }s
                             \text{ restricted to }A\big).
$$
For each $q\in A$ we have $\sum_{F\ni q}b_F=1$.
Let $b_{qr}=b_{\{q,r\}}$ for distinct points, with
$b_{qq}=0$, and put $b_q=\sum_r b_{qr}$. The graph
can have small edge weights even at a vertex of large
weighted degree. The estimates below do not require a
positive lower bound on individual weights.

For nested $B\subseteq C\subseteq A$ say a fibre $F$
fails if $F\cap C=\varnothing$ or $|F\cap B|\ge2$.
In the first case mark the whole fibre, in the second
mark $F\cap B$. Write $H_F$ for the set of marks, empty
in all other cases. For every $T\subseteq A$,
$$
         \sum_{F:H_F\cap T\ne\varnothing} b_F
                         \le d|T|+U(B,C).                          \tag{196}
$$
Use $D=T\cap B$, $E=T\setminus C$ in (193).
In a missed fibre touching $T$, the addition gains one
image. In a fibre with at least two points of $B$, deleting
at least one of them saves at least one unit in the first
difference of (193), even when all of them are deleted.
Summing for each $s$ and averaging proves (196).

Put $g(q)=\sum_{r:\{q,r\}\text{ fails}}b_{qr}$,
summing over $r\ne q$. Each failed pair has both
endpoints marked. In particular
$$
 \max_{q\in A}g(q)\le d+U(B,C),\qquad
             \sum_{q\in A}[g(q)-2d]_+\le 2U(B,C).                 \tag{197}
$$
Use (196) first at singletons, then on the set with
$g(q)>2d$, counting a pair at most twice.
For full images there is the separate deterministic bound
$$
       \sum_{F:F\cap Qwv=\varnothing} b_F
               =\mathbb E_\mu(|Qvs|-|Qwvs|)\le a|wv|              \tag{198}
$$
by (192). This also bounds $b_F$ by the cost of any
prepend omitting the whole fibre.

**One set for many readings.** Fix $0<\tau\le1$ and
a list of $j\ge1$ words $w_i$ such that
$$
       jd+4a\sum_{i=1}^j|w_i v|\le\tau/4 .
$$
There is one realization $(I,O)$, with
$|O\setminus I|\le12e/d$, such that the signatures
$$
        z_q=(\mathbf1_{\{q\in I w_i v\}})_{i=1}^j,\qquad q\in A,
$$
satisfy the following conclusion. Off a set of at most
$(1+4/\tau)12je/d$ vertices, every $q$ with $b_q\ge\tau$
has partners of total weight at least $\tau/2$ with
signature $\mathbf1-z_q$. Indeed choose the realization with
the stated size bound and
$$
          \sum_i U(Iw_i v,Ow_i v)\le4a\sum_i|w_i v|
$$
by (191), (192) and Markov's inequality, with zero means
giving exact bounds. Let $D$ be the union of the images
of $O\setminus I$ under these words. At every vertex,
the weight of partners failing for **at least one**
of the $j$ nested pairs is at most $\tau/4$ by (197).
Discard $D$ and vertices sending weight greater than
$\tau/4$ into $D$. The latter number at most
$4|D|/\tau$ by symmetry and the degree bound of one.
For each retained $q$ of degree at least $\tau$, take
all partners outside $D$ that never fail. In each reading
exactly one endpoint is hit, proving the claim.

For example, among the retained vertices with $b_q\ge\tau$
and $\max_r b_{qr}\le\lambda$ the number of **distinct**
signatures is bounded by
$$
                           2\lambda |A|/\tau.                     \tag{199}
$$
For each signature represented, its complementary signature
occurs at least $\tau/(2\lambda)$ times, using $\lambda>0$.
These classes are disjoint. This works with the list fixed
before sampling $I$ and without discarding sets of partners
separately at each vertex before choosing the sample.

**When pairs contribute.** Write $b_1=\sum_{q\in A}b_{\{q\}}$,
$b_2=\sum_{\{q,r\}\subseteq A} b_{qr}$, summing over
unordered pairs of distinct points. Then
$$
                2b_1+b_2\ge 3R-|A|-6e-3p|v| .                   \tag{200}
$$
Indeed count the parts of a partition of $A$ into fibres,
subtracting the size of each part from three, and use
$\mathbb E_\mu|Qvs|\ge R-2e-p|v|$ by (6) and (191).
Thus for $|v|=o(n^3)$ and $|Qv|\le(3-\epsilon)R$ with
fixed $\epsilon>0$, either the singleton weights have
linear sum or linearly many vertices have $b_q$ bounded
below by a positive constant. In the latter case if the
maximum edge weight at all but $o(n)$ vertices tends to
zero, (199) gives $o(n)$ signatures on a linear set for
any list as above with $je/d=o(n)$, on taking a sufficiently
small fixed $\tau$. The estimate depends on the number
of readings. In particular it need not control the
signatures for all words through length $n$.

## Computations

Run the [neighbourhood check](../scripts/direct_attack/check_neighbour_deletion.py)
from the repository root.

~~~text
python run.py script scripts/direct_attack/check_neighbour_deletion.py
~~~

It enumerates all unordered pairs of distinct letters on two
to four states up to simultaneous state relabelling, requiring
all constant maps in the generated monoid. This is equivalent
to strong connectivity and synchronization. Repeated letters
alone cannot meet both requirements. Breadth-first search
computes all maps and their least costs. For each nonconstant
map $v$ at its least cost and each $p\in Qv$ use the finite
refinements of (20) and (26), the closest other output distance
$d$ and the least uniform $\delta$ from Section 9.

For (20) test every nonempty starting subset, root and positive
$h$ meeting the premise, computing the first miss directly.
For (26) take $B=d-1$, all targets $y$, nonempty forbidden sets
excluding $y$ with their actual pair diameter $b$, all roots
and all nonempty companion sets satisfying the budget with
$j$ their size. Check existence by scanning the monoid.
The expected counts are

| $n$ | Automata | (20), $h=1$ | (20), $h=2$ | (26), $j=1$ |
|---:|---:|---:|---:|---:|
| 2 | 2 | 4 | 0 | 0 |
| 3 | 21 | 2,310 | 36 | 1,728 |
| 4 | 395 | 717,016 | 17,264 | 860,064 |

No larger $h$ or $j$ meets the premises here. In particular
these orders do not test routing with several companions.
The checks do not verify (27) or the asymptotic claims.

Run the [pair predecessor check](../scripts/direct_attack/check_pair_predecessors.py)
separately.

~~~text
python run.py script scripts/direct_attack/check_pair_predecessors.py
~~~

Use the same alphabet and state symmetries on three and
four states. Require strong connectivity, allow nonsynchronizing
actions, and take $v$ empty. For each $2\le h<n$ and $p$
compute the least step allowance for the local alternative
above, enlarged to at least $\Delta$. Skip an infinite allowance.
For every $x$ and terminal first state different from $p$,
use the relations of (30). Search for (28) by trying step maps,
with or without a checkpoint, keeping all old mark positions
and forbidding every return. Future choices depend only on
these positions, the current map, step index and mark count.
At $h$ marks check the inverse sets directly. When protection
holds through $(2h-2)l$, also test for the suffixes preserving
the inverse sets in (30). The expected counts are

| $n$ | $h$ | (28) alone | (28) and (30) |
|---:|---:|---:|---:|
| 3 | 2 | 414 | 36 |
| 4 | 2 | 20,436 | 552 |
| 4 | 3 | 20,436 | 384 |

The two counts in a row are disjoint. These checks do not
require the inverse sets to be nonempty, or test the additional
prepend in (31).

Run the [trajectory check](../scripts/direct_attack/check_trajectory_cover.py)
from the repository root.

~~~text
python run.py script scripts/direct_attack/check_trajectory_cover.py
~~~

It takes all ordered lists of $m$ maps $Q\to Q$, including
repetitions, and all subsets of the events outside the actual
prefix images. Events inside those images are already covered
and never change (18). It compares the recurrence, the largest
admissible family and the smallest path cover by finite enumeration.
The expected counts are 2,736 cases at $(n,m)=(2,4)$ and 398,520
at $(3,3)$ with all three counts equal. No connectivity, reset
or protection restriction is used in this check.

The existing [rank product checks](../research/calc-rank-product.md)
test an input to Part 1. The finite checks do not verify the
asymptotic claims.

## Failed routes and counterexamples

A hit at a terminal point after a merger can come from either
incoming position. Equation (12) only uses the end of the
short interval containing the insertion. Protection still
holds there. Also (3) starts with no labels. An arbitrary
initial set such as $Z$ need not have the coverage in (10).

There is a precise sufficient improvement for excluding (2).
If (3) were $O(K)$ at $t$ empty for the same insertion rule,
start empty and make $3n$ attempts with $v=a$ and a fixed
$p\in C(a)$. Protection follows as in Section 5. At the
empty set use the empty test prefix. Otherwise use incidence
on the occupied set, then append the test and $a$. Each
attempt inserts one label or loses at least one position.
The total cost gives $K\le1+3n(n+|a|)/n^2=o(n)$.
A linear loss bound would leave $3n-o(n)$ positions, impossible.
The quadratic term in (3) comes solely from summing (10)
at successive interval ends. At present it permits this run.

## Proposed integration

Section 8 uses only established nodes and the elementary
counting arguments here. It gives a separate route to the
general target through the minimum trajectory cover in (18).
It does not require the rank comparison in (1) or the
logarithmic cost estimate from PR 41.

Compare (1) with [Part 13](pr-41.md#renewing-protection-at-successive-cuts)
and (5) with [Part 10](pr-41.md#multiplying-vertex-weights-along-one-word).
Equations (9)–(12) address the prior gap about the two positions
immediately before a merger. Removing the quadratic accumulation
would rule out a linear number of singleton intersections at
subquadratic length. Even this would give $m\ge2\alpha$, leaving
the general reset problem for larger ratios.
