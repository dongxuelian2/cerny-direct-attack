---
id: T-OUTPUT-CAPACITY
status: proved
statement: "On strongly connected synchronizing sequences with positive cubic delay use the rank and capacity profiles R,B of T-CAPACITY-QUANTIZATION. Fix 1+γ<a<b<2 with R and B constant on (a,b), values R₀,B₀. Suppose x≥0 has mass n, xM_w b_F≤M+o(1) through n^b for fixed M and nonempty F⊆Q. If some |u|≤n^a and distinct e₁,…,eⱼ∈Qu∩F satisfy eᵢ∈Qwu for every |w|≤n^b, with j≥1 fixed, then R₀M≥R₀/B₀+2(j−1)."
requires: [T-CAPACITY-QUANTIZATION, T-THIRD-CAPACITY, T-SIMULTANEOUS-THINNING, L-DIAMETER-PROTECTION, L-SUFFIX-DOMINATION]
---

# The cost of keeping several outputs unavoidable

[Route](main-rank-ratios.md) · Uses [T-CAPACITY-QUANTIZATION](thm-capacity-quantization.md), [T-THIRD-CAPACITY](thm-third-capacity.md), [T-SIMULTANEOUS-THINNING](thm-simultaneous-thinning.md), [L-DIAMETER-PROTECTION](lem-diameter-protection.md) and [L-SUFFIX-DOMINATION](lem-suffix-domination.md)

Each unavoidable output needs at least one input. An input
that can supply one of these outputs alone must be isolated
on a long window. At a constant value of the capacity, only
a vanishing fraction of the image can be isolated. Averaging
away this small set makes the cost per additional output two.

## Removing the contribution of singletons

*Proof.* Put $k=R_0/B_0$, an integer at least three. Choose
$$
              a<s<i<l<b,\qquad H=\lfloor n^l\rfloor,
                        \qquad h=\lfloor n^i\rfloor .
$$
Starting at a rank minimizer through $n^s$, use
[T-SIMULTANEOUS-THINNING](thm-simultaneous-thinning.md)
first with $x,F$ at threshold $K+1$, $K=\lfloor R_0M\rfloor$,
then with a mass-$n$ multiple of an optimum for $C(2H)$
and all singletons at threshold $k+1$. Both thresholds have
fixed positive slack by the limits at $s,l$ and monotonicity
of rank. The second image lies in the first. This gives
$Y=Qd$ with $|d|\le n^{s+o(1)}$, $|Y|/n\to R_0$ and
$$
 \mathbf1_Y M_w b_F\le K,\qquad
 \|\mathbf1_Y M_w\|_\infty\le k\qquad (|w|\le H).
$$
The density follows by squeezing between two ranks in the
same interval. Floors at constant multiples of a power are
handled by the same argument for capacity.

Write $P_r=u^{-1}\{e_r\}$. Each test
$Y\cap t^{-1}P_r$ with $|t|\le H/2$ is nonempty by applying
unavoidability to $dt$. Let $S$ consist of every point of
$Y$ that occurs as such a singleton. If the singleton is
$\{y\}$, then $y\in Qwd$ for every $|w|\le H$, since
$Qwd\subseteq Y$ and $Qwdtu$ contains $e_r$. Apply
[L-DIAMETER-PROTECTION](lem-diameter-protection.md) with
$v=d$, mass row $n\mathbf1_Y/|Y|$ and window $H$.
The atom bound is constant and $n\Delta+|d|+h=o(H)$.
Thus each $y\in S$ stays separate from $Y\setminus\{y\}$
through $h$. Consequently
$$
            C(h)\ \ge\ |S|+(|Y|-|S|)/k .
$$
The first term assigns unit weight at every isolated point.
The other points receive $1/k$, feasible by the fibre bound.
Since $B_0=R_0/k$ and $k>1$, this proves $|S|=o(n)$.

## A common row with a lower bound of two

When $S\ne\varnothing$, apply
[(Q1)](lem-suffix-domination.md) with rows
$n\mathbf1_Y/|Y|,\mathbf1_S$ and $T=n$. The resulting
random suffix $v$ has length at most $n\Delta=o(h)$ and
satisfies, simultaneously for all $|w|\le 2h$ and all $r$,
$$
             \mathbb E\,\mathbf1_S M_{vw} b_{P_r}
                         \le 2k|S|/|Y|=o(1).
$$
Indeed on the other side of (Q1) the test followed by $u$
reads a single fibre through $H$. For empty $S$ take $v$
empty. Every realization of $Y\cap(vw)^{-1}P_r$ has at
least two points unless it meets $S$. Hence the row
$z=\mathbb E\,\mathbf1_Y M_v$ has mass $|Y|$ and
$$
      zM_w b_{P_r}\ge2-o(1),\qquad
      \sum_{r=1}^j zM_w b_{P_r}\le K
                                 \qquad (|w|\le2h).
$$
The second bound uses disjointness and the test of $F$ by
$vwu$. In particular $K\ge2j$.

For any word $w'$ through $h$ and any state $q$, append a
route from $q$ into $P_1$ of length at most $\Delta$. The
other $j-1$ tests still read at least $2-o(1)$ each. Thus
$$
             \|zM_{w'}\|_\infty\le K-2(j-1)+o(1).
$$
Scaling this row to unit capacity gives
$B_0\ge R_0/(K-2(j-1))$, as required. $\square$

## Use with minimum output counts

For bounded $|F|$ the minimum of $|Qu\cap F|$ over $|u|\le n^s$
is nonincreasing and integer valued. Along a subsequence it has
a constant limiting value $j$ on each of finitely many open
intervals. If the value is positive on one such interval inside
a common rank and capacity interval, choose $u$ at an interior
power $a$. Every output of $Qu\cap F$ is unavoidable under
prepending through a larger interior power $b$. Otherwise the
minimum at a slightly larger power than $b$ would be smaller.
Use the theorem there whenever the upper bound on $x$ holds.

In particular for the calibrated targets with $M=1/\alpha$,
writing $K=R_0/\alpha$ gives
$$
                 j\le 1+\lfloor(K-k)/2\rfloor
                   \le\lfloor(K-1)/2\rfloor .
$$
The two bounds on $Y$ serve different purposes. Thinning for
$F$ alone need not control how many points can be isolated.
