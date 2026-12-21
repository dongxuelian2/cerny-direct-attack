---
id: T-INTEGER-RATIOS
status: proved
statement: "Under strongly connected cubic delay, γ=lim log_n Δ, R(p)=lim r(n^p)/n for minimum rank r and α the minimum subcubic rank density, R(p)/α and R(p)/R(q) are positive integers at continuity points 1+γ<p<q<3. In one constant interval r(n^p)−r(2n^p)≤n^(max{1−q+p,(p−1)/2}+o(1))."
requires: [L-EQUAL-FIBRE-MASS, L-STABLE-COUPLING]
---

# Integer ratios between rank densities at different lengths

[Route](main-rank-ratios.md) · Uses [L-EQUAL-FIBRE-MASS](lem-equal-fibre-mass.md), [L-STABLE-COUPLING](lem-stable-coupling.md)

<a id="global-integer-rank-profile"></a>

In this section $r(t)$ is the minimum rank of a word of length
at most $\lfloor t\rfloor$. We allow subcubic time budgets on
both sides of the quadratic scale. The state graph has directed
diameter $\Delta$. Throughout the section take a strongly
connected synchronizing sequence with
$\operatorname{rt}\ge\delta n^3$, for a fixed $\delta>0$.
Take limits on a subsequence, including
$$
   \gamma=\lim\frac{\log\Delta}{\log n},\qquad
   R(p)=\lim \frac{r(n^p)}{n}\quad(0<p<3).
$$
One may take all these limits by monotonicity in $p$, using
a countable dense set and then the possible discontinuities.
Use $\alpha$ of [Proposition I](prop-inverse-mass.md) as the minimum limiting rank
density attainable in $o(n^3)$ letters. In particular
$R(p)\ge\alpha>0$.

**Theorem LIX.** For any continuity point $1+\gamma<p<3$,
$$
                  R(p)/\alpha\ \in\ \mathbb Z_{>0}.                \tag{AE1}
$$
If $p<q<3$ are continuity points with $p>1+\gamma$, then
$R(p)/R(q)$ is also a positive integer. Thus the successive
values on the open intervals of constancy form a divisibility
chain in units of $\alpha$, with at most
$\lfloor\log_2(1/\alpha)\rfloor$ strict decreases. For arbitrary
state diameter this applies on the entire interval $(2,3)$.
A value exactly at a discontinuity is left free by this assertion.

There is also a restriction on how fast the rank can decrease
inside an interval of constancy. For $1+\gamma<p<q<3$ in the
same open interval of constancy,
$$
           r(n^p)-r(2n^p)
              \ \le\ n^{\max\{1-q+p,\,(p-1)/2\}+o(1)} .             \tag{AE2}
$$
For this estimate it is enough that $q$ be an upper endpoint of
that interval, by taking limits from below.

The proof first obtains many fibres of nearly equal mass. The
total mass outside them is negligible. At a cut of length $t$,
the average discrepancies on those fibres cost only
$n^{o(1)}\sqrt{t/n}$. The coupling [(AD1)](lem-stable-coupling.md) then compares the same
masses with integer counts on the image. The costs on the two
sides of a comparison have opposite signs. Keeping track of the
two signs is essential for the exponent in (AE2).

## Proof of the rank comparison and growth estimate

<a id="global-rank-comparison"></a>
## A comparison at two cuts

Fix lengths $t\ge n^{1+\gamma+\epsilon}$ for some fixed
$\epsilon>0$. Let $a_t$ attain $r_t=r(t)$, $A_t=Qa_t$ and
$c_t(F)=|A_t\cap F|$. Fix a real $D>2$ and write
$d_t=r_t-r(Dt)$. In [(AD1)](lem-stable-coupling.md) take
$T=\lceil 6n\log(2n)\rceil$. Then $T\Delta=o(t)$ and
$|a_t v a_t|\le Dt$ whenever $|v|\le T\Delta$. The row $y_t$
given by that lemma is independent of $u$ in [Lemma LX](lem-equal-fibre-mass.md).
Thus for **each sign** $\pm$,
$$
 \mathbb E_u\sum_{F\in\mathcal P_u,\ m_F\le K}
        \big[\pm(c_t(F)-r_t m_F/n)\big]_+
           \ \le\ d_t+C'_K\sqrt{n\lambda t}+n^{-4}.                 \tag{AE7}
