---
id: T-CUBIC-SLOPE
status: proved
statement: "On extracted strongly connected synchronizing sequences with rt/n³→τ>0, let A(t) be the right-continuous limiting minimum rank density at tn³, A(0)=α. Then G=(2A/α−1)₊ satisfies G(x+y)≤G(x)G(y) for x,y≥0. The limit λ=lim_{t↓0}(α−A(t))/t exists in [2,∞), is finite, and A(t)≤α(1+exp(−2λt/α))/2. In particular sup_{t>0}(α−A(t))/t<∞."
requires: [D-RESET-SCALES, L-STABLE-COUPLING]
---

# A finite initial slope at cubic length

[Route](main-rank-ratios.md) · Uses [D-RESET-SCALES](def-reset-scales.md) and [L-STABLE-COUPLING](lem-stable-coupling.md)

Let $r(j)$ be the minimum rank through $j$ original letters.
Extract the monotone limit of $r(\lfloor tn^3\rfloor)/n$ at
continuity points on $t>0$, and take its right-continuous
version $A$. Its right limit at zero is the [minimum
subcubic rank density](def-reset-scales.md) $\alpha$. Indeed
every subcubic word has asymptotic lower rank density at
least this limit, and decreasing the positive continuity
times sufficiently slowly attains it. The pair bound gives
$\alpha\ge2\tau>0$. Set $A(0)=\alpha$, even when the
empty word has a different rank density.

## Comparing two positive times

Choose $X=Qa$ with $|a|=o(n^3)$ and $|X|/n\to\alpha$.
For every set $S$ of positive size there is a law on words
$v$ of length $o(n^3)$, ending in $a$, with
$$
       \mathbb E\,\mathbf1_S M_v
           =\frac{|S|}{|X|}\mathbf1_X+e,\qquad \|e\|_1=o(n).      \tag{1}
$$
Use [stable coupling](lem-stable-coupling.md) with
$n\mathbf1_S/|S|$ and $T=\lceil n\log(2n)\rceil$, then
rescale. The missing count in each return is $o(n)$
uniformly because $2|a|+T\Delta=o(n^3)$.

Take $x,y>0$ with $x,y,x+y$ continuity points. Use $S=Qb$
and a word $u$ attaining the minima at $x,y$ respectively,
with times in units of $n^3$. The number $R=|Xu|$ satisfies
$R/n\to A(y)$ by squeezing between the minima at the lengths
$\lfloor yn^3\rfloor$ and $\lfloor yn^3\rfloor+|a|$.
For a fibre of $u$ having one point in $X$, its probability
of being occupied by $Sv$ is at most the expected input count
in (1). Every other nonempty fibre on $X$ contributes at most
one. There are at least $[2R-|X|]_+$ singleton fibres on $X$.
Using the word $bvu$ and summing the errors gives
$$
 A(x+y)\le A(y)-
       [2A(y)-\alpha]_+\big(1-A(x)/\alpha\big).                  \tag{2}
$$
Equivalently the finite estimate before passage to the
limit subtracts $[2R-|X|]_+(1-|S|/|X|)_+$ from $R$, with
error at most $\|e\|_1$. One can use the full histogram
instead, bounding a fibre of size $j$ on $X$ by
$\min(1,j|S|/|X|)$ before the same total error.

Take $x',y'$ decreasing to $x,y$ and avoid the countably
many discontinuities at the two arguments and their sum.
This proves (2) for all $x,y\ge0$. When both densities
exceed $\alpha/2$, rearrange (2) and take positive parts
to obtain
$$
 G(x+y)\le G(x)G(y),\qquad G(t)=[2A(t)/\alpha-1]_+ .             \tag{3}
$$
When either density is smaller or equal, monotonicity gives
the same inequality.

## The derivative at zero

For $G(s)>0$, put $f(s)=-\log G(s)$. For $0<t<s$,
(3) gives $f(s)\ge\lfloor s/t\rfloor f(t)$. Therefore
$$
 \limsup_{t\downarrow0} f(t)/t
     \le \inf_{s>0,\ G(s)>0}f(s)/s
     \le \liminf_{t\downarrow0} f(t)/t .
$$
The infimum is finite by right continuity at zero. Since
$1-G(t)\sim f(t)$ as $t\downarrow0$ whenever $f(t)>0$,
the asserted slope exists with value $\lambda$ equal to
$\alpha/2$ times this infimum. Starting from $X$, each
remaining rank drop costs at most $\binom n2$ letters.
Thus $A(t)\le[\alpha-2t]_+$, which gives $\lambda\ge2$.
The infimum formula implies the exponential upper bound,
also where $G=0$. Finiteness of the supremum of the secant
slopes follows near zero from the derivative and away from
zero from $0\le A\le\alpha$. $\square$

The inverse cost function in [rank interpolation](thm-rank-interpolation.md)
is Lipschitz by the pair bound. Here (3) also bounds how
quickly the density itself can decrease at the origin.
Positive times can have jumps. The finite initial slope
permits [one fixed price](cor-cubic-price.md) at the
subcubic minimum.
