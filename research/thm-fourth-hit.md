---
id: T-FOURTH-HIT
status: proved
statement: "Under strongly connected cubic delay and at continuity points 1+γ<p<2, R(p)≥2α, strengthened to ≥3α for p<3/2 and ≥4α for p<6/5. In particular Δ=n^o(1) forces R(1+)≥4α."
requires: [T-INTEGER-RATIOS, R-WIDTH-ONE, T-TWO-GROUP-ROUNDING, T-FEWER-HITS, L-STABLE-COUPLING]
---

# Ruling out the first three integer ratios

[Route](main-rank-ratios.md) · Uses [T-INTEGER-RATIOS](thm-integer-ratios.md), [R-WIDTH-ONE](cor-width-one.md), [T-TWO-GROUP-ROUNDING](thm-two-group-rounding.md), [T-FEWER-HITS](thm-fewer-hits.md), [L-STABLE-COUPLING](lem-stable-coupling.md)

<a id="global-fourth-representative"></a>

**Theorem LXVI.** In [Theorem LIX](thm-integer-ratios.md) take a continuity point
$1+\gamma<p<2$. The following restrictions hold.
$$
  \begin{array}{c|c}
     \text{range} & \text{necessary rank density}\\ \hline
     p<2     & R(p)\ge 2\alpha\\
     p<3/2   & R(p)\ge 3\alpha\\
     p<6/5   & R(p)\ge 4\alpha .
  \end{array}                                                       \tag{AF4}
$$
In particular for $\Delta=n^{o(1)}$ the factor in [(AE11)](cor-third-hit.md)
can be raised to four.

*Proof.* By [(AE12)](cor-width-one.md) and monotonicity the first row holds, taking
any continuity point $q$ with $p+1<q<3$.
Suppose $R(p)/\alpha=k\in\{2,3\}$. At every later continuity
point below $2$ the ratio is a divisor of $k$ and is at least
two. Hence $R$ is constant from $p$ up to $2$, and $p$ lies
in the interior of this interval of constancy on the left as
well. For $X=Qa$ attaining $r(n^p)$ the argument of [(AE2)](thm-integer-ratios.md),
using $q$ arbitrarily close to $2$, gives the following.
For each sufficiently small fixed $\xi>0$, [(AD1)](lem-stable-coupling.md) applied to
any row $x\ge0$ of mass $n$ gives a row $y$ with
$$
            L\le 2 n^p,\qquad
            \|y/\rho-\mathbf1_X\|_1\le n^{p-1+\xi},
                        \qquad \rho=n/|X|.                          \tag{AF5}
$$
Use the factor $D>2$ of [(AE7)](thm-integer-ratios.md) sufficiently close to two
and $T=\lceil 6n\log(2n)\rceil$ in [(AD1)](lem-stable-coupling.md). In this range
$1-2+p=p-1>(p-1)/2$.

For the particular count $k$ take the law in the first part
of [Lemma LX](lem-equal-fibre-mass.md),
using the determinant design as in [(AE12)](cor-width-one.md) through any
prescribed length $n^{2-\xi}$. It gives a target with
$x(F)=1/\alpha+o(1)$ and
$$
      |xM_w b_F-x(F)|\le n^{-1+o(1)}\sqrt{|w|}
                                  \qquad(|w|\le n^{2-\xi}).        \tag{AF6}
$$
Here is the choice in detail. Apply the design to
$(xM_w-x)/\sqrt{|w|}$ on nonempty words in this window.
As in [(K1)](lem-quantitative-fibre.md) a bounded-mass fibre whose maximum normalized
discrepancy is at least $g=n^{-1+\xi/4}$ contributes at
least $c g^2/n$ to [(AE6)](lem-equal-fibre-mass.md) divided by length and averaged
over the design, since $\sqrt{n^{2-\xi}}g\le1$.
The expected number of these fibres is $O(n\lambda/g^2)=o(n)$.
One can take $g=n^{-1+o(1)}$ with $g^2/\lambda\to\infty$
and the same window. By [(AE3)](lem-equal-fibre-mass.md) a positive density of fibres
of one partition has (AF6) and mass $1/\alpha+o(1)$.
Apply (AF5) to this same row. All but $o(n)$ of these
disjoint fibres have
$|X\cap F|=k$, by summing the absolute errors on $X$
and using (AF6) on the words defining $y$.

For any one of these targets, [(AD11)](thm-fewer-hits.md) holds with
$T=\lceil Cn\rceil$ for sufficiently large fixed $C$, since
$|X|x(F)/n=k+o(1)$. Thus a word $v$ of length $n^{p+o(1)}$
hits $F$ in at most $k-1$ points. It hits at least one by
(AF6). For $k=2$ and $p<3/2$ use the same grouping argument
as in [Theorem LXV](thm-two-group-rounding.md) with a single output. From (AF5) at most
$O(n^{p-1+\xi}\log n)$ inputs have weight
differing from one by more than $1/\log n$ after division
by $\rho$. Stabilize their positions at cost
$n^{2p-1+\xi+o(1)}$ as in [Theorem LXV](thm-two-group-rounding.md). A test ending in
$v$ sees at most one group. Round each group weight to
the nearest integer. The sum on each test before rounding
differs from $k$ by $o(1)$, and its other contributions
are within $o(1)$ of a bounded integer count. The rounded
row therefore gives exactly $k$ on every test, contradicting
the [incidence lemma](lem-incidence.md) as before.
For $k=3$ and $p<6/5$ apply the proof of [Theorem LXV](thm-two-group-rounding.md) with
$D=n^{p-1+\xi}$, $b=\lceil n^{p+\xi}\rceil$ and $t$ empty.
Here $D^4 b=O(n^{5p-4+5\xi})$. The two strict conditions
$2p-1<2$ and $5p-4<2$ in the respective cases give a
power of slack. In each application choose $\xi$ so small
that all costs are at most $n^{2-2\xi}$. Then (AF6) supplies
all the required estimates in place of [(AE10)](thm-selector-width.md). This proves (AF4). $\square$