$$
Indeed $y_t$ and $(n/r_t)\mathbf1_{A_t}$ have equal mass.
The positive and negative parts of their difference have equal
norm, each at most $(n/r_t)d_t+n^{-4}$ by [(AD1)](lem-stable-coupling.md). Sum on
disjoint sets and use [(AE4)](lem-equal-fibre-mass.md) with $|a_t|+T\Delta\le2t$.
The notation $[x]_+$ means $\max(x,0)$.

*Proof of (AE1).* Use [Lemma LX](lem-equal-fibre-mass.md) at $\alpha$ and take $K>2/\alpha$.
For $t=n^p$ at a continuity point, $d_t=o(n)$ and
$\sqrt{n\lambda t}=o(n)$. By [(AE3)](lem-equal-fibre-mass.md) and (AE7), all but $o(n)$
fibres in expectation have counts $c_t(F)$ within $o(1)$
of $R(p)/\alpha$, taking the tolerance to zero sufficiently
slowly. The number of fibres in expectation is of linear order.
The count is an integer, proving (AE1). Use the version at $q$
to get $R(p)/R(q)$, since $\sqrt{n\lambda t}=n^{1+(p-q)/2}$.
Monotonicity and the finiteness of the possible integers give
the assertion about the intervals. $\square$

Now work in a closed subinterval of an open interval of constancy
in $(1+\gamma,3)$. For arbitrary $s\le t$ with both logarithms
to base $n$ in this subinterval, the preceding estimates are
uniform, by comparison with two fixed interior powers just
outside it. Use the first version of [Lemma LX](lem-equal-fibre-mass.md). Apart from
$o(n)$ fibres in expectation, $c_s(F)=c_t(F)$ and $m_F\le K$.
The **total** expected mass on the excluded fibres is $o(n)$
by [(AE3)](lem-equal-fibre-mass.md). On the retained fibres,
$$
        (r_s-r_t)m_F/n
                =(r_s m_F/n-c_s(F))+(c_t(F)-r_t m_F/n).
$$
Using one sign at $s$ and the other at $t$ in (AE7) gives
$$
       (1-o(1))(r_s-r_t)
               \le d_s+d_t+n^{o(1)}\sqrt{t/n}.                     \tag{AE8}
$$
The leading coefficient of each rank difference on the right
is one. The law on partitions is common to both cuts.

## Growth of a rank loss inside an interval

*Proof of (AE2).* Fix $2<D<4$. Choose $\epsilon>0$ so
$[p-2\epsilon,q+\epsilon]$ lies in the open interval.
Use $t_j=D^j n^p$, $r_j=r(t_j)$ and $d_j=r_j-r_{j+1}$
for $-I\le j\le J$, where
$$
       I=\lfloor\epsilon\log_D n\rfloor,\qquad
       J=\lfloor(q-p)\log_D n\rfloor .
$$
All uses of (AE8) are within its uniform range. It suffices
to treat $d_0\ge1$. Choose a fixed $C$ with
$(1+C)^I>n$ for large $n$. Some $-I\le i<0$ satisfies
$$
                          d_i\le C\sum_{h=i+1}^0 d_h .
$$
Otherwise the successive backward sums from $d_0$ grow by
a factor greater than $1+C$ at each step, exceeding $n$.
Write $S_j=\sum_{h=i+1}^j d_h$ for $j\ge0$. Apply (AE8) to
$t_i,t_{j+1}$ for $0\le j<J$. Its left side is
$(1-o(1))(d_i+S_j)$ and $d_i\le C S_j$. Thus for
some $a_n=2-o(1)$, uniformly in $j$,
$$
             S_{j+1}\ge a_n S_j
                    - n^{o(1)} n^{(p-1)/2}D^{(j+1)/2}.
