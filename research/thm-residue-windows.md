---
id: T-RESIDUE-WINDOWS
status: proved
statement: "Under strongly connected cubic delay take q,A as in T-RANK-WINDOW-COMPARISON. For continuity points 1+γ<p,s<q−1 of R, also of B at s, let r be the right endpoint of the rank interval at p, d=1−r+p, K=R(s)/A, k=R(s)/B(s), j=1+⌊(K−k)/2⌋. For j≥2 one has s+eⱼd≥q−1+min(d/2,q−1−p), with e₂=2 and eⱼ=2j−7/3 for j≥3. In particular s+(eⱼ−1/2)d≥q−1 when p≤s or K<3k."
requires: [R-CAPACITY-WINDOWS, T-RANK-LOSS, T-OUTPUT-CAPACITY, T-BOUNDED-RESIDUES, T-SIMULTANEOUS-THINNING, L-STABLE-COUPLING, L-SUFFIX-DOMINATION, L-DIAMETER-PROTECTION, T-OUTPUT-LIFETIMES, R-LINEAR-TWO-OUTPUTS, T-LINEAR-DISCREPANCY, T-INTEGER-RATIOS]
---

# A lower cost for the last two outputs

[Route](main-rank-ratios.md) · Uses [R-CAPACITY-WINDOWS](cor-capacity-windows.md), [T-RANK-LOSS](thm-rank-loss.md), [T-OUTPUT-CAPACITY](thm-output-capacity.md), [T-BOUNDED-RESIDUES](thm-bounded-residues.md), [T-SIMULTANEOUS-THINNING](thm-simultaneous-thinning.md), [L-STABLE-COUPLING](lem-stable-coupling.md), [L-SUFFIX-DOMINATION](lem-suffix-domination.md), [L-DIAMETER-PROTECTION](lem-diameter-protection.md), [T-OUTPUT-LIFETIMES](thm-output-lifetimes.md), [R-LINEAR-TWO-OUTPUTS](cor-linear-two-outputs.md), [T-LINEAR-DISCREPANCY](thm-linear-discrepancy.md) and [T-INTEGER-RATIOS](thm-integer-ratios.md)

Write $Q_0=q-1$. For $K-k\le3$, in particular for $K\le6$,
we obtain $3d\ge2(Q_0-s)$. The early rank interval used to
control the errors may lie on either side of the interval
at $s$. No prior width assumption on the terminal interval
at $q$ is needed.

## The terminal interval under a contrary assumption

*Proof.* Denote the exponents of
[R-CAPACITY-WINDOWS](cor-capacity-windows.md) by $e_i$.
That result gives $K\ge k\ge3$ and handles $j=1$.
Suppose $j\ge2$ and the first inequality fails. Then $d>0$.
Choose $a$ with
$$
         0<a<\min(d/2,Q_0-p),\qquad s+e_jd<Q_0+a.                  \tag{1}
$$
Put $c=\lfloor j/2\rfloor$ and $l=s+1+e_c d$.
The formulas give $e_j-e_c\ge1$, so $l<q-a$.

