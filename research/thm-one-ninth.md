---
id: T-ONE-NINTH
status: computer-assisted
statement: "For complete synchronizing n-state automata over arbitrary finite alphabets the maximum reset threshold satisfies limsup R_n/n³<1/9, using the rational enclosure (T15)."
requires: [T-SMALL-CORANK, T-SKEW-COEFFICIENT, L-LINEAR-STABLE-IMAGE, R-MIDDLE-DENSITY, L-ROOTED-THINNING, C-KERNEL-BOXES]
---

# A coefficient below one ninth

[Route](main-kernel.md) · Uses [T-SMALL-CORANK](thm-small-corank.md), [T-SKEW-COEFFICIENT](thm-skew-coefficient.md), [L-LINEAR-STABLE-IMAGE](lem-linear-stable-image.md), [R-MIDDLE-DENSITY](cor-middle-density.md), [L-ROOTED-THINNING](lem-rooted-thinning.md), [C-KERNEL-BOXES](calc-kernel-boxes.md)

<a id="global-kernel-coefficient"></a>

**Theorem VIII.** For complete synchronizing automata over arbitrary
finite alphabets,
$$
                      \limsup_{n\to\infty} R_n/n^3<1/9 .              \tag{T15}
$$

*Proof.* It suffices to exclude a strongly connected sequence with
limiting cubic ratio at least $1/9$, by the sink component reduction
of [Theorem 5](thm-skew-coefficient.md). Extract all the profiles and ranks above on that
sequence. We have $m\ge\alpha>0$, and $c>0$ by the
[multiscale matching theorem](thm-small-corank.md#direct-attack-multiscale-merge-graphs).
By [(I6)](thm-single-jump.md) there is a regular time with $0<f(t)<m$. Hence [(T8)](lem-linear-stable-image.md)
and [(T9)](lem-linear-stable-image.md) are available.

We integrate the rank gaps as in [Theorem 5](thm-skew-coefficient.md). Only the interval
$0<s<\alpha$ contributes at cubic scale, since a minimizing word
reaches $(\alpha+o(1))n$ points in $o(n^3)$ letters. On this
interval we can use $G_c(s)$ and all bounds $\kappa_j$ with $js>m$
from [(T1)](lem-tuple-gaps.md). A finite number of endpoints is immaterial.

## Ranks outside the middle range

The integral up to $m/3$ is bounded by
$$
                    \int_0^{m/3}(1/2-s)\,ds
                        =\frac19-\frac{c(1+c)}{18}.                 \tag{T16}
$$
This excludes $\alpha\le m/3$.

Suppose $\alpha>m/2$. If $b_*\ge2m$, the integral up to $m/2$
and the part above it sum to at most
$$
                  \frac{1-c^2}{8}+\frac m2(1/2-m)
                       =\frac m2-\frac{5m^2}8\le1/10
$$
by [(T9)](lem-linear-stable-image.md). Otherwise the contribution above $m/2$ is at most
$$
      (\alpha-m/2)\kappa\le
           (b_*-m)(1-b_*)^2/4\le c^3/27 ,
$$
by [(T8)](lem-linear-stable-image.md), [(T9)](lem-linear-stable-image.md) and maximization on $m\le b_*\le1$.
On $(m/3,m/2)$ use $\kappa_3\le2\kappa\le c^2$ from [(T6)](prop-prune-neighbours.md).
Adding to (T16) gives at most
$$
                 \frac19+\frac{c(-3+6c-7c^2)}{54}<\frac19 .
$$

We are left with $m/3<\alpha\le m/2$. Integrating the linear part
of [(S6)](thm-compression-profile.md) up to $m/2$ gives $(1-c^2-c(1-2c)_+^2)/8$.
For $1/5\le c\le1/2$ the subtracted quantity
$c-3c^2+4c^3$ increases from $14/125>1/9$, and for $c\ge1/2$
the term $c^2$ suffices. Hence $0<c<1/5$.

## The cost of repeated removal

We normalize the rank by $m$ and set
$$
 a=\alpha/m=(1+\rho)/3,\qquad 0<\rho\le1/2,\qquad
 L=\kappa_3,\qquad g=c^2+(1-c^2)(1-2a)/2 .
$$
Here $g$ is the linear upper bound on $G_c(\alpha)$.
For any fixed $j$,
$$
                   \kappa_{j+1}\le 2\kappa_j+g.                     \tag{T17}
$$
Indeed if the gap exceeds $g$, choose a regular $h$ between them.
By [(T2)](lem-tuple-gaps.md), $f(h)>m-2\alpha$. Using [Proposition V](prop-prune-neighbours.md) once on $A$
leaves density at most $m-f(h)<2\alpha$ at cost at most
$(\kappa_j+\epsilon)n^2+o(n^2)$. Pass to limiting length and size
and apply [(T7)](prop-prune-neighbours.md). This gives $D_*\le\kappa_j+\epsilon+g$ for every
$\epsilon>0$. The smaller-gap case is immediate. In particular
$L\le2k+g\le1/6+11c^2/6<1/4$ and $\kappa_4\le2L+g$.

For $i\ge1$ define
$$
    F_i=2(L-(i+2)k)_+,\qquad
    B_0=1,\qquad B_i=B_{i-1}-P_1(B_{i-1},F_i).
$$
For every fixed $i\ge0$ we have
$$
 \begin{aligned}
    B_i&\ge a,\\
    4\rho(L-(i+3)k)_+^3&\le 3k(B_i-a),\\
    B_i<2a&\quad\Longrightarrow\quad \kappa_4\le L+ik+g .
 \end{aligned}                                                       \tag{T18}
$$

Here is the detailed construction. Start at $Y_0=A$ and, at step
$j$ with $F_j>0$, take a regular $h_j$ just below $L-jk$.
On $Y_{j-1}$ select a point of maximum internal degree at $h_j$.
Prepend the word of [Proposition V](prop-prune-neighbours.md) for the gap $\kappa_3-\kappa_2$
to keep that point and remove all but $o(n)$ of its neighbours.
The old word has length at most $((j-1)(k+\epsilon)+o(1))n^2$.
Thus the strict inequality required there holds for $\epsilon$
sufficiently small compared with the slack in $h_j$.
For any fixed number of steps first take limits of the image sizes
and lengths on a subsequence, then let $h_j\uparrow L-jk$ and
$\epsilon\downarrow0$, taking joint subsequential limits again.
After the last positive $F_j$ keep the image unchanged.

Write $b_j$ for the resulting density divided by $m$.
Equation [(T2)](lem-tuple-gaps.md) gives a lower bound $F_j$ for the limiting
$f(h_j)/m$ at positive steps. Indeed [(M5)](lem-rooted-thinning.md) gives at least
$2(L-jk-c^2)/(1-c^2)$ in the limit. By [(M4)](thm-stable-mixing.md) and [(T13)](cor-middle-density.md),
$$
     a\le b_j\le b_{j-1}
                 -\max\{P_1(b_{j-1},F_j),\rho F_j^2\}.
$$
The update using just $P_1$ is nondecreasing in $b_{j-1}$
as in [Lemma 9](lem-rooted-thinning.md), and nonincreasing in $F_j$. Thus $b_i\le B_i$.
If $B_i<2a$, apply [(T7)](prop-prune-neighbours.md) to the actual images in the construction
before sending the slacks to zero. This gives $D_*\le ik+g$.
For the second assertion sum the other loss estimate over the
remaining positive steps. There are finitely many since $k>0$.
Comparison with the integral of a decreasing function gives
$$
 B_i-a\ \ge\ \rho\sum_{j>i} F_j^2
       \ \ge\ 4\rho\int_{i+1}^\infty(L-(x+2)k)_+^2\,dx
       =\frac{4\rho}{3k}(L-(i+3)k)_+^3 .
$$
This proves (T18).

## Completing the integral

On $[0,m/3]$, the linear correction $c(s-c/2)_+$ to (T16)
gives a total saving relative to $1/9$ of
$$
                A(c)=\frac{c(1+c)}{18}
                       +\frac c2(1/3-5c/6)^2.
$$
Write $y=s/m$. On $m/4\le s\le m/2$ the linear bound equals
$1/2+c^2/2-(1-c^2)y\ge1/2-y$. Hence on $(m/4,m/3)$ the cap
$\kappa_4\le H$ saves at least the additional amount
$$
      S(c,H)=\frac{1-c}{2}
              \left((1/4-H)_+^2-(1/6-H)_+^2\right).
$$
On $(m/3,\alpha)$ bound the integral separately by the constant $L$
and by the linear bound. The smaller upper bound is
$$
     E(c,\rho,L)=\frac{(1-c)\rho}{3}
              \min\left\{L,\frac{1+5c^2-(1-c^2)\rho}{6}\right\}.
$$
It suffices to prove $E<A+S$ for some available $H$.

For $0<c\le0.0003$ use $H=2L+g$, with $g<0.167$.
If $L\le0.006$, then $H<0.179$ and $E\le0.001<S$.
If $L\ge0.006$, (T18) at $i=0$ gives
$4\rho(L-3k)^3\le c^2$, hence $\rho L\le0.251c^2/L^2$
since $3k/L\le0.0000225$. For $L\ge0.022$ this is strictly
less than $c/6$, giving $E<c/18$. For $0.006\le L\le0.022$,
use $H<0.211$ and $E<0.00021<0.00075<S$.

For the remaining compact box use the exact rational calculation
in [check_kernel_bound.py](../scripts/direct_attack/check_kernel_bound.py).
We specify the enclosure for independent reproduction. Start with
$$
     [0.0003,1/5]\times[0,1/2]\times[0,1/4]
$$
in $(c,\rho,L)$. On each box use the following bounds.

1. Bound $k$ from above, $a$ from below, and $g$ from above by
   using the upper endpoint of $c^2$ in its first term and the
   lower endpoints of $c^2,a$ in its second. Discard a violation
   of $L\le2k+g$ using the lower endpoint of $L$.
2. Enclose (T18) through $i=5$ with the lower endpoint of $L$,
   upper bound on $k$ and lower endpoint of $\rho$. Each $F_i$
   is bounded below, so each $B_i$ is bounded above. Discard boxes
   violating either of the first two inequalities. Use the third
   whenever the upper bound on $B_i$ is below twice the lower
   bound on $a$. For $H$ use the minimum of these upper bounds
   on $\kappa_4$ and the upper bound on $2L+g$. Once the next
   lower bound on $F_i$ is zero we may stop the iteration.
3. In $A$ use the lower endpoint of $c$ outside the square and
   the upper one inside. In $S$ use the upper endpoints of $c,H$.
   In $E$ use the upper bound on $1-c$, and the upper endpoints
   of $\rho,L,c^2$ for the remaining factors together. The product
   $\rho(1+5c^2-(1-c^2)\rho)$ increases on $0\le\rho\le1/2$.
   Accept if the upper bound on $E$ is strictly below the sum
   of the two lower bounds. This test can be applied after each
   update of $H$.

Bisect an unresolved box on the coordinate with largest width
after multiplying the three widths by $3,1,4$ respectively, using
the first in a tie. The calculation terminates with $3626$ terminal
boxes, each excluded or satisfying the strict bound. This excludes
the proposed limiting sequence and proves (T15). $\square$

## Review of the integral

[Theorem VIII](#global-kernel-coefficient) integrates the
rank gaps only up to $\alpha$. The cases $\alpha\le m/3$,
$\alpha>m/2$ and $c\ge1/5$ follow from explicit integrals and the
earlier structural bounds. In the remaining range normalize
$a=\alpha/m$ and put $L=\kappa_3$. Removing neighbours using the gap
after $\kappa_2$ with $F_i=2(L-(i+2)k)_+$ and
$B_0=1,\ B_i=B_{i-1}-P_1(B_{i-1},F_i)$ gives
$$
   B_i\ge a,\qquad
   4\rho(L-(i+3)k)_+^3\le3k(B_i-a).
$$
The cubic inequality counts all subsequent steps by an integral.
The first time $B_i<2a$, use $\kappa_4\le L+ik+g$ from (T18).
The range $0<c\le0.0003$ is analytic. The remaining three-parameter
calculation uses exact rational numbers and at most five explicit
updates per box. The strict inequality for the limsup follows by
excluding a sequence attaining a limit at least $1/9$.
