# Question and scope

Which configurations would a family with a positive cubic reset
ratio have to realize? The target is the uniform bound $R_n=o(n^3)$
for complete synchronizing automata over arbitrary finite alphabets.
**The unrestricted bound remains open.** This is a paper draft for
review. No claim below has been promoted to a research node.

Read the [handoff](../HANDOFF.md) for the next problem and the
[subcubic map](../research/main-subcubic.md) for the established inputs.
The sections below can be read independently using the links in their
proofs. Symbols, constants, section numbers and equation numbers are
local to each part. Words act on the right and all length bounds count
original letters. A rank reached without a stated length bound may
require a long word.

## Derivations and tentative claims

1. [First passage below twice the limiting rank](#first-passage-below-twice-the-limiting-rank). At arbitrary diameter, a bound for singleton intersections and the time to reach a rank below twice the minimum subcubic density.
2. [Compulsory pairs and rank intervals](#compulsory-pairs-and-rank-intervals). A comparison of triples with compulsory pairs and its application to the rank profile for small diameter.
3. [Slow implications and relative rank](#slow-implications-and-relative-rank). A protected point, a pair fan, and the obstruction in a minimal nontrivial congruence.
4. [Overlapping congruence classes](#overlapping-congruence-classes). A change of automaton that lowers the index when a short chain of overlaps exists.
5. [Kernels on marked tuples](#kernels-on-marked-tuples). A common suffix and variable prefixes for prescribing small kernels. These give a range of word ranks.
6. [Full local transformation monoids](#full-local-transformation-monoids). Routes to a common ordered list, followed by an idempotent whose length is unrestricted.
7. [Singleton cuts and invariant subspaces](#singleton-cuts-and-invariant-subspaces). A short word that annihilates all invariant subspaces containing no state difference.
8. [Sparse maps and ordered tuples](#sparse-maps-and-ordered-tuples). A matching argument for several roots and an integral interpolation identity for tensor powers.

The first two arguments have independent inputs from the existing
rank and capacity results. The third gives the finite protection
argument used for marked tuples and the minimality argument used for
overlapping classes. For invariant subspaces, read the last four
parts in order. The main distinction in that chain is between
short actions on marked points and the cost of prescribing an
entire word image.

## First passage below twice the limiting rank

Under a positive cubic reset ratio, how early can the minimum
rank fall strictly below twice the minimum subcubic rank?
We use complete strongly connected synchronizing automata, right
actions, $n$ states $Q$, diameter $\Delta$, and minimum rank
$r(t)$ within $\lfloor t\rfloor$ original letters.

### Derivations and tentative claims

**Theorem.** Pass to an extracted sequence with positive limiting
cubic reset ratio. Let $\alpha$ be the minimum subcubic rank
density in [D-RESET-SCALES](../research/def-reset-scales.md).
Then
$$
       \liminf r(s)/n\ \ge\ 2\alpha
                      \qquad\big(s=o(n^2/\log n)\big).              \tag{1}
$$
This holds at arbitrary state diameter. Equivalently, for every
fixed $\eta>0$, getting down to $(2\alpha-\eta)n$ requires
$\Omega_\eta(n^2/\log n)$ letters, with a constant allowed to
depend on the sequence. This strengthens the linear-time
comparison of [R-SEPARATED-DENSITIES](../research/cor-separated-densities.md).

There is more information about the partition. Take a fixed price
$P$ sufficiently large as specified below, let $u$ minimize
$$
                         |Qu|+P|u|/n^2,
$$
and put $Z=Qu$, $R=|Z|$. For every $a$ of length $o(n^2/\log n)$,
all but $o(n)$ nonempty fibres of $u$ have at least two
representatives in $Qa$. The same proof permits some larger
intersections to be counted with the singletons.

The main estimate adds extra points to the independent set $Z$
while retaining the trajectory of **all of $Z$**. A single
random extension places many of the added points into a prescribed
part of the partition. Every such point uses up a missing fibre
of the old image. The length of the reference word $u$ enters
the estimate only as a cost in this missing-fibre bound.

### Proof in progress

#### 1. A finite bound on occupied fibres

Fix $P>0$ and the minimizer $u$ as above. Write
$$
       H=\lceil n^2/P\rceil-1,\qquad e=P|u|/n^2 .
$$
By comparison with $uw,wu$ and $uwu$, for every $|w|\le H$,
$$
 \begin{split}
          |Zw|&=R,\qquad Qw\text{ meets every fibre of }u,\\
          R-|Zwu|&\le e+P|w|/n^2 < e+1.                            \tag{2}
 \end{split}
$$
Throughout, a fibre is nonempty unless indicated otherwise.

Say that $S$ is independent through $B$ if every word of length
at most $B$ is injective on it. Let $p\in Qv$, with $|Qv|\ge2$,
satisfy
$$
               pb\notin (Qv\setminus\{p\})b\qquad (|b|\le B).      \tag{3}
$$
Let $h,T\ge1$ be integers and $a$ a word. Suppose
$$
          h(n+|v|)+T\Delta+|a|+j\le\min(B,H),\qquad j\ge0 .
$$
Let $\mathcal D$ be any family of fibres $F$ of $u$ for which
each two distinct states in $Qa\cap F$ merge within $j$
letters. This includes every singleton intersection. Put
$d_T=1-(1-1/n)^T$. Then
$$
             \boxed{\quad
      |\mathcal D|\le (e+1)\left(1+\frac{R}{h d_T}\right).
                    \quad}                                        \tag{4}
$$
In particular with $T$ of order $n$, a linear family of such
fibres forces $h=O(e+1)$.

*Adding the extra points.* Start with $S=Z$ and spend at most
$n+|v|$ per step. At each step some word $t$ of length at most
$n$ has $Stv$ missing $p$. Indeed every test of $v^{-1}\{p\}$
through length $n$ on $S$ has size at most one by the remaining
independence budget. If all have size one, the all-ones row on
$S$ solves the impossible equations of
[L-INCIDENCE](../research/lem-incidence.md). Replace $S$ by
$Stv\cup\{p\}$. Independence for the unused budget follows from
the previous independence and (3). This is the enlargement
in [P-ADD-PASSING-POINT](../research/prop-add-passing-point.md).
Only (3) is needed here.

After $h$ steps we have a word $b$ of length at most $h(n+|v|)$
and a disjoint union
$$
        S=Zb\ \dot\cup\ W,\qquad |W|=h ,
$$
independent through $T\Delta+|a|+j$.

*Sending the extra points to the specified family.* Apply
[L-SUFFIX-DOMINATION](../research/lem-suffix-domination.md)
with first row $n\mathbf1_W/h$ and second row $\mathbf1_Z$.
The geometric sum gives words $w$ and random suffixes $t$ of
length at most $T\Delta$ with
$$
            \mathbb E\,\mathbf1_W M_w
                     \ \ge\ \frac{h d_T}{R}\,
                                     \mathbb E\,\mathbf1_Z M_t .
$$
The two occurrences of $Z$ in the argument have different
roles. The reference on the right need not follow the word $b$.
Append $a$ on both sides and count points in the union of
$\mathcal D$. By (2), $Zta$ meets at least $|\mathcal D|-e-1$
members. On the left each hit by $Wwa$ is on a different fibre,
and that fibre cannot also meet $Zbwa$. Otherwise two points
of $S$ merge in budget. By (2) there are fewer than $e+1$
such misses, using the word $bwa$. This gives
$$
                 \frac{h d_T}{R}(|\mathcal D|-e-1)\le e+1,
$$
as required. $\square$

#### 2. A partition with many singleton intersections has small price cost

Here is the second ingredient. Suppose that along a subsequence
$|a|=O(n^2)$ and at least $\sigma n$ fibres of $u$ meet $Qa$ in
exactly one point, where $\sigma>0$ is fixed. We show that for a
sufficiently large fixed $P$,
$$
                              e=O_\sigma(\log n).                   \tag{5}
$$
The required lower bound on $P$ does not depend on $\sigma$.

Choose a continuity time $c>0$ of the cubic rank profile $A$
so close to zero that $\alpha-A(c)<\alpha/1024$. This uses
[T-CUBIC-SLOPE](../research/thm-cubic-slope.md). Choose $P$ above
the threshold of [R-CUBIC-PRICE](../research/cor-cubic-price.md)
and greater than $40/c$. Then $R/n\to\alpha$ and $e=o(n)$.

First we get a word of length $O_\sigma(n^2)$ and rank at most
$R+\alpha n/1024$. This uses the count of nonsingleton intersections
in [L-RANK-PRODUCT](../research/lem-rank-product.md) directly.
For every word $g$ of length $O_\sigma(n^2)$ the bound
$$
       R-|Zgu|\le e+P|g|/n^2=o(n)
$$
holds even if $|g|>H$. Thus the total excess over one among
the occupied fibres of $u$ from $Zg$, with multiplicities,
is $o(n)$.

Let $X=Qb$ for any $b$ of length $O_\sigma(n^2)$, and let
$E=X\setminus Zb$. We have $|E|\le |X|-R+o(n)$. Let
$\mathcal M$ consist of the fibres of $u$ meeting $Qa$ in
two or more points, so $|\mathcal M|\le R-\sigma n$.
Choose $T_0=O_\sigma(n)$ with $d_{T_0}\ge1-\sigma/2$.
Use suffix domination again with first row $n\mathbf1_Z/R$
and second row $\mathbf1_E$, then append $a$. For some
$|t|\le T_0\Delta$, the number of points of $Eta$ in the union
of $\mathcal M$ is at most
$$
       \frac{|E|}{R d_{T_0}}\big(|\mathcal M|+o(n)\big)
                          \le (1-\sigma/2)|E|+o(n).
$$
If $E$ is empty take $t$ empty. Within that union $Zbta$
contributes at most $|\mathcal M|+o(n)$ points by the excess
bound. Outside, the whole $Xta$ contributes at most
$R-|\mathcal M|$ points by the choice of $\mathcal M$.
Consequently
$$
             |Xta|-R\le(1-\sigma/2)(|X|-R)+o(n).
$$
Starting with $Q$, a fixed number of iterations gives the
claimed word. The concatenated length is $O_\sigma(n^2)$
and each error is uniform at these fixed length multiples.

Write $s_0$ for its length and $K=\lfloor cn^3\rfloor$.
Then $D=r(s_0)-r(K)\le r(K)/128$ for large $n$. Apply
[T-FINITE-RANK-LOSS](../research/thm-finite-rank-loss.md)
with $T=n$ and end time $K$. At
$t_0=\lceil 2(s_0+n\Delta)\log_2(2n)\rceil$ we have
$$
             r(t_0)-r(l)\le n^{-2}+10D l/K
                                      \qquad(t_0\le l\le K).
$$
If $|u|\le t_0$ then (5) holds already. Otherwise $|u|<K$
eventually and price optimality gives
$$
       e\le P t_0/n^2+r(t_0)-r(|u|)
          \le P t_0/n^2+n^{-2}+(20/c)|u|/n^2 .
$$
Absorb the last term, proving (5).

#### 3. The first time below twice the reference rank

Suppose that some $a$ of length $s=o(n^2/\log n)$ gives at
least $\sigma n$ singleton intersections on a subsequence.
Use (5). Pick one such intersection $Qa\cap F=\{p\}$. The
fibre $a^{-1}\{p\}$ meets every $Qw$ with $|w|\le H-s$ by
(2) applied to $wa$. By
[T-PROTECTED-OUTPUT](../research/thm-protected-output.md)
we have (3) for $v=a$ and $B=\lfloor\beta n^2\rfloor$ for a
fixed $\beta>0$, chosen below $1/(2P)$. Indeed the row
$n\mathbf1_Z/R$ has atoms bounded by $n/R=O(1)$ through $H$,
so the multiplier $G$ in that theorem is bounded and
$|a|+n=o(n^2)$.

Set
$$
        T=\lfloor\beta n/4\rfloor,\qquad
        h=\left\lfloor\frac{\beta n^2}{4(n+s)}\right\rfloor .
$$
Then $d_T$ is bounded away from zero, $h/\log n\to\infty$,
and the budget of Section 1 holds with $j=0$. Formula (4)
bounds the number of singleton intersections by $o(n)$, a
contradiction. This proves the partition assertion. Every
fibre meets $Qa$ by (2), so $|Qa|\ge2R-o(n)$. Taking an
optimizer proves (1). $\square$

Under the assumption of Section 2, (4) also bounds the
number of fibres with a common upper bound on their internal
pair distances on an arbitrary image, whenever a point
satisfying (3) and the displayed budget are available.

#### 4. A version keeping the diameter and the two length scales

If $s=|a|=o(n^2)$ and at least $\sigma n$ intersections are
singletons, the proof of (5) actually gives
$$
                1+e=O_\sigma\left(1+
                         \frac{s+n\Delta}{n^2}\log n\right).
$$
Indeed the initial fixed number of contractions gives
$s_0=O_\sigma(s+n\Delta)$. With the choice of $h,T$ in
Section 3, (4) implies
$$
                   (n+s)(s+n\Delta)
                               =\Omega_\sigma(n^4/\log n).          \tag{6}
$$
Here $(n+s)/n^2=o(1)$ absorbs the additive constant.
Consequently the short-image conclusion holds for all lengths
violating (6) by an unbounded factor.

For that same linear number of singleton intersections one
can instead apply (4) with **any** $v,p$ satisfying (3)
through $\beta n^2$ for fixed $\beta>0$. Decreasing $\beta$
below $1/(2P)$ if necessary, this gives
$$
      (n+|v|)(1+e)=\Omega_{\sigma,\beta}(n^2).
$$
For $|v|$ comparable with or larger than $n^2$ the bound is
automatic. Otherwise use $h$ of order $n^2/(n+|v|)$.
In particular a point protected on a linear-length image
through a fixed quadratic window implies the stronger conclusion
$\liminf r(s)/n\ge 2\alpha$ for every $s=o(n^2)$. The point need
not belong to any of the fibres with a singleton intersection.

### Computations

This argument uses the finite rank loss bound and deterministic
inequalities for the expectation of a law on short words.
No search is needed.

### Failed routes and counterexamples

The loss of $e$ in (2) for $Zwu$ comes from the second copy of
$u$. The bound that $Qw$ meets every fibre of $u$ does not
hold with $Z$ replacing $Q$. The logarithm in (5) comes from
the initial length in [T-FINITE-RANK-LOSS](../research/thm-finite-rank-loss.md).
The estimate does not preclude a transition below $2\alpha n$
at length $n^2/\sqrt{\log n}$ when the diameter is linear.

### Proposed integration

The finite estimate (4) belongs with the
[protected point route](../research/main-pair-orbits.md) and
the consequences (1) and (6) with
[the rank comparisons](../research/main-rank-ratios.md).

## Compulsory pairs and rank intervals

Can a positive cubic delay survive the first rank change from
$8\alpha$ to $4\alpha$ below exponent two? See the
[open profile](../research/note-orbit-gap.md),
[rank map](../research/main-rank-ratios.md) and
[subcubic map](../research/main-subcubic.md).

This draft uses right actions and counts original letters. All automata
are complete, deterministic, strongly connected and synchronizing,
with arbitrary finite alphabets. The first two lemmas are finite.
The profile applications use the notation of
[T-INTEGER-RATIOS](../research/thm-integer-ratios.md) and
[T-CAPACITY-QUANTIZATION](../research/thm-capacity-quantization.md).
Write $\Delta$ for the directed state diameter and $r(t)$ for the
minimum rank within $\lfloor t\rfloor$ letters.

### Derivations and tentative claims

A pair in a short image $Y=Qd$ is called compulsory through $H$ if
it meets $Qwd$ for every $|w|\le H$. This condition refers to
prepending. A triple is mergeable through $h$ if some single word
of length at most $h$ maps its three vertices to the same state.

The key observation concerns one subimage of $Y$. At an isolated
vertex every other member of a mergeable triple containing that
vertex must be missing. If one endpoint of a compulsory pair is
missing, the other endpoint must be present and, with enough slack,
isolated. Thus one can alternate triples and pairs as often as needed
on the *same subimage*. A matrix calculation shows why both families
cannot have large disjoint subfamilies on a rank plateau.

### Proof in progress

#### 1. A finite inequality for two families

On a set $Y$ of size $m$ let $\mathcal T$ consist of triples and
$\mathcal P$ of pairs. Suppose for each $x\in Y$ there are disjoint
sets $I_x,D_x\subseteq Y$ with $x\in I_x$ satisfying

* if $y\in I_x$ and $y\in T\in\mathcal T$, then $T\setminus\{y\}\subseteq D_x$,
* if $y\in D_x$ and $\{y,z\}\in\mathcal P$, then $z\in I_x$.

For either family $\mathcal A$ let $c(\mathcal A)$ be the maximum
of $\sum_{U\in\mathcal A}|U|w_U$ over nonnegative weights with
$\sum_{U\ni y}w_U\le1$ at each vertex. Put
$\delta_{\mathcal A}=m-c(\mathcal A)$. For every positive integer $l$,
$$
    m-l(\delta_{\mathcal T}+\delta_{\mathcal P})\le m^2 2^{-l}.       \tag{1}
$$

*Proof.* For optimal weights form symmetric matrices with diagonal
zero, setting for $y\ne z$
$$
 A_{yz}=\tfrac12\sum_{T\supseteq\{y,z\}}w_T,\qquad
 B_{yz}=\sum_{P\supseteq\{y,z\}}w_P .
$$
Every row and column sum is at most one. The total deficits are the
two $\delta$'s. If a nonnegative row $f$ is supported on $I_x$,
then $fA$ is supported on $D_x$. Each triple has at most one point
in $I_x$. Thus $(fA)_z\le\|f\|_\infty\sum_{T\ni z}w_T/2$.
Multiplication by $B$ returns the support to $I_x$ without
increasing the maximum entry. Consequently every entry of
$(AB)^l$ is at most $2^{-l}$, by starting separately at each
unit row. On the other hand, starting at $\mathbf1_Y$, every
intermediate row is bounded above by $\mathbf1_Y$, so each
multiplication loses at most the total deficit of that matrix.
Comparing total masses proves (1). In particular the two deficits
cannot both be $o(m/\log(2m))$. No word is appended while taking
matrix powers. $\square$

#### 2. A matching gives nearly full fractional coverage

Let $Y=Qd$ have size $m$, let $T\ge1$ be an integer, and set
$$
 b=\max_{|s|\le T\Delta}(m-|Ysd|),\qquad
 E=b+m(1-1/n)^T .
$$
Suppose $M>0$ disjoint $j$-sets in $Y$ are given, with $j=2$ or $3$.
Assume that for every such set $U$ and every $|s|\le T\Delta$,
the pullback $Y\cap(sd)^{-1}U$ lies in a family $\mathcal A$
of $j$-sets whenever it has size $j$. Then
$$
                 \delta_{\mathcal A}\le 3m E/M .                    \tag{2}
$$

*Proof.* By finite linear programming duality, $c(\mathcal A)/j$
is the minimum total mass $Z$ of a nonnegative row $z$ on $Y$
whose sum on each set of $\mathcal A$ is at least one. The
constant row $1/j$ shows $Z\le m/j$. If $2b\ge M$ the result
is immediate. Otherwise the family is nonempty and $Z>0$.

For each map $sd$ on $Y$, at most $b$ outputs have no preimage,
and the total excess over one on the others is at most $b$.
At most $2b$ of the $M$ disjoint sets have a pullback of size
different from $j$. The other pullbacks are disjoint members of
$\mathcal A$. On the union $V$ of the given sets this gives
$(zM_{sd})(V)\ge M-2b$.
By [L-STABLE-COUPLING](../research/lem-stable-coupling.md)
applied to $nz/Z$ and scaled back, a convex combination of
these rows differs from $(Z/m)\mathbf1_Y$ in either one-sided
mass by at most $(Z/m)E\le E$. Hence
$$
               Z j M/m\ge M-2b-E .
$$
This is (2) since $\delta_{\mathcal A}=m-jZ$. $\square$

#### 3. Compulsory pairs on a power interval

Extract a sequence with $\operatorname{rt}/n^3\to\tau>0$ and
$\log_n\Delta\to\gamma$. Let $R$ and $B$ be constant with
values $R_0,B_0$ on $(a,b)\subset(1+\gamma,2)$, and put
$k=R_0/B_0\ge3$. This is an integer by
[T-CAPACITY-QUANTIZATION](../research/thm-capacity-quantization.md).
Choose fixed
$$
 a<s<i<l<b,\qquad h=\lfloor n^i\rfloor,\qquad H=\lfloor n^l\rfloor .
$$
Let $Y=Qd$, $|d|\le n^{s+o(1)}$, $|Y|\le r(n^s)$,
and suppose every fibre through $H$ meets $Y$ in at most $k$
points. These are precisely the image bounds obtainable by
[T-SIMULTANEOUS-THINNING](../research/thm-simultaneous-thinning.md)
starting at a rank minimizer through $n^s$.
Suppose also that some $p\in Qv$, $|v|=o(H)$, stays separate
from every other point of $Qv$ through $H$.

**Claim.** There is a set of $n^{1+s-b+o(1)}$ or fewer vertices
meeting all compulsory pairs through $H$ on $Y$. All compulsory
singletons can be included within the same upper bound.

*Proof.* Here $m=|Y|=(R_0+o(1))n$. Take
$T=\lceil 6n\log(2n)\rceil$ in (2), with natural logarithm.
The return loss in (2) is at most
$r(n^s)-r(2|d|+T\Delta+n^s)\le n^{1+s-b+o(1)}$
by [T-RANK-LOSS](../research/thm-rank-loss.md), using any
slightly larger interior exponent and then decreasing the
excess to zero. The geometric tail is negligible.

There are $\Omega(n)$ vertex-disjoint mergeable triples
through $h/2$ in $Y$. Otherwise, on a further subsequence
remove the $o(n)$ vertices of a maximal such packing. Every
fibre through $h/2$ meets the remainder in at most two points.
Putting weight $1/2$ there gives $B_0\ge R_0/2$, a contradiction.
Let $\mathcal T$ be all mergeable triples through $h$.
Pulling back the given triples by $sd$ as in (2) gives a common
merger at cost at most $T\Delta+|d|+h/2\le h$. Consequently
$\delta_{\mathcal T}=O(E)$.

Let $\mathcal P$ be all compulsory pairs through $\lfloor H/2\rfloor$.
If $M$ disjoint pairs are compulsory through $H$, their pullbacks
of size two in (2) belong to $\mathcal P$. Indeed
$Qwd\subseteq Y$, and $Qwdsd$ meets the original pair for
$|w|\le H/2$, since $|wds|\le H$. Thus
$\delta_{\mathcal P}=O(mE/M)$ if $M>0$.

For each $x\in Y$, take a route $t$ of length at most $\Delta$
with $ptd=x$. Set $Y_x=Qvtd$, $D_x=Y\setminus Y_x$, and let
$I_x$ be the points of $Y_x$ staying separate from the rest of
$Y_x$ through $h$. Protection on $Qv$ gives $x\in I_x$.
A mergeable triple through $h$ containing an isolated point
cannot contain a second member of $Y_x$. If $\{y,z\}\in\mathcal P$
and $y\in D_x$, then $z\in Qwvtd$ for all $|w|\le H/4$, by
nesting and $|wvt|\le H/2$. Apply
[L-DIAMETER-PROTECTION](../research/lem-diameter-protection.md)
to the word $vtd$ with window $\lfloor H/4\rfloor$ and row
$n\mathbf1_Y/m$. Its atoms remain bounded by $kn/m$ throughout.
Since $n\Delta+|vtd|+h=o(H)$, this gives $z\in I_x$.
All such implications refer to the original $Y_x$.

Use (1) with $\lceil\log_2(4m)\rceil$ rounds. Since
$E\log(2m)=o(m)$, we get $M=O(E\log(2m))$. Endpoints of
a maximal matching hit all the pairs. For singletons, any two
distinct compulsory singletons form a compulsory pair, so
at most one additional vertex is needed. $\square$

#### 4. Each additional unavoidable output costs at least three

Under the hypotheses of
[T-OUTPUT-CAPACITY](../research/thm-output-capacity.md),
$$
                       R_0 M\ge k+3(j-1).                           \tag{3}
$$
Here $M$ is the upper bound on the mass sent to $F$, $u$ has length
at most $n^a$, and the distinct points $e_1,\ldots,e_j\in Qu\cap F$
all occur in $Qwu$ for every $|w|\le n^b$.

*Proof.* Use the same $s,i,l$ and $Y$ as in Section 3. As in
[T-OUTPUT-CAPACITY](../research/thm-output-capacity.md), thin
first for $F$ with threshold $K+1$ where $K=\lfloor R_0 M\rfloor$,
then for all singletons at threshold $k+1$, using a normalized
capacity optimizer through $2H$ for the latter. We obtain the
hypotheses on $Y$ and
$\mathbf1_Y M_w b_F\le K$ through $H$, where $b_F$ is the
indicator column. For protection take $v=u$, $p=e_1$.
Indeed a capacity optimizer through $4 n^{(l+b)/2}$, scaled
to mass $n$, has bounded atoms throughout that window.
[L-DIAMETER-PROTECTION](../research/lem-diameter-protection.md)
applies there and gives protection through $H$.

For $P_j'=u^{-1}\{e_j\}$ and likewise $P_r'$ for $1\le r\le j$,
every $Y\cap t^{-1}P_r'$ with $|t|\le 3h$ meets every
$Qwd$ for $|w|\le H$. This follows from $|wdt|\le n^b$
and the hypothesis on $e_r$. Thus every such set of size
one or two meets a common $S\subseteq Y$, $|S|=o(n)$,
by Section 3. Empty sets are impossible.

Apply [L-SUFFIX-DOMINATION](../research/lem-suffix-domination.md)
to $n\mathbf1_Y/m$ and $\mathbf1_S$ with $T=n$.
The random suffix $g$ of length at most $n\Delta=o(h)$ satisfies
$$
        \mathbb E\,\mathbf1_S M_{gw} b_{P_r'}
                   \le 2 k |S|/m=o(1)\quad (|w|\le2h)
$$
for every $r$, since the comparison word followed by $wu$
reads a fibre through $H$. Use $g$ empty if $S$ is empty.
Put $z=\mathbb E\,\mathbf1_Y M_g$. The probability of fewer
than three inputs is at most the displayed expectation.
Consequently for $|w|\le 2h$,
$$
            z M_w b_{P_r'}\ge3-o(1),\qquad
            \sum_{r=1}^j z M_w b_{P_r'}\le K.
$$
The second inequality uses disjointness and the test of $F$ by
$gwu$. Route any atom after a word through $h$ into $P_1'$.
The other $j-1$ readings cost at least $3-o(1)$ each.
Thus $z$ divided by $K-3(j-1)+o(1)$ is feasible for $C(h)$.
The denominator is positive since $K\ge 3j$.
Using $m/n\to R_0$ yields (3). $\square$

#### 4a. A reverse bound and the equality case

Assume now that $x$ is calibrated, so $xM_w b_F=M+o(1)$
uniformly through $n^b$, and $Qu\cap F$ consists of exactly
the $j$ displayed outputs. With $K=R_0M$ we have
$$
                      k+3(j-1)\le K\le kj .                         \tag{3a}
$$
The upper bound does not require unavoidability of the individual
outputs. It follows from [L-FIBRE-CAPACITY](../research/lem-fibre-capacity.md)
with $T=\lceil6n\log(2n)\rceil$, the word $u$, empty terminal word
and capacity horizon $n^l$ for $a<l<b$. In particular, if
$k=3$ then $K=3j$. If $j=1$ then $K=k$.

There is a further restriction at $K=kj$. Suppose the capacity
stays at $B_0$ on $(a,b')$ and the calibration holds through
every fixed power below $b'$, where $b\le b'\le2$. The rank
may change after $b$. For every rank continuity point
$1+\gamma<p<b'$ with right endpoint $r$ of its rank plateau,
$$
                             b'\le a+1+p-r .                        \tag{3b}
$$
Here $|u|\le n^a$. The same conclusion holds with
$|u|\le n^{a+o(1)}$ by increasing $a$ slightly.

*Proof.* Fix $l$ strictly between $\max(a,p)$ and $b'$. Use a
capacity optimizer $z$ for $C(2n^l)$ normalized to mass $n$.
Apply [L-SUFFIX-DOMINATION](../research/lem-suffix-domination.md)
to $z,x$ with the preceding $T$ and routes of length at most
$\Delta$. The comparison with geometric factor
$1-(1-1/n)^T=1-o(1)$ gives a common mixture $x'$ of the $xM_g$
through $T\Delta$ such that
$$
          x'M_w b_{P_i'}\le 1/B_0+o(1)
                         \qquad (|w|\le n^l,\ 1\le i\le j).
$$
Indeed on the comparison side the word through $T\Delta$ followed
by $wu$ reads a single fibre. The sum over $i$ is
$M+o(1)=j/B_0+o(1)$ by the original calibration. Thus every
one of these inequalities is an equality up to $o(1)$.
In particular each $e_i$ belongs to $Qwu$ throughout $n^l$.
Routing into $P_i'$ bounds the atoms of $x'$ on a slightly
shorter window. [L-DIAMETER-PROTECTION](../research/lem-diameter-protection.md)
then gives separation of $e_i$ on $Qu$ through $\Omega(n^l)$.

Take a minimizing image $X=Qd$ through $n^p$. By
[L-STABLE-COUPLING](../research/lem-stable-coupling.md)
with the same $T$ and [T-RANK-LOSS](../research/thm-rank-loss.md),
there is a mixture $y$ of $(|X|/n)x'M_{gd}$, $|g|\le T\Delta$,
with
$$
                   \|y-\mathbf1_X\|_1\le n^{1+p-r+o(1)} .
$$
Its $P_i'$ readings through $n^l/2$ are uniformly
$R(p)/B_0+o(1)$, with positive integral limit by
[T-CAPACITY-QUANTIZATION](../research/thm-capacity-quantization.md).
All but $n^{1+p-r+o(1)}$ entries on $X$ are within
$1/\log(2n)$ of one. On each test avoiding those exceptions
the count on $X$ is bounded and consequently equals the same
integer for large $n$. If $a+1+p-r<l$, the length inequality of
[T-FORWARD-ERASURE](../research/thm-forward-erasure.md)
holds with selector $u$, point $e_i$ and this exceptional set.
The constant row $B_0/R(p)$ on $X$ would solve all the
equations in its inconsistent certificate. This contradiction
proves (3b) by increasing $l$ to $b'$. $\square$

For example, at a common plateau with $k=3$, take a calibrated
target from the final rank interval and choose a word attaining
the minimum number of outputs at an interior power. After
passing to a constant interval of this minimum, (3a) gives
$j=R_0/(3\alpha)$. The number is forced solely by the rank
and capacity. The bound (3b) controls the end of the *capacity*
plateau even if the first rank interval ends earlier.

#### 5. The two-output inequality through ratio eight

At common continuity points $1+\gamma<s<2$ consider
$K=R(s)/\alpha\le8$, $k=R(s)/B(s)$ and
$d=1+s-r$, where $r$ is the right endpoint of the rank interval
at $s$. We use the same notation with any terminal exponent
$q\le3$ satisfying $s<q-1$, replacing $\alpha$ by $A=R(q)$
when $q<3$ is a continuity point. Then
$$
 \begin{array}{ll}
        s+d\ge q-1       &\text{if }K\le 5,\\
        s+\tfrac32d\ge q-1 &\text{if }K\le 8 .
 \end{array}                                                       \tag{4}
$$

*Proof.* We have $K\ge k\ge3$. Indeed $B(s)\ge R(q)$ when $q>s+1$
by [L-FIBRE-CAPACITY](../research/lem-fibre-capacity.md), and
$B(s)\ge\alpha$ for $s<2$. In the proof of
[R-CAPACITY-WINDOWS](../research/cor-capacity-windows.md)
use (3) on a constant interval for the minimum number of hits
of a bounded calibrated target. This gives
$j\le1+\lfloor(K-k)/3\rfloor$, hence $j\le1$ for $K\le5$
and $j\le2$ for $K\le8$. The rest of that argument gives
$s+d\ge q-1$ in the first case, and $s+2d\ge q-1$
in the second. In particular $d>0$.

For clarity we give the extra argument in the second case,
following [T-RESIDUE-WINDOWS](../research/thm-residue-windows.md)
with the new bound on the number of outputs. Put $Q_0=q-1$
and suppose $s+3d/2<Q_0$. Choose
$$
 s+2d-Q_0<c<d/2,\qquad s+d-c<f<Q_0-d.
$$
Then $s+d+c<Q_0$ and $f>s$. The terminal rank is $A$
throughout $(s+1+d,q)$. Indeed at any continuity point $q'$
there with larger rank, divisibility gives $R(s)/R(q')\le4$.
The first case of (4) at $q'$ gives $s+d\ge q'-1$,
a contradiction. Hence $q-c$ lies inside the terminal interval.

Take a sufficiently small fixed $\eta>0$. Set
$H_0=\lfloor n^{Q_0-\eta}\rfloor$,
$H_1=\lfloor n^{Q_0-c-\eta}\rfloor$.
[T-LINEAR-DISCREPANCY](../research/thm-linear-discrepancy.md)
gives a mass-$n$ row $x$, a bounded target $F$ and centre
$m_0\to1/A$ with errors $o(1)$ through $H_0$ and $o(n^{-c})$
through $H_1$. Use a reference exponent strictly between
$s+1+d$ and $q-c$ and choose the price exponent $1-q+\epsilon$
with $\epsilon$ below $\eta$ and the slack to $q-c$.
Thin an image minimizing rank through $n^s$ so all inverse
tests of $F$ on it through $H_0/2$ read at most $K$ inputs.
For this image $X=Qd_0$, $|d_0|\le n^{s+o(1)}$, apply
[L-STABLE-COUPLING](../research/lem-stable-coupling.md)
to $x$ and divide by $\rho=n/|X|$. By
[T-RANK-LOSS](../research/thm-rank-loss.md) the resulting
row $y$ on $X$ has
$$
       D=\sum_{i\in X}\operatorname{dist}(y_i,\mathbb Z)
               \le\|y-\mathbf1_X\|_1\le n^{d+o(1)} .
$$
The row is a convex combination of $xM_z/\rho$ through
$n^{s+o(1)}$. The centre $m_0/\rho$ is within $O(n^{-c})$
of the positive integer $K$. Indeed the set of entries farther
than $n^{-c}$ from integers has size at most $Dn^c=o(n)$.
Use [L-SUFFIX-DOMINATION](../research/lem-suffix-domination.md)
with this indicator and $x$ for $n$ steps to miss these entries
on a test of $F$. The expectation of the number hit is $o(1)$.
At most $K$ other inputs are read, and $m_0/\rho\to K$.

By (3) a word $u$ of length at most $n^{s+o(1)}$ hits $F$
in at most two outputs. Indeed otherwise there is an open
constant interval of at least three unavoidable outputs
just above $s$ on a subsequence, forcing $K\ge k+6\ge9$.
If there is only one output, or if prepending some word
through $n^f$ removes one, apply
[T-OUTPUT-LIFETIMES](../research/thm-output-lifetimes.md)
at one output on the long window $H_0$. There are at most
$n^{d+o(1)}$ exceptional entries at tolerance $1/\log(2n)$,
and $f+d<Q_0-\eta$ after decreasing $\eta$ if necessary.
This is impossible. Thus both outputs persist, and
[L-DIAMETER-PROTECTION](../research/lem-diameter-protection.md)
gives protection on $Qu$ through $\Omega(n^f)$.
The required atom bound on $x$ follows by routing into $F$.

Use [T-BOUNDED-RESIDUES](../research/thm-bounded-residues.md)
with $P=u^{-1}F$, $v=t=u$. This set is proper by the rank
lower bound and the two outputs. Its readings on $y$ through
$H_1/2$ are within $O(n^{-c})$ of $K$, with counts on $X$
bounded by $K$. The two costs are at most $n^{s+d+o(1)}=o(H_1)$
and $n^{s+d-c+o(1)}=o(n^f)$ respectively. This contradicts that
theorem and proves (4). $\square$

#### 6. Consequences for the first rank drop

If $\gamma<1/10$, a positive cubic profile has
$$
                    R((1+\gamma)+)/\alpha\ge9 .                   \tag{5}
$$
If $\gamma<1/2$ this initial ratio is at least six.

*Proof.* Below two all rank ratios in units of $\alpha$ are
integers at least three and successive values divide the preceding
ones. An initial ratio at most five cannot decrease below exponent
two, so $d\le s-1$ there. The first inequality in (4) with
$q=3$, $s\downarrow1+\gamma$ requires $\gamma\ge1/2$.
If the ratio is six, seven or eight and stays constant up to
two, the second inequality gives $\gamma\ge2/5$.
Otherwise the next value is three or four. It persists to two
and its starting exponent $r_0$ satisfies $r_0\ge3/2$ by the
first inequality in (4). On the first interval the second gives
$$
                 1-\gamma\le\tfrac32(2+\gamma-r_0)
                                \le\tfrac32(1/2+\gamma).
$$
This requires $\gamma\ge1/10$. In particular the
[eight-to-four profile](../research/note-orbit-gap.md)
is excluded even when $r_0=3/2$ and $\gamma=0$. $\square$

For strongly connected sequences with
$\limsup\log_n\Delta<1/10$ we thus get $\alpha\le1/9$
whenever the limiting cubic ratio is positive. The final
summation (13) of
[T-DIAMETER-COEFFICIENTS](../research/thm-diameter-coefficients.md)
gives $\limsup\operatorname{rt}/n^3\le4/81$. For
$\limsup\log_n\Delta<1/2$ the same argument gives $5/72$.

### Computations

The argument is analytic and uses no enumeration.

### Failed routes and counterexamples

The estimate (1) uses the fact that one missing endpoint forces one
specified surviving endpoint. For a compulsory triple, deleting a
single point leaves two possibilities. A transition splitting mass
between them need not stay in $I_x$. The proof also needs the
coupling error times $\log n$ to be sublinear, which is why the
power interval in Section 3 lies above $1+\gamma$.

### Proposed integration

Keep the finite argument separate from the capacity application.
The natural entry points are
[T-OUTPUT-CAPACITY](../research/thm-output-capacity.md),
[R-CAPACITY-WINDOWS](../research/cor-capacity-windows.md),
[T-RESIDUE-WINDOWS](../research/thm-residue-windows.md) and
[the diameter bounds](../research/thm-diameter-coefficients.md).
The uniform subcubic target remains open in this draft.

## Slow implications and relative rank

Can a slow pair remain part of a small set which every word either
preserves injectively or collapses completely? How much of the
former-rank reduction can be made subcubic without a restriction on
the diameter, the alphabet or the local group?

See the [core map](../research/main-rv26.md), the
[pair-orbit map](../research/main-pair-orbits.md) and the
[subcubic map](../research/main-subcubic.md). Throughout the draft,
$Q$ is the state set of a complete strongly connected synchronizing
DFA, $n=|Q|\ge2$. All actions are on the right. All lengths count
original letters. Write $\mu(a,b)$ for the shortest length merging
$a,b$, with $\mu(a,a)=0$, and $N=\binom n2$. Every pair merges
within $N$ letters, by taking a shortest path in the unordered-pair
graph. Thus any prescribed nonempty $m$-set can be synchronized
within $(m-1)N$ letters.

### Derivations and tentative claims

**Main consequence.** Uniformly over simple automata in this class
whose smallest nonconstant word rank is at least three,
$\operatorname{rt}=o(n^3)$. Here simple means that the only right
congruences are equality and the universal relation. The proof
also applies inside a minimal nontrivial congruence. With the
relative rank defined in Section 4, a state-minimal cubic
obstruction must have relative rank two.

The starting point for the question was the
[former-rank-three preprint by Praveen Perera](https://www.alphaxiv.org/abs/2612.subcubic-reset-bound-synchronizing-automata)
and the [Rodaro–Venturi reduction](https://arxiv.org/abs/2612.02285).
The argument here uses a different elementary property of small
word images. Synchronizing two vertices of one of these images
forces a third. In a hypothetical cubic sequence a long-lived
triple with this property can be moved to give many disjoint pairs
forcing *each* state. Synchronizing a small random sample would
then synchronize the entire automaton. There is no need to bound
the number of directions. The conclusion here is qualitative and
does not give the explicit power saving stated by Perera at rank
three.

### Proof in progress

#### 1. A short route with one specified output

We recall precisely the consequences of
[R-QUADRATIC-PROTECTION](../research/cor-quadratic-protection.md)
and [T-PRESCRIBED-COORDINATE](../research/thm-prescribed-coordinate.md)
that will be used. For convenience the arguments below also give
an independent derivation from the pair bound and elementary
linear algebra.

Suppose along a sequence that
$\operatorname{rt}\ge\delta n^3$ for a fixed $\delta>0$.
After passing to a subsequence, for every fixed $k\ge1$ and
$\eta>0$, the following holds uniformly for all sufficiently
large $n$ on that subsequence. If
$$
 a,y\in Q,\qquad S,F\subseteq Q,\qquad |S|,|F|\le k,\qquad
             \mu(a,s)\ge\eta n^2\quad(s\in S),
$$
there is a word $g$ of length $o(n^2)$ such that
$$
                     ag=y,\qquad Sg\cap F=\varnothing .             \tag{1}
$$
The different members of $S$ may merge with one another.
In particular the destination $y$ may itself belong to $F$.

**A protected point.** Fix $P>2/\delta$ and take a word $u$
minimizing $|Qu|+P|u|/n^2$. Comparison with the empty word gives
$|u|\le n^3/P$, so $Z=Qu$ has size at least $\delta n$ by the
pair bound applied after $u$. With $H=\lfloor n^2/(2P)\rfloor$,
comparison with $uw$ and $wu$ for $|w|\le H$ gives respectively
$$
 |Zw|=|Z|,\qquad Qw\text{ meets every nonempty fibre of }u.         \tag{2}
$$
In particular some set of size at most $\lceil1/\delta\rceil$
meets every such image.

For each positive $j\le\lceil1/\delta\rceil$ take a subsequential
limit of the maximum, over $j$-sets, of the length of a shortest
word avoiding the set, divided by $n^2$ and truncated at one.
Avoidance means missing the entire set in the image of $Q$.
Take the first $j$ with positive limit. There is a fixed
$0<\beta<1/(2P)$ and a $j$-set $A$ hit through
$H'=\lfloor\beta n^2\rfloor$. Take $p\in A$ and choose $v$ of
length $o(n^2)$ avoiding $A\setminus\{p\}$, using the empty
word for $j=1$. Then $Qv\cap A=\{p\}$, so
$D=v^{-1}\{p\}$ meets every $Qw$ with $|w|\le H'-|v|$.

We detail the counting argument that gives separation at $p$.
For $T=\lfloor\beta n/8\rfloor$ take $T$ successive random
routes of length at most $n-1$. Begin with one unit at each point
of $Z$. At each step take a state carrying at least $\delta/2$
unused mass in the current expected row, put aside $\delta/2$
there, and route that state to a uniformly random point of $Q$.
Such a state exists because the remaining unused mass is at
least $\delta n/2$. Use the same random route on all mass.
The route laws are determined recursively by expectation, and
independent choices realize them. Thus with $W$ the full word
and $W_i$ its suffix after step $i$, for any set $U$
$$
             \mathbb E\,|Z W\cap U|
          \ \ge\ \frac{\delta}{2n}\sum_{i=1}^T
                                \mathbb E\,|Q W_i\cap U|.           \tag{3}
$$
Indeed the mass put aside at step $i$ starts its remaining
journey uniformly, and the image count on the left equals
transported mass by (2). This is the special case of
[L-SUFFIX-DOMINATION](../research/lem-suffix-domination.md)
needed here.

If $m$ pairwise disjoint sets of the form $w^{-1}D$,
$|w|\le H'/3$, lie in one fibre of a word of length at most
$H'/2$, take $U$ to be their union. The right side of (3)
is at least $\delta Tm/(2n)$, since $QW_i$ hits each one.
The left side is at most one by (2) after appending the fibre
word. Hence $m$ is bounded by a constant depending on
$\delta,\beta$.

If some $q\in Qv\setminus\{p\}$ could merge with $p$ by
$t$ of length $o(n^2)$ on a further subsequence, choose
$|s|,|r|\le n-1$ with $psv=q$ and $ptr\in D$. Put
$$
                 z=vsvtr,\qquad E=(vs)^{-1}D .
$$
The sets $D,E$ are disjoint, and both are sent into $D$ by $z$.
For any fixed $m$ the sets $D,E,z^{-1}E,\ldots,(z^{m-1})^{-1}E$
are pairwise disjoint, since visiting $E$ forces all subsequent
iterates into $D$. They lie in one fibre of $z^m v$, and all
prefix costs above are $o(n^2)$. This contradicts (3) for
large fixed $m$. Thus for some fixed $\sigma>0$
$$
           pb\notin(Qv\setminus\{p\})b
                          \qquad (|b|\le B=\lfloor\sigma n^2\rfloor).
                                                                    \tag{4}
$$

**Independent images of a companion.** Put $\ell=2n+|v|$.
A set is independent through $h$ when every word of length at
most $h$ is injective on it. For $\mu(a,c)>J$, $J\le B$, and
$i\ell\le J$, there are $i+1$ words of length at most $i\ell$
giving the same image of $a$ and distinct images of $c$,
together independent with that first image through $J-i\ell$.

Here is the argument of [T-PAIR-FANS](../research/thm-pair-fans.md).
Among pairs $(aw,cw)$ with $|w|\le i\ell$, maximize the number
of distinct second states in a set $S'$ at a single first state
$x$ with $\{x\}\cup S'$ independent through $J-i\ell$.
The maximum starts at one. If it failed to increase at the
next step, let $D'$ consist of the first states with second
state $p$ attainable by then. For every $|b|\le2n$,
$$
              \mathbf1_{S'} M_{bv} b_{\{p\}}
                         =e_x M_{bv} b_{D'} .                      \tag{5}
$$
Here $M_w$ denotes the deterministic transition matrix and
$b_C$ an indicator column. A hit on the left implies the hit
on the right. Conversely a missing $p$ could be adjoined to
$S'bv$ by (4), since $xbv$ would have $p$ as a possible second
state and no pair in budget is a loop. This contradicts maximality.
The rows $(\mathbf1_{S'}M_b,e_x M_b)$ through length $2n$ span
those at all lengths, since the first equality of consecutive
spans gives invariance under all letters in dimension $2n$.
So (5) applies to a reset to a preimage of $p$ under $v$.
Its sides are $|S'|$ and zero, since $p\notin D'$. This is
impossible, proving the growth claim.

**Avoiding $F$ on $S$.** For $S,F$ nonempty set
$J_0=\min(B,\lfloor\eta n^2/2\rfloor)$ and $m=4k^2$.
Suppose (1) fails through length
$$
               L=(2k^2+1)(n+m\ell)=o(n^2).
$$
We take $n$ large enough that $L<J_0$. Maintain a distribution
of prefixes taking $a$ to one common state. Split the expected
row transported from $\mathbf1_S$ into unused mass and portions
already spread. A spread portion of mass $b$ contributes at most
$bk/m$ to $F$ under any continuation in the remaining budget.
This assertion persists under any independent random extension.

Route the common state to $y$ in fewer than $n$ letters. By
the assumed failure the expected mass in $F$ is at least one.
Already spread portions account for at most $k^2/m=1/4$.
Hence some point $c\in F$ receives unused mass at least
$1/(2k)$. The pair $(y,c)$ has arisen from $(a,s)$ for some
$s\in S$ on an actual prefix in the distribution. Its merge
time exceeds $J_0$ minus the length bound spent so far.
Apply the independent-image assertion at that remaining horizon,
taking a uniform choice of $m$ extensions and setting aside
$1/(2k)$ at $c$ just before them. The first state is again
common, and the new portion is uniform on $m$ states staying
distinct under all continuations in budget. This gives the
required spread estimate. More than $2k^2$ steps would set
aside more than the initial mass, a contradiction. Empty $S$
or $F$ only requires a route. This proves (1).

#### 2. No bounded set can force a distant state to join it

Here is a consequence with two different length scales.
Suppose $\operatorname{rt}\ge\delta n^3$, $h\ge1$ is fixed,
$\varnothing\ne S\subseteq Q$, $|S|\le h$ and
$\mu(a,s)\ge\eta n^2$ for every $s\in S$, where $\eta>0$
is fixed. Uniformly over these choices some word $w$ satisfies
$$
            |w|=o(n^3),\qquad |Sw|=1,\qquad aw\notin Sw.            \tag{6}
$$
In particular a family of words witnessing the separation need
not be available on the quadratic time scale.

*Proof.* Suppose on a subsequence every word of length at most
$\epsilon n^3$ synchronizing $S$ also sends $a$ to its common
output, for a fixed $\epsilon>0$. Pass to the subsequence of
Section 1. For any fixed $t$ and each $y\in Q$ construct words
$g_{y,1},\ldots,g_{y,t}$ of length $o(n^2)$ with
$$
      ag_{y,i}=y,\qquad S_{y,i}=Sg_{y,i}\subseteq Q\setminus\{y\},
      \qquad S_{y,i}\cap S_{y,j}=\varnothing\quad(i\ne j).
$$
Indeed apply (1) with forbidden set consisting of $y$ and
the previously obtained sets at this $y$. Its size is at most
$1+ht$. The lengths are bounded uniformly for this fixed $t$.
Consequently for every $|b|\le\epsilon n^3/2$,
$$
     |S_{y,i}b|=1\quad\Longrightarrow\quad yb\in S_{y,i}b,           \tag{7}
$$
by applying the contrary assumption to $g_{y,i}b$.

Choose a random subset $A$ of states by including each with
probability $\rho$, independently, for a small fixed $\rho>0$.
Adjoin every $y$ for which no $S_{y,i}$ lies in $A$, obtaining
$A'$. The expected size satisfies
$$
          \mathbb E |A'|\le n\big(\rho+(1-\rho^h)^t\big).            \tag{8}
$$
Only independence among the disjoint sets at *one* $y$ is used.
Choose $\rho$, then $t$, to make the parenthesis smaller than
$\min(\delta,\epsilon/2)$. Take a realization at most this
large. It is nonempty, since the forcing sets are nonempty.
Synchronize $A'$ by $b$ with $|b|\le(|A'|-1)N$.
For every $y$ outside $A'$ some entire $S_{y,i}$ lies in $A'$.
By (7), $b$ synchronizes all of $Q$, contrary to
$\operatorname{rt}\ge\delta n^3$. This proves (6) by the
subsequence criterion. $\square$

The words $g_{y,i}$ prove separate implications. They are
never concatenated with one another. The single word $b$ is
used for all states. This distinction allows $t$ to be an
arbitrarily large fixed integer.

#### 3. Sets with only two possible image sizes

Call $L$ a set of the following type if $|L|\ge3$ and
$$
                    |Lw|\in\{1,|L|\}\quad\text{for every word }w.   \tag{9}
$$
On a sequence with $\operatorname{rt}\ge\delta n^3$, all such
sets can be synchronized within $o(n^2)$ letters uniformly,
even if $|L|$ grows.

*Proof.* If some such $L$ requires at least $\eta n^2$ letters,
all its pairs have merge time at least $\eta n^2$. Choose
three distinct points $a,b,c$ of $L$ and apply (6) with
$S=\{b,c\}$. The word merges $b,c$ while keeping $a$ separate,
contrary to (9). $\square$

Equivalently, if a triple has the property that every word
merging any two of its points merges all three, its common
merge time is subquadratic on a cubic sequence. The proof also
works with only the implication from merging $b,c$ to merging
$a$ with them, provided $a$ is far from both.

#### 4. Relative rank in a congruence class

A right congruence is an equivalence relation preserved by all
letters. Let $\theta$ be minimal among the congruences strictly
larger than equality, allowing the universal relation. Define
$$
   r_\theta=\min\{\,|Cw|: C\text{ is a }\theta\text{-class},
                                    \ w\in\Sigma^*,\ |Cw|\ge2\,\}.  \tag{10}
$$
This minimum exists by the empty word. It uses a single class
as input and is independent of the rank of the word on $Q$.

**Theorem.** Uniformly for the automata in the scope above
with such a $\theta$ and $r_\theta\ge3$,
$$
       0\le \operatorname{rt}(\mathcal A)
               -\operatorname{rt}(\mathcal A/\theta)=o(n^3).       \tag{11}
$$

*Proof.* If the difference were bounded below by a fixed
positive multiple of $n^3$, so would be the reset threshold.
Consider the family
$$
     \mathcal L=\{Cw:C\text{ is a }\theta\text{-class},
                                           \ |Cw|=r_\theta\}.
$$
Each member lies in one class. Under any word it either
collapses or remains a member of $\mathcal L$ by minimality
in (10). In particular (9) holds.

Join points of $Q$ that occur together in a member of
$\mathcal L$. The relation of belonging to the same connected
component is a congruence, since the ends of each edge remain
adjacent or become equal under any letter. It is contained
in $\theta$ and is larger than equality. Thus it equals
$\theta$. In particular, whenever a word $z$ is nonconstant
on some class, some $L\in\mathcal L$ has $|Lz|>1$, and
then $Lz\in\mathcal L$.

Start with $z$ empty. At each such step append a word merging
$Lz$, which by Section 3 takes $o(n^2)$ letters uniformly.
This strictly reduces $|Qz|$, since $Lz\subseteq Qz$.
In at most $n-1$ steps $z$ is constant on each class and
$|z|=o(n^3)$. Prepend a shortest reset word of the quotient.
The resulting word resets $\mathcal A$, contrary to the
assumption. The nonnegative sign in (11) follows by passing
a reset word to the quotient. $\square$

For a simple automaton $\theta$ is universal and (10) is the
ordinary former rank, the minimum rank of a nonconstant word.
The quotient has one state. This proves the main consequence.
For a proper $\theta$ no further assumption about local groups
or a residual ideal is needed. The quotient cost is included
only once.

#### 5. Which obstruction remains for the original problem?

We give the reduction so that a small quotient is not implicitly
assumed. Suppose the uniform subcubic assertion is false. By
[sink reduction](../research/def-reset-profile.md) it fails on
strongly connected automata. Fix $\delta>0$ sufficiently small.
For arbitrarily large $K>0$ there is a strongly connected
synchronizing automaton violating
$$
                     \operatorname{rt}\le\delta n^3+Kn^2 .         \tag{12}
$$
For each such $K$ take one with fewest states. Then $n\to\infty$
by the pair bound. Every proper quotient of smaller order
satisfies (12), since it remains strongly connected and
synchronizing.

Take any congruence strictly above equality, with $s<n$ classes
and minimum class size $b$. A quotient reset followed by a route
to a smallest class and then pair mergers gives
$$
        \operatorname{rt}
               \le\delta s^3+Ks^2+s-1+(b-1)N .                     \tag{13}
$$
This also works at $s=1$. For $b=1$ the right side is below
(12) for large $n$, since $\delta(n^3-(n-1)^3)>n$.
Otherwise $s\le n/2$. By violation of (12) we have
$$
                 (b-1)N>\tfrac78\delta n^3-n .
$$
In particular $b\ge\delta n$ for all large $n$, uniformly, and
$s\le1/\delta$. Two distinct minimal congruences above equality
would intersect in equality, giving an injection of $Q$ into
the product of two quotients of bounded order. This is impossible.

Thus there is a unique minimal congruence $\theta$ above
equality. Its quotient has bounded order, whence bounded reset
threshold by the pair bound. Equation (11) now implies
$r_\theta=2$ eventually. Moreover some image pair
$Cw$ of a class, $|Cw|=2$, has merge time $\Omega(n^2)$.
Otherwise the component argument of Section 4 applied to
these pairs would already finish. This identifies the remaining
case for (12), including the possibility of one class.

#### 6. One explicit estimate

The argument has a finite version. Let $0<e\le1/4$ and put
$$
    k_0=\lceil1/e\rceil,\qquad C=(100/e)^{16},\qquad
    R=(100/e)^{24},\qquad n\ge R^{\,2^{k_0+1}}.                   \tag{14}
$$
If $\operatorname{rt}\ge e n^3$ and
$\mu(a,b),\mu(a,c)\ge e n^2$, there is a word of length at most
$e n^3$ merging $b,c$ without merging them with $a$.
Consequently, for $r_\theta\ge3$ as in Section 4,
$$
       \operatorname{rt}(\mathcal A)
          -\operatorname{rt}(\mathcal A/\theta)
                            =O\big(n^3/\log\log n\big).             \tag{15}
$$
The constants are deliberately loose.

To prove the finite assertion use $P=4/e$ in (2). The image
$Z$ has size at least $en$. Choose a smallest fibre of $u$.
It is a set of size at most $k_0$ hit through
$\lfloor(e/16)n^2\rfloor$. Put $d_0=e/16$ and
$d_{i+1}=d_i^2/R$. Given a nonempty set $A$ hit through
$\lfloor d_i n^2\rfloor$, choose $p\in A$. If some word $v$
through $\lfloor d_{i+1}n^2\rfloor$ avoids $A\setminus\{p\}$,
stop. Otherwise replace $A$ by $A\setminus\{p\}$ and increment $i$.
We stop with $i<k_0$ because the empty set is always avoided.
Writing $d=d_i$, we have
$$
     n\le d^2 n^2/R,\qquad |v|\le d^2 n^2/R ,
$$
since $d_j\ge R^{1-2^{j+1}}$ and (14) holds.

Now $D=v^{-1}\{p\}$ is hit through
$\lfloor dn^2\rfloor-|v|$. Use (3) with $\delta=e$ and
$T=\lfloor dn/8\rfloor\ge dn/16$. If
$G=\lceil64/(ed)\rceil$ disjoint inverses of $D$ through
$dn^2/4$ lie in a single fibre through $dn^2/4$, the left
side of (3) is at most one while the right side is at least
$edG/32\ge2$. Put $B=\lfloor e d^2 n^2/4096\rfloor$.
The pumping argument of Section 1 applies, since
$$
      |v|+G(2|v|+2n+B)<dn^2/4 .
$$
Thus (4) holds through $B$, and
$C(2n+|v|)\le B<e n^2/2$.

Use
$$
     \rho=e/2,\qquad t=\lceil 4e^{-2}\log(4/e)\rceil,\qquad k=1+2t .
$$
Here logarithms are natural. In Section 1 the length
$L\le 15k^4(2n+|v|)<B$ since $15k^4<C$.
Therefore all the disjoint sets in Section 2 are available for
$S=\{b,c\}$. Now the expected fraction in (8) is at most
$e/2+\exp(-e^2 t/4)\le3e/4$. Synchronizing the augmented sample
costs at most $3en^3/8$. If every state joined it we would
contradict the reset lower bound. For a state which did not join,
prepend its successful route of length at most $L$. This proves
the finite assertion.

If $\operatorname{rt}<e n^3$ the difference in (15) is already
below $e n^3$. Otherwise every set (9) merges in fewer than
$e n^2$ letters, so Section 4 gives the same bound on the
difference. Finally (14) holds for $e=2/\log\log n$ for all
sufficiently large $n$, by taking logarithms twice. This proves
(15). The dependence on $k_0$ in (14) comes from the repeated
squaring of the protection scales.

### Computations

The arguments use only analytic estimates and finite linear
algebra. No numerical checks are required.

### Failed routes and counterexamples

A two-point image automatically has the two possible image
sizes, one and two. There is no third point forced by merging
the two. In (6) a one-point antecedent would force immediate
equality on the empty word. Thus the argument gives no way
to rule out the pair case by applying (9) to it. Even in the
simple case this distinction matters. No claim about the full
Černý bound follows.

### Proposed integration

The reusable pieces are a consequence of
[T-PRESCRIBED-COORDINATE](../research/thm-prescribed-coordinate.md)
for implications, the special case of triples, and the relative
rank theorem (11). The last part strengthens the reduction in
[the representation map](../research/main-rv26.md) at the
subcubic scale. Existing explicit estimates for fixed ranks and
specific groups have independent quantitative value.

## Overlapping congruence classes

Can a bounded quotient in a hypothetical cubic obstruction be
eliminated at constant cost? See the [quotient map](../research/main-quotients.md)
and the [representation map](../research/main-rv26.md). The starting
point is the bounded quotient in Section 5 of
[the relative rank argument](#slow-implications-and-relative-rank).

We work with strongly connected complete synchronizing DFAs.
Words act on the right. Write $\tau(\mathcal A)$ for the reset
threshold. A least nontrivial congruence is one that is contained
in every congruence larger than equality. The number of its
classes can be one.

### Derivations and tentative claims

Suppose there is a sequence with $\tau(\mathcal A)=\Omega(n^3)$
and a least nontrivial congruence of bounded index. Choose the
smallest fixed index $b$ admitting such a sequence, allowing the
implicit positive constant to change. If $b>1$, the length of a
shortest directed cycle visiting two classes must tend to infinity.
There is also a restriction on short words with partially coinciding
actions, given in Section 3 below.

### Proof in progress

#### 1. Tuples of short images

Let $\theta$ be a minimal nontrivial congruence of $\mathcal A$
on $Q$, with classes $\mathcal C$, $|\mathcal C|=b$.
For a letter $a$ write $Ea$ for the **class** containing the
image of $E$, when used as a class index. This convention also
applies to the empty word. Fix $L\ge b-1$.

Take a finite list of functions $p_i$ with domains $C_i\in\mathcal C$
and values in $\prod_{E\in\mathcal C}E$, of the form
$$
                 p_i(x)_E=x w_{i,E},\qquad |w_{i,E}|\le L .
$$
For each $E$ require a designated index $i(E)$ with $C_{i(E)}=E$
and $w_{i(E),E}$ empty. Thus $p_{i(E)}$ is injective. The other
functions can have arbitrary kernels. Put
$$
                  P_i=p_i(C_i),\qquad Y=\bigcup_i P_i .
$$
Overlaps in this union are literal equalities of tuples.

On $Y$ use all the letters
$$
        y\longmapsto p_i(y_E a),\qquad
          E\in\mathcal C,\quad a\in\Sigma\cup\{\varepsilon\},
          \quad C_i=Ea .                                             \tag{1}
$$
Call this automaton $\mathcal B$. If $d$ is the reset threshold
of $\mathcal A/\theta$, then
$$
      \tau(\mathcal A)\ \le\ d+b-1+(L+1)\tau(\mathcal B).             \tag{2}
$$
Moreover $\mathcal B$ is strongly connected and synchronizing.
Its least nontrivial congruence is the equivalence generated by
identifying all the points of each $P_i$.

*Proof.* From any tuple one can enter a designated copy by reading
its coordinate. From that copy one can follow an arbitrary original
path, using the designated copy of the current class at each step.
Any final copy can be chosen using an empty original letter.
This proves strong connectivity. Entering a designated copy and
then following a reset word gives synchronization.

Conversely, start on a designated copy of any class $C$. If a
current tuple is $p_j(x)$, an action (1) produces
$p_i(x w_{j,E}a)$. The index $j$ can always be taken to be the
last chosen index, even on intersections. It is common to all
trajectories. Thus each step expands to at most $L+1$ original
letters. After a reset of $\mathcal B$ the final tuple might
belong to a noninjective copy. Append the coordinate word of
that copy for any one class to get an actual reset of $C$.
Equivalently, the **first** coordinate word is empty if we start
in the designated copy of the class read by the first letter.
Choosing this starting class saves the final cost $L$. A reset
word has positive length since a designated copy has at least
two points. A quotient reset and a route of length at most $b-1$
reach this chosen class. This proves (2).

The equivalence generated by the $P_i$ is a congruence because
each letter sends all of $Y$ into one $P_i$. For any nontrivial
congruence on $Y$, two distinct equivalent tuples differ at some
coordinate $E$. Reading it into the designated copy identifies
two different points there. Pull the equivalence back separately
to each designated class in $Q$, leaving different classes
unrelated. This gives a nontrivial congruence contained in
$\theta$, by simulating each original letter from each designated
copy. It equals $\theta$. Hence every designated copy collapses,
and applying (1) with $a=\varepsilon$ shows the same for every
other copy. This proves leastness. $\square$

#### 2. A criterion in the product of just two classes

Fix two different classes $C,D$. For a class $X$ and words
$u,v$ taking it into $C,D$ respectively let
$$
             R_X(u,v)=\{(xu,xv):x\in X\}\subseteq C\times D .
$$
Suppose there is a chain of such sets with consecutive nonempty
intersections, starting with $R_C(\varepsilon,f)$ and ending
with $R_D(g,\varepsilon)$. Suppose all the words, including
$f,g$, have length at most $h$. Let $M$ be the size of the
**union** of these sets.

For every other class $E$ choose a route $h_E$ of length at most
$b-1$ from $C$ to $E$ in the quotient. Extend each pair $(c,d)$
in the chain to a tuple by adding coordinates $ch_E$. This
preserves all intersections. The corresponding functions are
of the form in Section 1, with additional words $u h_E$.
The two ends provide the designated copies for $C,D$. Add one
designated copy for each remaining class, using arbitrary shortest
quotient routes. The result has
$$
            |Y|\le M+n-|C|-|D|,\qquad L=h+b-1 .
$$
The chain is contained in a single equivalence class in $\mathcal B$,
so its least nontrivial congruence has at most $b-1$ classes.
In particular a closed walk of length $s$ visiting $C,D$ suffices
with $h\le s$ and $|Y|\le n-1$. Split the walk at a vertex $c$
in $C$ and a vertex $d$ in $D$ to get $cf=d,dg=c$. The two end
sets then intersect at $(c,d)$.

#### 3. A restriction on a smallest index

If a uniform subcubic bound fails, the minimal-order argument in
[Section 5](#slow-implications-and-relative-rank) provides a sequence with
$\tau=\Omega(n^3)$, $n\to\infty$, and a least nontrivial
congruence of bounded index. In a finite congruence lattice
uniqueness of the minimal nontrivial element implies leastness.
Minimize the fixed index $b$ over all such sequences, passing to
subsequences freely. Each class has size $\Omega(n)$ by resetting
the bounded quotient, routing into that class and using the pair
bound. The [relative rank theorem](#slow-implications-and-relative-rank)
also gives relative rank two eventually.

If $b>1$, for every fixed $h$ and $K$, eventually **no** two
classes admit the chain in Section 2 with $M\le Kn$ and word
lengths at most $h$. Otherwise on a subsequence the new automata
have order between $n/b$ and $(K+1)n$, still have a cubic lower
bound by (2), and have strictly smaller index, a contradiction.
This includes chains of any fixed number of sets. It proves the
claim about directed cycles, since any closed walk crossing a
class boundary contains a directed simple cycle crossing one.

For example, let $f:C\to D$, $g:D\to C$ be bounded-length
words, and let $u,v$ take the same class $X$ into $C$ in bounded
length. It is impossible to have both
$$
                 xu=xv,\qquad yu=yvfg\qquad(x,y\in X)
$$
on this sequence for large $n$. Indeed $R_X(u,vf)$ meets
both end sets of Section 2. More generally, these short
coincidences can be tested by any bounded chain.

Another consequence concerns a bounded-length word $w$ that
is constant on the quotient, ending in $C$, and that sends
$C$ through a different class on some prefix. All directed
cycles of the transformation $w$ lie in $C$ and have length
tending to infinity uniformly. In particular $w$ has $o(n)$
cycles. Such a word exists when $b>1$. Take a quotient reset
ending in $C$ followed by a quotient excursion from $C$ to
another class and back.

### Computations

The construction uses no computation.

### Failed routes and counterexamples

Strong connectivity by itself only gives a closed walk through
two classes in $O(n)$ letters. Taking $L$ of this order in (2)
can lose a full power of $n$. The growing girth conclusion alone
only gives a sublinear cycle count, outside the range of
[the few cycles bound](../research/thm-few-cycles.md).
The argument does not establish $b=1$.

### Proposed integration

Add the tuple construction to the
[quotient route](../research/main-quotients.md), with the
smallest-index consequence linked to the
[subcubic route](../research/main-subcubic.md).

## Kernels on marked tuples

Can the set of word ranks have gaps near its lower end in a
strongly connected synchronizing automaton with positive cubic
delay? Which partitions of a set of slow points can be realized
as kernels of short words?

Throughout, $Q$ is the state set of a complete strongly connected
synchronizing DFA, $n=|Q|$, words act on the right, and $\mu(x,y)$
denotes the least length merging $x,y$. We use the ordinary
unordered-pair bound $\binom n2$, hence a set of $k\ge1$ points
can be synchronized within $(k-1)\binom n2$ letters. An image is
the set of outputs of a word on the given domain. A set is
independent through $H$ if every word of length at most $H$ is
injective on it. All logarithms without subscripts are natural.

### Derivations and tentative claims

There is an absolute constant $C$ with the following property.
Suppose that
$$
 0<\delta\le 1/4,\qquad
 n\ge \exp(\exp(C/\delta)),\qquad
 \operatorname{rt}\ge\delta n^3,\qquad e=\exp(-C/\delta).
$$
Then the following statements hold.

* **Word ranks.** Every integer from $1$ through $\lfloor n^e\rfloor$
  is a word rank. In particular, uniformly over automata in the
  stated class missing some rank $k$ with $2\le k\le n^{o(1)}$,
  the reset threshold is $o(n^3)$. If $a\in(0,1)$ is fixed and
  $2\le k\le\exp((\log n)^a)$, the bound is
  $O_a(n^3/\log\log n)$. These results include former rank two.
* **Kernels on a marked set.** For $r\le n^e$ and $r$ points
  satisfying $\mu(x_i,x_j)\ge n^{2-e}$ for $i\ne j$, every
  partition of $[r]$ is realized on the points by a word of
  length at most $n^{3-e}$. It is also realized by a word of
  global rank equal to the number of blocks, without the length
  assertion in this second conclusion.
* **One pair at a time.** A single suffix, independent of the
  tuple and of the specified pair, suffices to merge just that
  pair on the tuple, or to keep the tuple injective. Only a
  prefix of length at most $n^{2-e}$ needs to vary. Every word
  obtained this way ends in the same return to an independent
  image. The precise parameters are in Sections 1 and 5.

The initial case of interest was a missing rank three.
The proof uses families of tuples which stay
distinct under every common continuation in a length budget.
Moving two coordinates of a large slice then preserves every
completion. This avoids a factor exponential in $r$ in a count
of ordinary tuples.

### Proof in progress

#### 1. Two prices and a protected point

We give the scale choices so the dependence on $\delta$ can be
tracked. Write $k_0=\lceil1/\delta\rceil$ and set
$$
    h_i=1024^{\,i-k_0}/2048\qquad(0\le i\le k_0).
$$
It suffices throughout to assume $n^{h_0}$ dominates every
fixed power needed below of $\log(2n)$ and $1/\delta$.
For example all the asymptotic estimates hold uniformly when
$n\ge\exp(\exp(C/\delta))$ and $C$ is sufficiently large, since
$h_0\ge\exp(-C_0/\delta)$ for an absolute $C_0$. We can take
$C$ larger again to have $2e\le h_0$. Equivalently, all errors
called $o(1)$ below tend to zero uniformly for $\delta$ and $n$
in the range $h_0\log n\ge\sqrt{\log n}$ as $n\to\infty$.

For any $P\ge 4/\delta$ take a word $u$ minimizing
$|Qu|+P|u|/n^2$. Then
$$
 |u|\le n^3/P,\qquad |Qu|\ge\delta n,\qquad
 \mathbf1_{Qu} M_b b_F\le |F|+P |b|/n^2                       \tag{1}
$$
for every word $b$ and set $F$. Here $M_b$ is a transition
matrix and $b_F$ an indicator column. The first assertion
follows from the empty word, the second by finishing a reset
using the pair bound. For the third, comparison with $ub$
bounds the total multiplicity in excess of one on the occupied
outputs. Comparison with $bu$ also bounds the number of
nonempty fibres of $u$ missed by $Qb$ by $P|b|/n^2$.

Use $P=4/\delta$ first and put $Z=Qu$,
$H=\lfloor\delta n^2/8\rfloor$. Thus $Z$ is independent
through $H$ and some set of size at most $k_0$, a smallest
fibre of $u$, meets every image through $H$.

**Choosing the scales.** There is a choice $\theta=h_i$,
$0\le i<k_0$, a word $v$ and $p\in Qv$ such that
$$
 \begin{split}
       \ell=2n+|v|&\le n^{2-100\theta},\\
       pw&\notin (Qv\setminus\{p\})w
                        \quad (|w|\le B=\lfloor n^{2-3\theta}\rfloor).
 \end{split}                                                     \tag{2}
$$
Here and below an inequality on integer lengths with a real
upper bound uses its floor.

Use the proof of [protection](#slow-implications-and-relative-rank) with
$d_i=n^{-h_i}$. Start with the fibre just found, which is
hit through $d_0 n^2$ since $d_0\le\delta/16$. At step $i$
there is a set $A$ hit through $d_i n^2$. Choose $p\in A$.
If some $v$ of length at most $d_{i+1} n^2$ avoids
$A\setminus\{p\}$, stop. Otherwise replace $A$ by
$A\setminus\{p\}$ and continue. This stops with $i<k_0$
since the empty set is avoided. Put $d=d_i$. We have
$|v|\le d^{1024}n^2$ and $v^{-1}\{p\}$ is hit through
$\lfloor dn^2\rfloor-|v|$.

For clarity, the numerical conditions for the disjoint-set
argument in [Section 6 of the implication proof](#slow-implications-and-relative-rank)
are as follows. With $T=\lfloor dn/8\rfloor\ge dn/16$, at most
$32/(\delta d)$ disjoint inverses of $v^{-1}\{p\}$ through
$dn^2/4$ can lie in one fibre through $dn^2/4$. In fact, in
(3) of that proof every suffix hits all the disjoint sets and
$Z$ contributes at most one point to their union. With
$G=\lceil64/(\delta d)\rceil$ we have
$$
       |v|+G(2|v|+2n+B)<dn^2/4,
$$
because $B\le d^3n^2$, $d/\delta=o(1)$ and
$h_i\le1/2048$. A merger with $p$ within $B$ therefore
produces $G$ such disjoint sets by the pumping argument of
that proof. This proves (2).

Use the price a second time with $P_*=n^{8\theta}$, and write
$u_*$ for the resulting word and $Z_*=Qu_*$. Put
$$
  J_*=\lfloor n^{2-8\theta}/2\rfloor,\qquad
  L=\lfloor n^{2-11\theta}\rfloor,\qquad
  m=\lfloor n^{64\theta}\rfloor .
$$
Then $|u_*|\le n^{3-8\theta}$, $|Z_*|\ge\delta n$, and
$Z_*$ is independent through $J_*$. A tuple in the next
sections is allowed to have $2\le r\le n^\theta$ and
$\mu(x_i,x_j)>J_*$ for all $i\ne j$. This includes all
ordered distinct tuples in $Z_*$ of these sizes.

#### 2. A common intermediate image

We need a word $d'$ with $|d'|\le L/4$, and $Y=Qd'$ such that
for every $b$ of length at most $H/2$ and every $y\in Q$,
$$
                   |Y\cap b^{-1}\{y\}|\le n^{13\theta}.            \tag{3}
$$
Apply [T-UNIVERSAL-RECORDS](../research/thm-universal-records.md)
to $x=n\mathbf1_Z/|Z|$ with all singleton targets and bound
$M=1/\delta$ through $H$. Use $D=\lceil\log_2(n+1)\rceil$
and $T=\lfloor L/(4nD)\rfloor$. Its bound (AA3) gives
$4MnD/T=O(\delta^{-1} n^{11\theta}\log^2(2n))\le n^{13\theta}$.
Also $Zd'$ has $|Z|$ points and is independent through
$H-|d'|$.

**Moving a pair.** If a pair has merge time greater than
$J_*/2$, use [T-PAIR-FANS](../research/thm-pair-fans.md)
with horizon $\lfloor J_*/2\rfloor\le B$ and $i=m-1$.
The proof is recalled in
[Section 1 of the implication argument](#slow-implications-and-relative-rank).
There are $m$ words through $m\ell=o(L)$ giving one
common first image and $m$ distinct second images, together
independent through $\lfloor J_*/2\rfloor-m\ell$.
For each $z\in Z$ append a common route taking the first
image to $z$, then $d'$. This gives $|Z|m$ words of length
at most $L$ ending in $d'$. Their ordered pair images remain
**pairwise distinct under every common continuation of length
at most $J_*/4$**. For different $z$ this follows from
independence of $Zd'$, and at fixed $z$ from independence
of the second images before the route. The extra cost
$n+|d'|+J_*/4$ fits the latter horizon. For one specified
coordinate alone there are $|Z|$ such choices by routing
directly to each $z$ and appending $d'$.

#### 3. Counting tuples that remain distinct

For the given starting tuple let
$N=\lceil 2r\log(2n)\rceil$. For $1\le s\le N+1$ choose
a largest family $\mathcal F_s$ of ordered tuples satisfying

1. each tuple belongs to $Y^r$ and is attained by a word of
   length at most $sL$ on the starting tuple,
2. applying any one word of length at most
   $h_s=\lfloor J_*/4\rfloor-sL$ to all the tuples gives
   distinct ordered tuples.

The second condition compares *different tuples*. Within each
tuple the entries are automatically distinct since
$(N+1)L=o(J_*)$. Each family can contain at least one tuple,
using $d'$, and has size at most $n^r$. Thus some $1\le s\le N$
has $|\mathcal F_{s+1}|\le 2|\mathcal F_s|$, since $2^N>n^r$.

Fix two coordinates and prescribed values $x,y$ there.
Suppose $M>0$ tuples in $\mathcal F_s$ have those values.
Their pair has remaining merge time greater than $J_*/2$.
For each of the $|Z|m$ moves of Section 2, append it to
all $M$ witnesses. For a single move all $M$ resulting
tuples remain distinct through $h_{s+1}$ by condition 2,
since $L+h_{s+1}=h_s$. Across different moves the two
chosen coordinates keep the lists disjoint through that
same horizon. All resulting tuples belong to $Y^r$.
Maximal cardinality now gives
$$
          M |Z|m\le|\mathcal F_{s+1}|\le 2|\mathcal F_s|.           \tag{4}
$$
For a single coordinate the same proof replaces $|Z|m$
by $|Z|$. Thus for a uniform tuple $W$ in $\mathcal F_s$,
$$
 \Pr(W_i=x)\le 2/|Z|,\qquad
 \Pr(W_i=x,W_j=y)\le 2/(|Z|m)\quad(i\ne j).                       \tag{5}
$$
The same law works for every choice of coordinates and values.
Choose one witnessing word for each tuple to realize the law.

#### 4. A last random move

The next step estimates the number of entries which reach
small output sets even after an arbitrary long word. It can
exceed the remaining independence horizon in Section 3.

Use [L-SUFFIX-DOMINATION](../research/lem-suffix-domination.md)
with first row $n\mathbf1_Z/|Z|$ and second row equal to the
average of the $r$ marginal laws of $W$. Take
$T=\lfloor n^{1-\theta}\rfloor$. Append its random suffix
$g$, independently of $W$, and put $V_i=W_i g$. Both $g$
and the comparison word $a$ have length at most
$Tn\le H/2$. For every word $f$ and every $U\subseteq Q$,
the comparison and (1) give
$$
 \begin{aligned}
 \sum_{i=1}^r\Pr(V_i f\in U)
 &\le \frac{2rn}{T|Z|}\mathbb E\,\mathbf1_Z M_{a f}b_U\\
 &\le \frac{2rn}{T|Z|}
                \left(|U|+\frac{4(|f|+Tn)}{\delta n^2}\right).
 \end{aligned}                                                     \tag{6}
$$
For fixed $g$ the two-value probability in (5) increases by
at most $n^{26\theta}$ by (3). Thus the probability of any
two entries coinciding is at most
$\binom r2 n\, 2n^{26\theta}/(|Z|m)=o(1)$.

Condition on all entries being distinct. This costs a factor
at most two. Denote the resulting tuple again by $V$, and the
whole prefix realizing it by $w$. All these prefixes have
length at most $2n^{2-\theta}$. With room in the exponents,
(5) and (6) imply simultaneously
$$
 \begin{aligned}
  \Pr(V_i=y,V_j=z)&\le n^{-1-36\theta}\qquad(i\ne j),\\
  \sum_{i=1}^r\Pr(V_i f\in U)
    &\le n^{3\theta}
        \left(\frac{1+|U|}{n}+\frac{|f|}{n^3}\right)
                  \qquad(f\in\Sigma^*,\ U\subseteq Q).
 \end{aligned}                                                     \tag{7}
$$
In particular every single point probability is at most
$2n^{-1+3\theta}$. The randomization depends on the tuple,
but it is fixed before choosing $f,U$. The discarding step
is important, as the original pair separation need not be
as long as $Tn$.

#### 5. A common sample for the whole automaton

Choose a subset $S$ of $Q$ by independent inclusion with
probability $\rho=n^{-6\theta}$. Let $J\subseteq[r]$ have
size $t=1$ or $2$, and let $M=[r]\setminus J$ be nonempty.
For a realized sample put
$$
 E=\{V_j\in S\ (j\in J)\},\qquad
 p_{i,y}=\Pr_w(V_i=y),\qquad
 U_{i,y}(S)=\Pr_w(V_i=y,\ E)\quad (i\in M).
$$
In these definitions only the word law is averaged. All tuple
entries are distinct, so $\mathbb E_S U_{i,y}=\rho^t p_{i,y}$.

For the variance take two independent copies of the word law.
The inclusion events have zero covariance when their sets of
$J$-entries are disjoint, and the covariance is at most one.
Equation (7) gives
$$
 \begin{split}
    \operatorname{Var}_S U_{i,y}
      &\le\sum_{j,k\in J}\sum_{z\in Q}
                \Pr(V_i=y,V_j=z)\Pr(V_i=y,V_k=z)\\
      &\le t^2 n^{-1-36\theta}p_{i,y}.
 \end{split}
$$
Consequently by Cauchy–Schwarz,
$$
 \mathbb E_S\sum_{y\in Q}|U_{i,y}(S)-\rho^t p_{i,y}|
                         \le t n^{-18\theta}.                      \tag{8}
$$
Choose the laws for all tuples in advance. Changing the
inclusion of one $z\in Q$ changes the sum in (8) by at most
$\sum_{j\in J}\Pr(V_j=z)\le 4n^{-1+3\theta}$.
By the bounded differences inequality the probability that
it exceeds $n^{-15\theta}$ is at most
$\exp(-c n^{1-36\theta})$ for an absolute $c>0$.
There are at most $\exp(O(n^\theta\log n))$ ordered tuples
and choices of $J,i$ in total. A union bound and
$\Pr(|S|>2n\rho)\le1/2$ give one sample with
$$
 |S|\le 2n\rho,\qquad
 \sum_{y\in Q}|U_{i,y}(S)-\rho^t p_{i,y}|\le n^{-15\theta}           \tag{9}
$$
for all choices. Summing over $y$ gives
$\Pr_w(E)\ge\rho^t-n^{-15\theta}$, which is positive. There
are admissible triples in $Z_*$, so $S$ is nonempty.

Use any word $b$ synchronizing $S$ through $n^{3-6\theta}$
letters, which exists by the pair bound. Put $f=bu_*$.
This is the common suffix for all tuples. Write $U$ for the
singleton $Sf$ together with all outputs having at least
$n^{6\theta}$ preimages in $Q$ under $f$. Since
$|U|\le1+n^{1-6\theta}$ and $|f|\le2n^{3-6\theta}$, (7)
gives
$$
                    \sum_i \Pr_w(V_i f\in U)=O(n^{-3\theta}).
$$
Hence (9) gives
$$
     \sum_{i\in M}\Pr_w(E,\ V_i f\in U)
           \le O(\rho^t n^{-3\theta}) +r n^{-15\theta}
           =o(\rho^t).                                             \tag{10}
$$
Outside $f^{-1}U$, at most $n^{1+6\theta}$ ordered pairs
have the same output under $f$. By (7) the probability of
such a collision among retained entries, even without the
event $E$, is at most
$\binom r2 n^{1+6\theta}n^{-1-36\theta}=o(\rho^t)$.

There is therefore a realization with $E$ and no failures.
The word $wf$ merges the designated pair when $t=2$,
or keeps the tuple injective when $t=1$. Every other entry
stays separate from the designated output and from the
others. When $t=r=2$ we can use the same sample. To see
$\Pr_w(E)>0$ in this case, include the scalar
$|\Pr_w(E)-\rho^2|$ for these tuples among the bounded
differences tests. Its expectation is at most
$4n^{-1/2+3\theta/2}$ by the same covariance calculation
without $i,y$, since $\sum_z\Pr(V_j=z)\Pr(V_k=z)\le
2n^{-1+3\theta}$. The same change bounds and union bound apply.
Thus the common suffix works in that case as well. All points
of $Q$ end in $Z_*$.

#### 6. Iteration and rank descent

**Kernels in subcubic length.** Start with the prescribed
tuple. For each desired block, combine its representatives
two at a time, retaining all the other current outputs.
After the first step the outputs lie in $Z_*$, so Section 5
can be repeated. For a discrete partition we may take one
injective step to return the tuple to $Z_*$. At most $r$
steps are needed, for a total length at most
$$
          r(2n^{2-\theta}+2n^{3-6\theta})
                \le n^{3-4\theta}\le n^{3-e}.
$$
The marked tuples in the statement meet the separation and
size requirements of Section 1, and $2n^{2-\theta}\le n^{2-e}$.
The assertion for one marked point is immediate.

**Existence of global ranks.** Fix $2\le k\le n^e$ and start
with $Z_*$ as the current image. It has at least $k$ elements.
As long as the current image has more than $k$ elements,
keep $k$ of them marked and select one further point. Use
the specified-pair construction on this $(k+1)$-tuple, merging
the extra point with the first marked point and preserving
the other marks. This is permitted since $k+1\le n^\theta$
and the current image is in $Z_*$. The whole rank drops
strictly, stays at least $k$, and every output is again
in $Z_*$. Finite descent gives the exact rank. Rank one is
available by synchronization.

To realize a prescribed marked partition by a word of its
exact global rank $k$, start the descent instead just after
the subcubic construction of that partition, using its $k$
outputs as marks. At $k=1$ use a reset. More generally this
descent on $Z_*$ works on any initial subset of $Z_*$ of
size at least $k$. Thus for any $A\subseteq Q$ with
$|Au_*|\ge k$ a word of rank $k$ on $A$ exists. In particular
this applies to each class of a bounded-index congruence for
fixed $\delta$ and large $n$. Reset the quotient, route to
the class in bounded length, then apply $u_*$. The resulting
rank is at least $\delta n$ by the pair bound and the lower
bound on the reset threshold.

**Rates.** For any fixed $\delta$ the interval of guaranteed
ranks reaches a fixed positive power of $n$. This proves
the subcubic assertion for a missing rank $k=n^{o(1)}$.
For $k\le\exp((\log n)^a)$ take
$\delta=2C/((1-a)\log\log n)$ when $n$ is sufficiently
large. Then $e=(\log n)^{-(1-a)/2}$ and
$n^e=\exp((\log n)^{(1+a)/2})\ge k$. The size requirement
also holds, giving the claimed explicit rate. $\square$

### Computations

The proof is analytic. The powers used in the sampling
argument have slack. The two key comparisons are
$r n^{-15\theta}=o(\rho^2)$ for the retained marginals and
$r^2 n^{-30\theta}=o(\rho^2)$ for collisions on light
fibres.

### Failed routes and counterexamples

Using all reachable tuples for (4) gives a loss exponential
in the number of unmarked coordinates, because a move can
identify many completions. Condition 2 in Section 3 removes
this loss. The horizon must decrease as the prefix grows.

Marginal estimates alone do not bound collisions. A pair
could be supported on a fixed matching which the last word
collapses completely. Both the covariance estimate and the
light-fibre argument use the joint bound.

The global descent can require linearly many uses of $f$.
Its length estimate alone gives no subcubic upper bound to
reach constant rank. A common suffix does not give a common
prefix for different tuples, and there is no justification
for counting the cost of that suffix only once in the
descent. The unrestricted subcubic target remains open here.

### Proposed integration

Separate the packing inequality (4), the joint law (7)
and the sampling argument (8). The first two belong with
the [pair orbits](../research/main-pair-orbits.md) and
[selectors](../research/main-selectors.md). The application
places a restriction on the rank spectrum in
[simple cores](../research/main-rv26.md) and in the general
[subcubic problem](../research/main-subcubic.md).

## Full local transformation monoids

What does a positive cubic reset delay force inside the transition
monoid, beyond a list of possible ranks?

Use right actions and allow arbitrary finite alphabets. Write
$M=\{M_w:w\in\Sigma^*\}$ for the transformation monoid of a complete
synchronizing DFA with $n$ states $Q$. A subsemigroup need not
contain the identity of $M$. If $e^2=e\in M$, the local monoid
$eMe$ has identity $e$. Write $\mathcal T_k$ for the monoid of
**all** maps of a $k$-element set into itself.

### Derivations and tentative claims

**Theorem.** There is an absolute $C>0$ such that for
$$
     0<\delta\le 1/4,\qquad n\ge \exp(\exp(C/\delta)),\qquad
     \operatorname{rt}\ge\delta n^3,\qquad
     c=\exp(-C/\delta),\qquad k=\lfloor n^c\rfloor
$$
there is an idempotent $e\in M$ of rank $k$ with
$$
                           eMe\cong\mathcal T_k .                    \tag{1}
$$
For $S=Qe$, **each** map $S\to S$ is the restriction of a word of
length at most $n^{3-c}$. This length refers just to the restriction.
There is no such estimate here for the idempotent in (1).
Strong connectivity is unnecessary.

Consequently for any fixed finite semigroup $D$, all synchronizing
automata whose transition monoids do not contain an isomorphic copy
of $D$ as a subsemigroup have
$$
                  \operatorname{rt}=O_D(n^3/\log\log n).
$$
For example it suffices that all subgroups of $M$ are solvable.
It also suffices to exclude a copy of $\mathcal T_b$ as a local
monoid for any fixed $b$. A condition only on the permutations of
the entire state set would not exclude local groups.

The main input is the [marked kernel construction](#kernels-on-marked-tuples).
We use it twice. First align any two lists of marked points, taking
them to the same ordered list by separate words. Next use a balanced
binary tree to give a *single* destination list for all starting
lists. The logarithm of the number of lists is affordable even
though the number of lists itself is very large.

### Proof in progress

#### 1. A finite statement about marked points

Let $S_0\subseteq Q$ and $k\ge2$ with $|S_0|\ge 2k$. Assume the
following properties with length budget $L$.

* On any at most $2k$ distinct points of $S_0$, every partition can
  be realized as the kernel of a word of length at most $L$ taking
  $Q$ into $S_0$. This includes the discrete partition.
* Given an ordered list of $k$ distinct points of $S_0$ and any
  $k$-element forbidden set, some word of length at most $L$ takes
  that list to distinct points of $S_0$ outside the forbidden set.

Write $\mathcal V$ for the ordered lists of $k$ distinct elements
of $S_0$. Given $A,B\in\mathcal V$, choose $u$ as in the second
property taking $A$ off the entries of $B$. By the first property
some $v$ maps the $2k$ points of $Au,B$ according to the partition
pairing their respective $i$th entries for $1\le i\le k$.
Consequently
$$
                       Auv=Bv\ \in\mathcal V .
$$
Thus any two lists have a common successor by words of length at
most $2L$ each, sending all of $Q$ into $S_0$.

Pair up the lists, replacing each pair by a common successor and
carrying any unpaired list through unchanged. After at most
$d=\lceil\log_2|\mathcal V|\rceil\le\lceil k\log_2 n\rceil$ rounds
there is just one list $B_*=(s_1,\ldots,s_k)$. Following one's
path through the rounds gives, for each $A\in\mathcal V$, a word
of length at most $2Ld$ taking $A$ to $B_*$, in the specified
order. In particular the length cost is a maximum over paths.
Words from different branches are never concatenated.

Put $S=\{s_1,\ldots,s_k\}$. Every map from a nonempty set
$X\subseteq S_0$ of at most $2k$ points into $S$ can be realized
with length at most $(2d+1)L$. First implement its kernel by the
first property. The outputs are distinct for different nonempty
fibres. Place the output belonging to the fibre of $s_i$ in slot
$i$ of a new list. Fill the remaining slots arbitrarily with
distinct unused points of $S_0$. Route the list to $B_*$. The
result maps the whole of $Q$ into $S_0$.

**An idempotent with prescribed image.** Start with a word taking
$Q$ into $S_0$ which fixes $S$ pointwise. While the current image
contains points outside $S$, apply the preceding construction to
$S$ and up to $k$ such additional points, fixing $S$ and sending
all the additional points to $s_1$. Each step reduces the number
of points outside $S$ by at least the number selected. The
terminal word induces a map $e$ with image $S$ which fixes $S$.
Hence $e^2=e$.

The restriction $eMe\to\mathcal T(S)$ is a homomorphism, is
surjective by the short realizations, and is injective since
$q(eme)=(qe)(eme)$ for every $q$. This proves the finite statement.
In particular, inside $eMe$ choose a retraction $e_b$ of $S$ onto
any $b$-subset. It satisfies $e_be=ee_b=e_b$ and
$e_b M e_b=e_b(eMe)e_b\cong\mathcal T_b$ for every $1\le b\le k$.

#### 2. Supplying both hypotheses

First assume strong connectivity. In the notation of
[the rank proof](#kernels-on-marked-tuples) take $S_0=Z_*$ and
use its exponent $\theta$. For $2k\le n^\theta$ the first
property holds with $L=n^{3-4\theta}$ by Sections 5 and 6 there.
For the discrete partition use the injective return. A single
point can be augmented by one unused point for this step.

For the second property use (7) in Section 4 of the rank proof
with no designated coordinate. Append just $u_*$, with no
sampled merger. Given a forbidden set $A$ of at most $k$ points,
the probability that any coordinate hits $A$ after $u_*$ is at
most
$$
       n^{3\theta}\left(\frac{1+k}{n}
                              +n^{-8\theta}\right)=o(1).
$$
Enlarge $A$ for this estimate by all outputs of
$u_*$ with at least $n^{6\theta}$ preimages. There are at most
$n^{1-6\theta}$ of these, so the bound is still $o(1)$.
Outside their preimages there are at most $n^{1+6\theta}$
ordered pairs collapsed by $u_*$. By (7) the probability that
any two coordinates are such a pair is at most
$\binom k2 n^{-30\theta}=o(1)$. A successful word exists and
has length at most $2n^{2-\theta}+n^{3-8\theta}\le L$.

Take $c$ sufficiently small in comparison with the uniform
lower bound on $\theta$ there, for example $2c\le h_0$ with
$h_0$ as in that proof. Then $2k\le n^\theta$ and
$(2\lceil k\log_2 n\rceil+1)n^{3-4\theta}\le n^{3-c}$
for sufficiently large $C$. This proves (1) and the short
restriction assertion in the strongly connected case.

#### 3. Passing to the whole automaton

Let $Q'$ be the unique sink strongly connected component and
write $n'=|Q'|$. By [sink reduction](../research/thm-packing.md)
there is a word $h$ of length at most $n(n-1)$ taking $Q$
into $Q'$. The restriction to $Q'$ has reset threshold at
least $\delta n^3-n(n-1)\ge(\delta/2)n^3$. In particular
$n'\ge\delta n$ by the pair bound and the restriction has
reset threshold at least $(\delta/2)(n')^3$. Use Section 2
with parameter $\delta/2$ and $n'$ states. Increasing the
absolute $C$ ensures $2k\le(n')^\theta$ and the same required
length estimate, since $n'\ge\delta n$ and
$\theta\ge\exp(-C_1/\delta)$ for an absolute $C_1$.

The realizations on $S\subseteq S_0\subseteq Q'$ are already
valid on the whole automaton as restrictions. An extra check
is needed to realize a global idempotent. An arbitrary entrance
word can identify two points of $S$. Apply (7) of the rank
proof on $Q'$ to the tuple listing $S$, and use $f=h u_*$
as the last word. Here
$$
        |h|\le n^2\le\delta^{-2}(n')^2,\qquad
        |f|\le 2(n')^{3-8\theta}.
$$
The heavy-output and light-pair estimates in Section 2 apply
unchanged with $n'$ and with preimages counted on $Q'$.
They give a prefix $w$ for which $w h u_*$ is injective on
$S$. The whole of $Q$ is now in $S_0$. Use the routing to
$B_*$ to restore the points of $S$ in their original order,
then perform the rank descent of Section 1. This proves (1)
on $Q$. $\square$

#### 4. Excluding fixed finite semigroups

Every finite semigroup $D$ embeds in $\mathcal T_{|D|+1}$.
Adjoin a fresh identity and represent $d\in D$ by right
multiplication by $d$. Evaluation at the new identity shows
faithfulness. Thus (1) supplies a copy for $k\ge |D|+1$.
For the explicit rate put $\delta=2C/\log\log n$ for large
$n$. The size assumption is then met and
$k=\lfloor\exp(\sqrt{\log n})\rfloor$ tends to infinity.
Failure to contain $D$ implies $\operatorname{rt}<\delta n^3$.
The same argument works for a missing local monoid
$\mathcal T_b$ by the last part of Section 1. The group of
units in $\mathcal T_5$ is the nonsolvable group of all
permutations on five letters, proving the solvable-subgroups
case.

More generally any class closed under taking subsemigroups
and omitting some finite semigroup satisfies this subcubic
bound for its transition monoids. If a family of synchronizing
automata had a positive limiting cubic ratio, its transition
monoids would eventually contain a copy of **every fixed**
finite semigroup.

### Computations

No enumeration is used. The only count in the routing
argument is $|\mathcal V|\le n^k$.

### Failed routes and counterexamples

The tree combining pairs of lists only chooses a common
destination. The path to that destination can depend on the
starting list. Applying the same word along every branch
would amount to a different assertion.

In the finite argument the short words act as prescribed
on $S$ but can still have large rank on $Q$. To reach the
local monoid one must include the cost of $e$. The proof
does not estimate that cost by $o(n^3)$. The existence of
$\mathcal T_k$ in the monoid is a necessary condition here,
with no converse asserted.

### Proposed integration

This belongs with the [rank argument](#kernels-on-marked-tuples),
[the simple-core map](../research/main-rv26.md) and the
[subcubic target](../research/main-subcubic.md). The group
condition concerns all idempotent ranks. The restrictions on
the smallest nonzero ideal in the
[Rodaro–Venturi preprint](https://arxiv.org/abs/2612.02285)
concern a different part of the monoid.

## Singleton cuts and invariant subspaces

Can isolation of one marked point from a small list be upgraded
to isolation from a linear number of companions? What does this
imply for right invariant subspaces, including the radical of a
simple automaton of former rank two?

Use right actions in a complete strongly connected synchronizing
automaton on $Q$, $|Q|=n$. Write $r(t)$ for minimum word rank
through length $\lfloor t\rfloor$. All word lengths count original
letters. The alphabet is arbitrary and finite.

### Derivations and tentative claims

**Theorem.** For an absolute $C>0$ assume
$$
   0<\delta\le1/4,\qquad n\ge\exp(\exp(C/\delta)),\qquad
   \operatorname{rt}\ge\delta n^3,\qquad c=\exp(-C/\delta).
$$
There are a word $u$, a set $Z=Qu$ of at least $\delta n$ points,
a set $E\subseteq Z$ of size at most $n^{1-c}$ and two fixed
distinct states $b_0,b_1$ with the following properties.

* $|u|\le n^{3-c}$ and $Z$ is independent through $n^{2-4a}$,
  with $a=\exp(-C_0/\delta)/100$ as in Section 2.
* For every $z\in Z\setminus E$ there is a word $v_z$ such that
  $zv_z=b_1$ and $(Z\setminus\{z\})v_z=\{b_0\}$. Thus the rank-two
  word $uv_z$ has one fibre **exactly** $u^{-1}\{z\}$, with the
  same ordered pair of outputs for all $z$. There is no length
  assertion for $v_z$.
* There is a **single** word $d$ with $|d|\le n^{3-c}$ and
  $|Qd|\ge\delta n$ for which every nonempty fibre indicator is an
  integral linear combination of rank-two fibre indicators. For
  every field and every right invariant subspace of the row module
  containing no difference $e_i-e_j$ of distinct state rows,
  multiplication by $M_d$ annihilates the entire subspace.

Here independence through $L$ means injectivity under every word
of length at most $L$. In the first assertion one can take an
arbitrarily small fixed exponent loss by reducing $c$ accordingly.
In a version without power savings the density of $Z$ and $Qd$
can be the minimum subcubic rank density $\alpha+o(1)$.

The proof has a finite step independent of any semigroup structure.
At a given size, consider the set of roots admitting a list against
which isolation fails. Short returns propagate these bad roots to
almost all of the image if there are many of them. At the very
first large value a single small sample shortens every selected
list at once. A return that misses few points cannot send so many
bad roots back to the preceding small set.

### Proof in progress

#### 1. A finite upgrade for one distinguished point

Let $Z=Qu$, $m=|Z|$, $\Delta$ be the state diameter, $T\ge1$
an integer, $L\ge T\Delta+|u|$, and suppose
$$
          m-|Zf|\le D\qquad (|f|\le L).                            \tag{1}
$$
Let $\mathcal W$ be any family of words closed under prepending
an arbitrary word. Fix two different values $b_0,b_1$. Say that
a list $A\subseteq Z\setminus\{z\}$ fails at $z\in Z$ if there is
no $w\in\mathcal W$ with $zw=b_1$ and $aw=b_0$ for all $a\in A$.
Let $U_j$ consist of the roots having a failing list of size at
most $j$. Assume $U_k=\varnothing$ for some positive integer $k$.

Take $0<\rho<1$ with
$$
  m(k+1)(1-\rho)^{k-1}<1/2,\qquad
  2n\rho\binom n2+|u|\le L .
$$
Set $D'=D+m(1-1/n)^T$. If $D'\le m/32$, then
$$
                            |U_{m-1}|\le 4D'.                       \tag{2}
$$

*Proof.* For any return $f$ taking $Z$ into $Z$, all but at most
$2D$ points of $Z$ are singleton inputs on $Z$, provided $|f|\le L$.
This follows by summing $j\le2(j-1)$ on the fibres of size $j\ge2$.
If a failing root $z$ has a singleton input there, its image $zf$
is again a failing root for the image list $Af$. Indeed otherwise
prepending $f$ would solve the original list. In particular $U_j$
maps back into $U_j$ outside at most $2D$ input exceptions.

Fix $j$ and write $a=|U_j|>0$. By
[L-STABLE-COUPLING](../research/lem-stable-coupling.md) for
$n\mathbf1_{U_j}/a$ on $Z$, some law on returns $f=gu$ with
$|g|\le T\Delta$ satisfies
$$
  \left\|\mathbb E\,\mathbf1_{U_j}M_f-(a/m)\mathbf1_Z\right\|_1
                         \le 2(a/m)D'.
$$
The two rows have equal total mass. Testing the complement of
$U_j$ and using the preceding propagation gives
$$
                  a(1-a/m)\le 2D+(a/m)D'.                          \tag{3}
$$
If $a\le m/2$, this first gives $a\le 5D'\le 5m/32$.
Substituting into $a(1-(a+D')/m)\le 2D$ gives $a\le 4D'$.
If $a>m/2$, then $m-a\le6D'$. These bounds are uniform in $j$.

Suppose $j$ is the first index with $|U_j|>m/2$. Then $j>k$.
For each $z\in U_j$ choose one failing list $A_z$ of exactly $j$
points, enlarging if needed. Sample points of $Z$ independently
with probability $\rho$. A fixed list has fewer than two sampled
points with probability at most $(k+1)(1-\rho)^{k-1}$, by looking
only at $k$ specified entries. A union bound and Markov's inequality
supply one sample of size at most $2n\rho$ meeting each chosen
list at least twice.

Take a word $b$ synchronizing this sample by pair mergers and put
$f=bu$. By the length hypothesis (1) applies. Every image list now
has size at most $j-1$. The singleton roots in $U_j$ map injectively
into $U_{j-1}$. Consequently
$$
          m-6D'\le |U_j|\le 2D+|U_{j-1}|\le 6D',
$$
a contradiction. This proves (2). $\square$

The argument uses at most $m$ lists in the sampling step, regardless
of how many possible lists there are. Only the first large level
is sampled. A failing list need not be minimal for its own root.

#### 2. A price with small return loss

Use the exponent $e=\exp(-C_0/\delta)$ in the
[marked kernel theorem](#kernels-on-marked-tuples), with $C_0$
sufficiently large for that proof. Set
$$
       a=e/100,\qquad K=\lceil256/\delta\rceil,\qquad \lambda=a/K .
$$
Increasing $C$ in the theorem ensures that $n^\lambda$ dominates
all fixed powers of $\log(2n)$ and $1/\delta$ needed below, and
$c\le\lambda/100$. Smaller fixed $a>0$ is also allowed when
$e\ge 100a$, with the exponent and size requirement adjusted.

Divide $[3-3a,3-2a]$ into $K$ intervals of equal length $\lambda$.
On one of them, $[\beta,\beta+\lambda]$, we have
$$
        0\le r(n^\beta)-r(n^{\beta+\lambda})\le n/K .
$$
Throughout the interval $r\ge\delta n$ since otherwise pair
completion contradicts the reset hypothesis. Apply
[T-FINITE-RANK-LOSS](../research/thm-finite-rank-loss.md)
with starting and ending lengths $\lfloor n^\beta\rfloor$ and
$\lfloor n^{\beta+\lambda}\rfloor$, and parameter $T=n$ there.
The quantity $U$ in that result is at least $\delta n/2$,
so the drop is at most $U/64$. Its initial length including
the logarithm is below $n^{\beta+\lambda/4}$. Thus
$$
    r(n^{\beta+\lambda/4})-r(n^{\beta+\lambda/2})
                     =O(n^{1-\lambda/2}) .                         \tag{4}
$$

Put $P=n^{3-\beta-\lambda/2}$ and minimize
$|Qu|+P|u|/n^2$. Comparison first with the empty word and
then with an optimizer at $n^{\beta+\lambda/4}$ gives
$$
     |u|\le n^{\beta+\lambda/2},\quad
     m=|Qu|\ge\delta n,\quad
     P|u|/n^2\le n^{1-\lambda/4}+O(n^{1-\lambda/2}).
$$
The last estimate uses (4). Write $Z=Qu$. For all words $f$,
comparison with $uf$ gives $m-|Zf|\le P|f|/n^2$. As
$P\le n^{3a}$ the image is independent through $n^{2-4a}$.

For the finite lemma take
$$
      k=\lfloor n^{10a}\rfloor,\qquad \rho=n^{-6a},\qquad
      T=\lceil 6n\log(2n)\rceil,\qquad
      L=|u|+\lceil n^{3-6a}\rceil+T\Delta .
$$
Then $D=PL/n^2$ satisfies $D'=O(n^{1-\lambda/4})$ and both
sampling inequalities hold. In particular $4D'\le n^{1-2c}$
and $D'\le m/32$.

#### 3. The initial tests and the final word

To obtain $U_k=\varnothing$ use the marked kernel theorem
on the root and at most $k$ companions. For nonempty lists
first take the root and the companions to two distinct points
of the independent image $Z_*$ of that construction, with all
companions equal. An empty list may be augmented by one point.
The size and separation conditions hold since $k+1\le n^e$ and
$4a<e$. By the [routing construction](#full-local-transformation-monoids)
on $Z_*$ the two points can be sent in order to a fixed pair
$b_1,b_0$ in its destination set. For $\mathcal W$ one may take
all words, or words with image contained in $\{b_0,b_1\}$ by
appending its global retraction followed by an appropriate map
of the destination set fixing both points. Both families are
closed under prepending.

By (2) take $E=U_{m-1}$. Applying the test to the entire list
$Z\setminus\{z\}$ gives $v_z$ and the rank-two word $uv_z$ for
every $z\in Z\setminus E$. This proves the first two assertions.

Synchronize $E$ by a word $b'$ of length at most
$|E|\binom n2$, using the empty word for $|E|\le1$. Take
$d=ub'$. We have $|d|\le n^{3-c}$ by the estimates above,
and $|Qd|\ge\delta n$ by pair completion. For each output
outside $Eb'$, its fibre is a disjoint union of fibres
$u^{-1}\{z\}$ with $z\in Z\setminus E$. At most one output
remains. Its indicator is the all-ones column minus the sum
of the others. The all-ones column is the sum of the two
fibre indicators of any rank-two word. This proves the
integral statement.

Let $V$ be any right invariant row subspace containing no
$e_i-e_j$ for $i\ne j$. Every row in $V$ has sum zero.
Otherwise a reset and arbitrary final routes give all state
rows up to nonzero scaling. Under any rank-two word the image
of a row of $V$ is supported on two points and has sum zero,
so it must vanish. This says exactly that the row annihilates
each rank-two fibre indicator. By the integral statement it
annihilates every fibre of $d$, so $VM_d=0$. The argument is
simultaneous over all fields and all such subspaces. $\square$

#### 4. Using the minimum subcubic density

On an extracted sequence with fixed positive cubic ratio use
[R-CUBIC-PRICE](../research/cor-cubic-price.md). Its minimizer
$u$ has $|u|=o(n^3)$, $m/n\to\alpha$ and independence through
a fixed positive multiple of $n^2$. The same finite proof now
uses $D'=o(n)$ and yields $|E|=o(n)$. The word $d$ is subcubic
and its rank density is squeezed between $\alpha-o(1)$ and
$m/n$. In particular the span of rank-two fibre indicators over
**each** field has dimension at least $(\alpha-o(1))n$.

In a strongly connected simple automaton of former rank two
this gives the following consequence of the
[core algebra description](../research/lem-core-algebra.md).
If the head dimension is $d_H$, then
$$
        d_H+1\ge |Qd|\ge(\alpha-o(1))n .
$$
Moreover the radical row subspace is killed by $d$. In the
quantitative version its mortality threshold is at most
$n^{3-c}$ under the displayed lower bound for the reset
threshold. These assertions allow full radical support.

For a fixed invariant subspace over any field, one can also
see the threshold argument directly. Order its nonzero rows
supported in $Z$ by support size. The union of supports up to
a threshold propagates under each short return except for
the nonsingleton inputs. A singleton coefficient cannot
cancel. A simultaneous sample lowers the support threshold by
at least one for every selected witness whose root survives.
The cut version gives one exceptional set for all fields and
does not need a common choice of linear representation.

#### 5. Unconditional subcubic mortality and arbitrary output states

On **every** strongly connected synchronizing automaton there is a
single word of length $O(n^3/\log\log n)$ annihilating all of the
indicated subspaces at once. Indeed set
$\delta=2C/\log\log n$ for sufficiently large $n$. Below the
hypothesis use a reset word, since every such subspace consists
of rows of sum zero. Otherwise $n^c=\exp(\sqrt{\log n})$ and
the theorem applies. In particular this gives an unconditional
subcubic mortality bound for the radical in simple automata of
former rank two, whether or not its support is proper.

We may choose $b_0,b_1$ in the independent destination set
of [the routing construction](#full-local-transformation-monoids).
They stay distinct through $n$ letters. Thus for each
$q\in Q$ and each $z\in Z\setminus E$ there is a rank-two
word with $u^{-1}\{z\}$ exactly its fibre at $q$. Append a
shortest route from $b_1$ to $q$. Consequently for every
$q$ the integer span of all inverse columns of $\{q\}$
contains each of these same disjoint indicators. Over a field
one can restrict the words generating that span to length
$n-1$, by stabilization of the ascending sequence of spans.
This last length bound concerns linear combinations. It does
not supply short individual witnesses for the cuts.

### Computations

The only numerical estimates used here are the finite rank
comparison and the union bound over at most $m$ witnesses.
There is no enumeration of automata or subspaces.

### Failed routes and counterexamples

The first large level has to be chosen using the *union of
roots*. Taking just one shortest dependence need not cover
many points. The price term for returning by $u$ also matters.
A price giving a large independent set alone need not give
$P|u|/n^2=o(n)$. Section 2 uses a short interval of slow rank
loss for precisely that reason.

The isolated cuts can have long realizing words. The short
word $d$ annihilates the indicated subspaces and has linear
rank. Its existence gives no upper bound of the same order
for killing the remaining quotient representation.

### Proposed integration

The finite argument fits with
[the rank spectrum](#kernels-on-marked-tuples),
[the transformation monoids](#full-local-transformation-monoids)
and the [rank-two core](../research/main-e2.md). It uses
[the subcubic rank profile](../research/main-rank-ratios.md)
only for the last density refinement.

## Sparse maps and ordered tuples

Can one prescribe several exceptional values at once on a
linear-sized image, with **all** the remaining points sent to a
common default value? Does the short mortality word for subspaces
of the state module work on ordered tuples as well?

We use complete strongly connected synchronizing DFAs with $n$
states $Q$, and right actions on states and rows. In the diagonal
action on $Q^r$ a single word acts on every entry of a tuple. Its
matrix is $M_w^{\otimes r}$. For $S\subseteq Q$ the rows supported
on $S^r$ form a coordinate subspace $\mathbb F[S^r]$ of
$\mathbb F[Q^r]$.

### Derivations and tentative claims

**Theorem.** There is an absolute $C$ such that for
$$
    0<\delta\le1/4,\quad n\ge\exp(\exp(C/\delta)),\quad
    \operatorname{rt}\ge\delta n^3,\quad
    c=\exp(-C/\delta),\quad k=\lfloor n^c\rfloor
$$
there are words $u,d$ of length at most $n^{3-c}$ and sets
$$
    Z=Qu,\quad E\subset Z,\quad |E|\le n^{1-2c},\quad
    |Z|\ge |Qd|\ge\delta n,\quad S\subset Q,\quad |S|\ge k+1
$$
with the following properties.

1. For **every** $A\subseteq Z\setminus E$ of size at most $k$,
   every function $h:A\to S$ and every $b\in S$, a word maps
   each $z\in A$ to $h(z)$ and all of $Z\setminus A$ to $b$.
   We give no short length for this word. After prepending $u$,
   the word acts on the entire automaton with the prescribed
   values on these fibres and the default on all other fibres.
2. For every $1\le r\le k$, every field $\mathbb F$ and
   every right invariant subspace $V\subseteq\mathbb F[Q^r]$,
   $$
              V\cap\mathbb F[S^r]=0
              \quad\Longrightarrow\quad V M_d^{\otimes r}=0.       \tag{1}
   $$
   The same $d$ works throughout. One may replace the hypothesis
   in (1) by the absence of nonzero rows using at most $r+1$
   different states in all tuples of their support.

In particular for each fixed $r$ there is an unconditional
$O_r(n^3/\log\log n)$ simultaneous mortality bound for the
invariant subspaces in the last sentence. At $r=1$, a nonzero
sum-zero row supported on two states is a multiple of a state
difference. The theorem extends the
[single-root argument](#singleton-cuts-and-invariant-subspaces).

The control of several roots uses a matching of disjoint
obstructions. A returning word only has to mix the **union of
the vertices of the matching**. There is no assertion that the
same law mixes ordered tuples.

### Proof in progress

#### 1. Finite simultaneous isolation

Suppose $Z=Qu$, $m=|Z|$, $T\ge1$ is an integer, $\Delta$ is
the directed state diameter and $L\ge T\Delta+|u|$. Assume
$$
   m-|Zf|\le D\quad(|f|\le L),\qquad
   D'=D+m(1-1/n)^T .
$$
Fix integers $r,h\ge1$, $r+h\le m$, and a nonempty destination
set $S$. For every $r$-set $A\subseteq Z$ consider all possible
assignments of its points to $S$ and choices of a default value
in $S$. For a disjoint list $B\subseteq Z\setminus A$, success
means some word gives the assigned values on $A$ and the
default value on $B$. Suppose all assignments succeed whenever
$|B|\le h$. Assume also
$$
   0<\rho<1,\qquad m(h+1)(1-\rho)^{h-1}<1/2,\qquad
   2n\rho\binom n2+|u|\le L,\qquad 64r^2D'\le m .                  \tag{2}
$$
There is a set of at most $8rD'$ vertices meeting every $r$-set
for which some assignment fails with $B=Z\setminus A$.

*Proof.* Let $\mathcal H_j$ be the hypergraph of $r$-sets
admitting an assignment and default with a failing list of size
at most $j$. Let $s_j$ be its maximum number of pairwise disjoint
edges. For a return $f$ of length at most $L$ taking $Z$ into
$Z$, at most $2D$ inputs are in nonsingleton fibres on $Z$.
A failing edge all of whose vertices are singleton inputs maps
to a failing edge with the image list. Indeed its assignment
can be transported through $f$ and the image list is disjoint
from the image edge. Any solution there would pull back to a
solution by prepending $f$.

Fix $j$ with $s=s_j>0$ and let $U$ be the union of a maximum
matching. Thus $|U|=rs$ and every edge meets $U$. At least
$s-2D$ matching edges have only singleton inputs under each
return. Their images are edges, so
$$
             \mathbf1_U M_f b_U\ge s-2D ,
$$
where $b_U$ is the indicator column. Apply
[L-STABLE-COUPLING](../research/lem-stable-coupling.md)
to $n\mathbf1_U/(rs)$ on $Z$. A law on $f=gu$ with
$|g|\le T\Delta$ gives
$$
      \|\mathbb E\mathbf1_U M_f-(rs/m)\mathbf1_Z\|_1
                                      \le 2(rs/m)D'.
$$
The two rows have equal mass. The positive error on $U$ is
at most $(rs/m)D'$, so
$$
                s-2D\le s(r^2s/m+rD'/m).                           \tag{3}
$$
Consequently either $s\le8D'$ or $s>m/(2r^2)$.
The same alternatives hold for $s=0$.

If the second alternative ever occurs, let $j$ be its first
occurrence. Then $j>h$. For every edge of a maximum matching
choose a witnessing assignment, default and list of size $j$,
enlarging its list if necessary. Take a sample of $Z$ by
independent inclusion with probability $\rho$. There are at
most $m$ chosen lists. By (2), the union bound on the first
$h$ entries of each list and Markov's inequality yield a
sample of size at most $2n\rho$ meeting each chosen list twice
or more. Synchronize the sample by pair mergers and append $u$.
This is one return of length at most $L$. At least $s_j-2D$
matching edges survive as **disjoint** edges of
$\mathcal H_{j-1}$, since every chosen list has shrunk by
at least one. This implies $s_j\le 2D+8D'\le10D'$,
contradicting (2). The union of a maximum matching at
$j=m-r$ is the desired set. $\square$

#### 2. One exceptional set and one suffix for all orders

Use the parameters $e,a,\lambda$ and the price word $u$ of
[Section 2 of the single-root proof](#singleton-cuts-and-invariant-subspaces).
Choose the absolute constants so that $e$ works for the marked
kernel theorem and the routing to a common destination list,
$a=e/100$, $\lambda=a/\lceil256/\delta\rceil$ and
$c\le\lambda/100$. Use
$$
  h=\lfloor n^{10a}\rfloor,\qquad \rho=n^{-6a},\qquad
  T=\lceil6n\log(2n)\rceil,\qquad
  L=|u|+\lceil n^{3-6a}\rceil+T\Delta .
$$
We have $D'=O(n^{1-\lambda/4})$, $m\ge\delta n$ and $Z$
is independent through $n^{2-4a}$. The estimates give (2)
uniformly for all $1\le r\le k$.

For the small lists use the [marked kernel proof](#kernels-on-marked-tuples)
on at most $k+h$ inputs. Realize the prescribed kernel with
outputs in $Z_*$ and apply the
[ordered routing construction](#full-local-transformation-monoids)
there. Take $S$ to be $k+1$ states of the common destination
list. The requested assignment uses at most $k+1$ different
outputs, and the separation and size conditions hold since
$4a<e$ and $k+h\le n^e$. This verifies the initial condition of
Section 1 including assignments with coincident values.

Take the union $E$ of the exceptional sets from Section 1
for $r=1,\ldots,k$. Then
$$
              |E|\le 4k(k+1)D'\le n^{1-2c}.
$$
The empty assignment is realized by a reset to the default.
This proves assertion 1. Take $d=ub'$ for any word $b'$
synchronizing $E$ in at most $|E|\binom n2$ letters, with the
empty word allowed when $|E|\le1$. The length bound follows
from the price and the estimate on $E$, and pair completion
gives the rank bound.

#### 3. Interpolation over the integers

Write $G=Z\setminus E$. Fix $x_0\in Q$ equal to the common
value on $E$ under $b'$ if $E\ne\varnothing$. For $B\subseteq G$
define the transformation
$$
       q f_B=
       \begin{cases}
         (qu)b' & qu\in B,\\
         x_0 & qu\notin B .
       \end{cases}
$$
Thus $f_G$ is the transformation of $d$. If $|B|\le r$, label
its members by distinct elements of $S$ and choose a distinct
default there. Use assertion 1 and prepend $u$ to obtain
a word $w_B$ with $Qw_B\subseteq S$, $|Qw_B|\le r+1$.
An arbitrary relabelling $g_B:S\to Q$ realizes $f_B=w_B g_B$.
The relabelling need not be an automaton word. Under either
hypothesis in assertion 2, invariance gives
$V M_{w_B}^{\otimes r}=0$, hence $V M_{f_B}^{\otimes r}=0$.

Over the integers we have the matrix identity
$$
 M_d^{\otimes r}=
   \sum_{\substack{A\subseteq G\\|A|\le r}}
       \ \sum_{B\subseteq A}(-1)^{|A|-|B|} M_{f_B}^{\otimes r}.     \tag{4}
$$
Indeed, with no size restriction the double sum is
$M_{f_G}^{\otimes r}$ by inclusion-exclusion. For the row of
a particular input tuple, an inner sum vanishes as soon as
$A$ has a point absent from its $u$-image. Pair terms with and
without that point. Thus all sums for $|A|>r$ vanish identically.
Reducing (4) in any field proves (1).

For the unconditional statement take $\delta=2C/\log\log n$
for sufficiently large $n$. If the reset threshold is smaller,
a reset annihilates every indicated invariant subspace since it
takes any tuple to a single constant tuple. Otherwise the theorem
applies with $k\to\infty$ and $n^{3-c}=o(n^3/\log\log n)$.
$\square$

### Computations

The matching argument uses a single average of state rows in
(3). Interpolation (4) is an identity over the integers, with
no division by a factorial. No enumeration is needed.

### Failed routes and counterexamples

An edge can cease to be an obstruction if any of its points
collides with a list entry. Tracking the total count of failing
edges would charge one collision many times. A matching charges
at most one of its edges for each bad input.

The relabellings in Section 3 are only linear operations following
a zero image. The proof does not assign them short words, or
give a bound on the length needed to produce a globally low-rank
transformation.

### Proposed integration

The finite step can replace the scalar upgrade in
[the single-root argument](#singleton-cuts-and-invariant-subspaces).
The tuple statement is a consequence of the resulting common
exceptional set. The general [subcubic target](../research/main-subcubic.md)
remains open here.