$$
Solve backwards using $S_J\le n$. The error series is
geometric with ratio $\sqrt D/a_n$ bounded below one for
large $n$. It follows that
$$
        d_0\le S_0\le
          n^{\,1-(q-p)\log_D 2+o(1)}
                       +n^{(p-1)/2+o(1)} .
$$
Since $r(n^p)-r(2n^p)\le d_0$, letting $D$ decrease to two
proves (AE2). $\square$

## Rank profiles and the length of an interval

This part applies without a cycle count. The argument for
[Theorem LIX](#global-integer-rank-profile) starts
with two facts.

1. In [(Q1)](lem-suffix-domination.md) one may take $T>n$ by retaining the factor
   $1-(1-1/n)^T$. Each step costs at most the directed
   diameter $\Delta$. On appending $a$ for an image $A=Qa$,
   the transported uniform row of $A$ differs from the
   original uniform row by twice the missing mass. This gives
   [(AD1)](lem-stable-coupling.md#global-common-row-coupling).
2. Add a large but slowly growing price per unit of rank to
   the concave optimization in [Proposition I](prop-inverse-mass.md). Compare the
   maximizing row with the uniform row on a subcubic image
   attaining $\alpha$. The average Jensen deficit is $o(n)$,
   so the active fibres have mass $1/\alpha$ outside a
   collection of expected total mass $o(n)$. The same
   partition law gives an expected absolute error
   $n^{o(1)}\sqrt{t/n}$ summed over bounded-mass fibres for
   each word of length $t$. See
   [Lemma LX](lem-equal-fibre-mass.md#global-full-fibre-mass).

Write $r(t)$ for minimum rank through length $t$, and $R(p)$
for the limit of $r(n^p)/n$ on the extracted sequence.
Here $R(p)$ concerns rank and $R_n$ concerns reset length.
At continuity points $1+\gamma<p<3$, where
$\Delta=n^{\gamma+o(1)}$, the quotient $R(p)/\alpha$ is
an integer. Any two such values divide one another in order
of decreasing rank. In particular **every** cubic sequence
has this restriction on $(2,3)$. At the lower end of that
interval an $n^2$ budget times a fixed constant can behave
differently from $n^{2+\epsilon}$.

For the quantitative estimate fix $2<D<4$ and write
$d_t=r(t)-r(Dt)$. At two lengths $s<t$ in a closed
subinterval of a constant range, most of the mass lies on
fibres having equal integer counts at the two cuts. Subtract
the two approximations, using one sign of each error, to get
$$
             (1-o(1))(r(s)-r(t))
                   \le d_s+d_t+n^{o(1)}\sqrt{t/n}.
$$
The signs give coefficient one in front of each loss. The
intervening losses must grow roughly by a factor two per
step above the error scale. Bound the sum from above by $n$,
solve back and take $D$ down to two. This gives (AE2),
$$
        r(n^p)-r(2n^p)
               \le n^{\max(1-q+p,(p-1)/2)+o(1)}
$$
for $p<q$ in one open interval. Read the choice of the
earlier cut in the proof of (AE2) to avoid starting with a
large isolated loss. The argument also bounds the difference
for $D$ slightly above two with a small loss in the exponent.

If $p<2$, couple the calibrated row of [(AE10)](thm-selector-width.md) onto that
image. All except $n^{1-\beta+o(1)}$ coordinates have
nearly constant density for $\beta=\min(q-p,(3-p)/2)$.
For any selector of length at most $n^{1+\eta}$ with
$\eta<\beta$, [(AC2)](thm-forward-erasure.md) would delete all exceptions in $o(n^2)$
letters, leaving a constant integer count on an inconsistent
certificate. See [Theorem LXI](thm-selector-width.md#global-selector-exponent).

**Finite control.** [Coverage and reproduced counts](calc-count-transport.md) · [check_count_transport.py](../scripts/direct_attack/check_count_transport.py)