We claim $R=A$ on $(\max(l,1+p),q)$. At a continuity
point $q'$ in this interval with $R(q')>A$, the ratio
$R(q')/A$ is an integer at least two by
[T-INTEGER-RATIOS](thm-integer-ratios.md). Apply
[R-CAPACITY-WINDOWS](cor-capacity-windows.md) with $q'$ in
place of $q$, at the same $p,s$. This gives
$K'=R(s)/R(q')\ge k$, and
$$
                K'-k\le (K-2k)/2\le j-2,\qquad
                       1+\lfloor(K'-k)/2\rfloor\le c .
$$
Hence $q'-1\le s+e_c d$, a contradiction. This proves
the claim by monotonicity. In particular $q-a$ is strictly
inside that interval.

## Two calibration windows

Write
$$
     s_i=s+(e_j-e_i)d\quad(2\le i\le j),\qquad s_2=s+(e_j-2)d .
$$
By (1) we have $s_2+d+a<Q_0$ and can choose $b$ with
$$
                         s_2+d-a<b<Q_0-d.                         \tag{2}
$$
Choose a sufficiently small fixed $\eta>0$, and use
$H_0=\lfloor n^{Q_0-\eta}\rfloor$ and
$H=\lfloor n^{Q_0-a-\eta}\rfloor$. In particular
$$
        \max(p,s_2+d)<Q_0-a-\eta,\qquad b+d<Q_0-\eta .
$$
By [T-LINEAR-DISCREPANCY](thm-linear-discrepancy.md)
there is a mass-$n$ row $x\ge0$ and a bounded nonempty
target $F$ such that for a common centre $m\to1/A$,
$$
 |xM_w b_F-m|\le
 \begin{cases}
 o(1)&|w|\le H_0,\\
 o(n^{-a})&|w|\le H .
 \end{cases}                                                     \tag{3}
$$
Use a reference exponent strictly between $\max(l,1+p)$
and $q-a$ and price exponent $1-q+\epsilon$ with $\epsilon$
smaller than both $\eta$ and the remaining gap to $q-a$.
This makes the smoothing width $o(n^{-a})$.

Start at a rank minimizer through $n^p$. Apply
[T-SIMULTANEOUS-THINNING](thm-simultaneous-thinning.md)
for $F$ through $H_0$ at threshold $1+R(p)/A$. This gives
$X=Qd_0$ with $|d_0|\le n^{p+o(1)}$ on which each inverse
of $F$ through $H_0/2$ has at most $R(p)/A$ points. Put
$\rho=n/|X|$. Apply [L-STABLE-COUPLING](lem-stable-coupling.md)
to this image with $T=\lceil6n\log(2n)\rceil$.
After division by $\rho$ this gives a row $y$ on $X$
in the convex hull of $xM_z/\rho$ through $n^{p+o(1)}$
with
$$
             D=\sum_i\operatorname{dist}(y_i,\mathbb Z)
                   \le\|y-\mathbf1_X\|_1\le n^{d+o(1)} .          \tag{4}
$$
Indeed the return loss is bounded by the difference of the
ranks at $n^p$ and $2|d_0|+T\Delta+n^p$, using
[T-RANK-LOSS](thm-rank-loss.md) on the interval at $p$.
Outside at most $n^{d+o(1)}$ exceptional inputs the positive
entries of $y$ are within $1/\log(2n)$ of one.

The value $m/\rho$ is within $O(n^{-a})$ of a positive
integer. The inputs at distance more than $n^{-a}$ from
integers number at most $Dn^a=o(n)$, since
$s_2+d+a<Q_0\le2$. Apply [(Q1)](lem-suffix-domination.md)
to $x$ and their indicator with $T=n$. Some suffix of
length at most $n\Delta$ misses $F$ on these inputs, since
the expected number of hits is $o(1)$. If there are none,
take the empty suffix. This test on $X$ reads a bounded
number of entries, each within $n^{-a}$ of an integer.
Use (3) on the mixture, with $n\Delta=o(n^p)$.

## Reducing to two outputs

By [T-OUTPUT-CAPACITY](thm-output-capacity.md), some word
$u_j$ of length at most $n^{s+o(1)}$ has $|Qu_j\cap F|\le j$.
Indeed failure at any fixed slightly larger exponent in the
same two intervals would force at least $j+1$ unavoidable
outputs on an intervening constant interval of the minimum
count, contradicting $K<k+2j$. As usual one can argue on
every further subsequence and let the excess exponent
decrease slowly.

For $i=j,j-1,\ldots,3$ suppose we have $u_i$ of length
at most $n^{s_i+o(1)}$ and at most $i$ outputs in $F$.
If there are $i$, some prepending word through
$n^{s_{i-1}+o(1)}$ reduces the count. To see this, first
allow an arbitrarily small fixed excess in the exponent
$s_{i-1}$. If no output is lost by then, every output is
protected by [L-DIAMETER-PROTECTION](lem-diameter-protection.md)
through a fixed fraction of this horizon. The required
atom bound follows by routing into $F$ and using (3).
The row $y$ reads $m/\rho+o(1)$ throughout that shorter
horizon. Apply [R-LINEAR-TWO-OUTPUTS](cor-linear-two-outputs.md)
with $v=u_i$, empty $t$ and the exceptions from (4).
For $i=3$ its cost exponent is at most $s_i+5d/3$,
and for $i>3$ at most $s_i+2d$, up to $o(1)$. In each
case this is $s_{i-1}+o(1)$, a contradiction with the
fixed excess. Let the excess decrease slowly. Prepend
the reducing word, or keep $u_i$ if the count is already
smaller. This gives $u_{i-1}$.

## The last two outputs

Write $u=u_2$. The count in $F$ is positive by (3).
If it is one or if some $|w|\le n^b$ omits one of two
outputs from $Qwu$, use [T-OUTPUT-LIFETIMES](thm-output-lifetimes.md)
at one output with the resulting word and horizon $H_0$.
This is impossible by $b+d<Q_0-\eta$ and (4).

Both outputs are therefore protected through $B=\Omega(n^b)$
on $Qu$ by [L-DIAMETER-PROTECTION](lem-diameter-protection.md).
Put $P=u^{-1}F$, $v=t=u$. The target $P$ is nonempty and
proper since $|Qu|$ has positive limiting lower density.
By (3) the row $y$ reads the same positive integer within
$O(n^{-a})$ on every inverse of $P$ through $H/2$, with
the count bound from the thinning step. Apply
[T-BOUNDED-RESIDUES](thm-bounded-residues.md). Its costs obey
$$
 \begin{aligned}
 (1+D)(2n+2|u|)&\le n^{s_2+d+o(1)}=o(H),\\
 (1+n^{-a}D)(2n+2|u|)&\le n^{s_2+d-a+o(1)}=o(B)
 \end{aligned}
$$
by (1) and (2). This contradiction proves the first inequality.

If $K<3k$, then $r\le s+1$. Indeed $R(p)\ge3A$ by the
comparison at $p$ (or by approaching it at common continuity
points), so $r\le q$. If $s+1<r$, choose a continuity point
$q'$ between them. Then $R(q')\ge R(p)$ and applying
[R-CAPACITY-WINDOWS](cor-capacity-windows.md) with $s$ as
both arguments yields $k\le R(s)/R(q')\le K/3$, impossible.
Thus $p=r-1+d\le s+d$. This bound also holds when $p\le s$.
If $Q_0-p<d/2$ we now have $Q_0<s+3d/2$, enough for
the claimed special case. Otherwise the first inequality
already gives that case. $\square$
