---
id: T-REACHABLE-COEFFICIENT
status: computer-assisted
statement: "For the maximum shortest reset length R_n among all complete synchronizing n-state automata over arbitrary finite alphabets, limsup R_n/n³≤17128546621619/144000000000000<0.119."
requires: [T-MIXING-COEFFICIENT, T-REACHABLE-CUT, T-REACHABLE-GROWTH]
---

# Compression profile after excluding unreachable pairs

[Route](main-reset.md) · Uses [T-MIXING-COEFFICIENT](thm-mixing-coefficient.md), [T-REACHABLE-CUT](thm-reachable-cut.md), [T-REACHABLE-GROWTH](thm-reachable-growth.md)

**Later results.** See [the one-ninth bound](thm-one-ninth.md) and [the five-doubling draft](thm-five-doublings.md). The (R8) label below belongs to the reachable-pair proof.

<a id="global-reachable-coefficient"></a>

**Corollary 13.** Over arbitrary finite alphabets the maximum reset
threshold satisfies
$$
 \limsup_{n\to\infty}R_n/n^3
 \le\frac{17128546621619}{144000000000000}<\frac{119}{1000}.      \tag{R8}
$$

*Proof.* In the low-rank integral of [Theorem 10](thm-mixing-coefficient.md#global-mixing-coefficient)
write $x=1-2s/m$. Define
$$
 \begin{aligned}
 \Delta(c,x)&=(\min(c,m(1-x))-mx)_+,\\
 Z(x)&=\frac{\sqrt{x^2+(1-x)^2}-x}{2},\\
 W(c,x)&=\frac{c+mx-m\min(c,m)Z(x)}2,\\
 J(c,x)&=\min\left\{
 \frac{c+mx-c(m(1-x)-c)_+}{2}-\frac{\Delta(c,x)^2}{8},\
 W(c,x),\ \frac{(c+m\min(1,q(1,x)))^2}{2}\right\}.
 \end{aligned}                                                     \tag{R9}
$$
For $s<m/2$, take continuity points $t$ increasing to a positive
subsequential compression limit as in (S6). By (S5) we may use
$h=mx$ in (R1) and (R5), giving the first two branches for the
last distinct pairs. The third comes from (S4) as in (S6).
Thus $J$ replaces $G(c,x)$ in Theorem 10.

All branches are nondecreasing in $x$ and $c$. For the first,
$\Delta$ decreases weakly with $x$. In the region $c\le m(1-x)$,
the derivative in $c$ before subtracting the saving is $c(2-x)$,
and the derivative of the saving is at most $c(1+x)/4$.
In the other region the saving decreases weakly with $c$.
The expressions match on the boundary. For $W$, use that $Z(x)$
is nonincreasing, $0\le Z(x)\le(1-x)/2$, and the derivative of
$(1-c)\min(c,1-c)$ is at most one on both pieces.

There is a corresponding lower bound on $f$. For a continuity
point $0<u<T$, use $h=f(u)$ in (S3) by lifting neighbours,
and use a subsequence supplying the slow sets from Lemma 9.
The same count gives $u\le J(c,f(u)/m)$. Hence every $x$ with
$J(c,x)<u$ gives $f(u)\ge mx$. This strengthens (M5) in the
applications to (M6) and (M9). With a strict inequality the
same lower bound works as the time approaches $u$ from below.

Use the boxes, grid, directed roundings and caps of Theorem 10,
applying step 3 on the wider range $D\le1/2$. Its $j$ is still
a fixed positive integer on each such box. On $[C,D]\times[a,b]$
round $J(D,i/2400)$ up at each right endpoint, forming values $g_i$.
Use the upper square root for $q$ and the lower one for $Z$.
For a required degree at time
$a-jK>0$, take the larger of the old lower bound and
$(1-D)i/2400$ rounded down, with $i$ the largest index satisfying
$g_i<a-jK$ (zero when the set is empty). Monotonicity just proved
and $m\ge 1-D$ justify this choice. The high-rank estimate uses
$j=1$. The [integer calculation](../scripts/direct_attack/check_mixing_bound.py)
gives the largest numerator $82217023783771200$ over
$691200000000000000$, at lower endpoints $C=0.4965$, $a=0.268$.
Reduction of this fraction gives (R8). $\square$
