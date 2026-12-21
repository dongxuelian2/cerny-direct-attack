---
id: R-JOINT-FUNCTIONAL
status: proved
statement: "With the joint tests of (J3) there is an O(n)-dimensional letter representation L reading full inverse columns for all words and the quotient tests through h, with invariant λ, λb=1, λ nonzero on the full projection kernel, preserving relations on ≤J short columns and rank L_w≥J through h."
requires: [T-JOINT-DIMENSION, P-COLUMN-ELIMINATION]
---

# Letter actions and a conserved functional

[Route](main-joint.md) · Uses [T-JOINT-DIMENSION](thm-joint-dimension.md), [P-COLUMN-ELIMINATION](prop-column-elimination.md)

<a id="global-joint-representation"></a>

The joint bound gives an exact linear action on a common space.
This is useful because it keeps the order of the original letters.

**Corollary XXI.** Under the assumptions of [Theorem XX](thm-joint-dimension.md) there exist
a space $Z$ of dimension $r=O(n)$, a vector $b\in Z$, letter
operators $L_a$ on $Z$, and maps $P_0:Z\to\mathbb K^Q$,
$P_1:Z\to V$ such that, with $L_w=L_{a_1}\cdots L_{a_k}$
for $w=a_1\cdots a_k$,
$$
 \begin{gathered}
 P_0L_w b=b_{w^{-1}P} \qquad\text{for every word }w,\\
 P_1L_w b=[e_{Y\cap w^{-1}P}]\qquad (|w|\le h),\\
 P_0L_a=M_a P_0,\qquad \pi P_1=(P_0)|_Y,\qquad
 \lambda L_a=\lambda,\quad \lambda b=1,\quad
 \lambda|_{\ker P_0}\ne0,\qquad \lambda=\theta P_1 .
 \end{gathered}                                                       \tag{J4}
$$
For $|t_i|\le h$, every relation on at most $J$ full inverse
columns $b_{t_i^{-1}P}$ holds also among the $L_{t_i} b$.
All products of length at most $h$ have rank at least
$J$ for large $n$.

*Proof.* Let $g(t)$ be the full column in [Theorem XX](thm-joint-dimension.md), including
the extra rows on $Q$. Take $Z$ to be the span of these columns
for $|t|\le h$. Truncate the row set to the extra rows and to
prefixes $|s|\le i$. Since $r<h$, at some $i\le r$ the ranks at
$i$ and $i+1$ agree. The two truncations have equal kernels on
$Z$. In fact one can use $Z$ with rows truncated at $i$, replacing
$r$ throughout by this smaller dimension. For $|t|<h$ define
$L_a g(t)=g(at)$ on the truncated columns. This is well defined
on their span, since a dependence at $i$ holds at $i+1$,
including every row $sa$ for $|s|\le i$. The full incidence
rows transform by $M_a$. The spans in order of increasing suffix
length now stabilize at the first equality, by these very shift
maps. Thus the columns for $|t|<r$ span the truncated space,
and the maps act on all of it. Use the dimension of this
truncated space for $r$ in (J4).

Take $b=g(\varnothing)$ where $\varnothing$ denotes the empty
word, $P_0$ the extra coordinates and $P_1$ the empty prefix row
with its $V$ coordinates. All the identities follow on a spanning
set, with the last nonvanishing assertion given by a certificate
for $\mathcal H_n(Q,P)$ in the [incidence lemma](lem-incidence.md). Every short
relation on the full inverse columns lifts by applying the same
prefix to all terms and using the definition of $N$ with
$W=\varnothing$.

For the rank assertion, let $|w|\le h$. By (J4), the
image of $P_0$ equals the span of all
$b_{t^{-1}P}$. Thus $P_0L_w Z$ contains all inverse
columns $b_{(wt)^{-1}P}$ for $|t|\le n$. Their restriction to
$Y$ has the same rank as the incidence columns on $Yw$ by
surjective pullback. By [(I4)](prop-column-elimination.md) on $Yw$ the rank there is at
least $J$, using a smallest certificate and the slack
$|z|+h+n+\ell+J(\ell+n)\le B$. $\square$

The two quantifiers on word length in (J4) matter. For a reset
$w$ ending outside $P$ one has $P_0 L_w b=0$ and
$\lambda L_w b=1$. A proof that the second reading must vanish
on this input would exclude the selector case. A constant
coordinate adjoined to the ordinary inverse representation already
satisfies the conservation equation. The other constraints come
from the exact local relations, the ranks of products and the
common actions for all the readings.

## Why the word labels matter

The question suggested by [Arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026)
is how to count information needed jointly at many cuts. In the
automaton a common suffix word specifies one inverse column, read
after many prefixes. Our results use direct linear algebra over
each field. The numerical coefficient above uses a separate proof.

- [Lemma XVIII](lem-sparse-coordinates.md#global-joint-readings) produces one set
  of $o(n^2)$ fast pairs covering every subquadratic image of $A$
  after excluding $o(n)$ points in each image. In the bounded
  degree case of [(U3)](prop-priced-incidence.md) even $o(n)$ exceptional **edges** suffice
  per image, throughout a fixed quadratic time window. The
  elementary example following [(J1)](lem-sparse-coordinates.md) explains why one exceptional
  edge per image can still carry the whole long trajectory.
- [Lemma XIX](lem-erasure-relations.md#global-erasure-relations) works under the
  linear selector hypothesis. Take $Y$ as in [(U3)](prop-priced-incidence.md). Represent
  each projected test $U$ by a basis vector $e_U$. Quotient out
  a relation with zero incidence if it splits into small pieces
  whose incidence errors are all supported on the same small
  set $W$ of points. Use actual prefixes to isolate the points
  of $W$. Their coefficients cancel, and [(I4)](prop-column-elimination.md) shows that the
  total coefficient of each remaining piece is zero. Thus the
  resulting vector still recovers both the incidence column and
  the total coefficient, two genuinely distinct readings.
- [Theorem XX](thm-joint-dimension.md#global-joint-rank) stores all these
  readings across every pair of short prefix and suffix words
  in a matrix of rank $O(n)$. Cover the images up to a small
  fraction by finitely many of them. Each inverse column is
  sparse on this union. Random restriction bounds the dimension
  modulo small linear relations. Use the preceding quotient to
  handle the coordinates outside the union.
- [Corollary XXI](#global-joint-representation) realizes
  the matrix by letter operators in dimension $O(n)$ on any
  field. The true inverse incidence is recovered at every
  length. The quotient labels are recovered through a fixed
  quadratic budget. Their total has to extend as an invariant
  functional. At a reset outside $P$ the actual column vanishes
  and the invariant functional still has value one.

- [Theorem XXII](thm-persistent-tests.md#global-persistent-readings) minimizes
  the number of points plus the number of distinct remaining
  tests plus $C|d|/n$ on words containing a fixed factor. Both
  counts decrease under two-sided extension. Along any one word
  $w$, all but $O(|w|/n)$ initial points keep every incident test
  at **all** cuts simultaneously. A point with two incident tests
  sent to $p$ at a cut ending in the selector must be exceptional.
  The exceptional set can depend on $w$.
