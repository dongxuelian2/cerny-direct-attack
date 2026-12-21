---
id: T-RANK-WINDOW-COMPARISON
status: proved
statement: "Under strongly connected cubic delay with the profile of T-INTEGER-RATIOS, let q≤3, q>2+γ, be a continuity point if q<3, and set A=R(q) for q<3 or A=α for q=3. At continuity points 1+γ<p,s<q−1, let r be the right endpoint of the plateau at p, d=1−r+p, k=R(s)/A. Then k≥3 and s+e_{k−2}d≥q−1, where e₁=1, e₂=2 and eⱼ=2j−7/3 for j≥3."
requires: [T-INTEGER-RATIOS, T-RANK-LOSS, L-EQUAL-FIBRE-MASS, P-INVERSE-MASS, L-STABLE-COUPLING, T-SIMULTANEOUS-THINNING, L-TRIPLE-NECESSITY, T-OUTPUT-LIFETIMES]
---

# Comparing rank intervals at three different lengths

[Route](main-rank-ratios.md) · Uses [T-INTEGER-RATIOS](thm-integer-ratios.md), [T-RANK-LOSS](thm-rank-loss.md), [L-EQUAL-FIBRE-MASS](lem-equal-fibre-mass.md), [P-INVERSE-MASS](prop-inverse-mass.md), [L-STABLE-COUPLING](lem-stable-coupling.md), [T-SIMULTANEOUS-THINNING](thm-simultaneous-thinning.md), [L-TRIPLE-NECESSITY](lem-triple-necessity.md) and [T-OUTPUT-LIFETIMES](thm-output-lifetimes.md)

The first length $n^p$ supplies a row with few exceptions.
The second length $n^s$ controls how few outputs a target can
have. The two lengths may be in different intervals, in either
order. The third scale supplies the target and fixes its
discrepancy window.

*Proof.* By [(AE1)](thm-integer-ratios.md), $k$ is a positive
integer. Fix a small $\epsilon>0$ and take $H=\lfloor
n^{q-1-\epsilon}\rfloor$ with $p,s<q-1-\epsilon$. Use
[L-EQUAL-FIBRE-MASS](lem-equal-fibre-mass.md) at $A$. There
are a mass-$n$ row $x\ge0$ and a linear number of disjoint
nonempty proper targets $F$ with
$$
           xM_w b_F=1/A+o(1)\qquad(|w|\le H)
$$
uniformly. Indeed apply the common determinant design of
[P-INVERSE-MASS](prop-inverse-mass.md) to the rows $xM_w-x$
through $H$. For a bounded-mass fibre with maximum absolute
discrepancy $D$ the design average of its term in
[(AE6)](lem-equal-fibre-mass.md) is at least $c D^2/(n(1+D))$
for some fixed $c>0$. The expected number exceeding a fixed
positive tolerance is $O(n\lambda H)=o(n)$, since
$\lambda=n^{1-q+o(1)}$. Combine this with (AE3), letting the
tolerance decrease slowly, and choose one partition.

Let $a_i$ attain minimum rank through $n^i$ for $i=p,s$,
$X_i=Qa_i$, $\rho_i=n/|X_i|$. At $p$ apply
[L-STABLE-COUPLING](lem-stable-coupling.md) with
$T=\lceil6n\log(2n)\rceil$. After division by $\rho_p$ it
gives a row $y_p$ supported on $X_p$ in the convex hull of
$xM_z/\rho_p$ through $2n^p$. Here the bound is
$$
             \|y_p-\mathbf1_{X_p}\|_1\le n^{d+o(1)}.
$$
The return length $2n^p+T\Delta$ is at most $4n^p$ for
large $n$, so [T-RANK-LOSS](thm-rank-loss.md) applies up to
the right endpoint $r$. Thus the positive entries of $y_p$
outside at most $n^{d+o(1)}$ exceptions are within
$1/\log(2n)$ of one.

At $s$ apply [T-SIMULTANEOUS-THINNING](thm-simultaneous-thinning.md)
to the calibrated targets with threshold $k+1$ and $a=a_s$.
Indeed $|X_s|M/n=k+o(1)$ with $M=1/A+o(1)$ the uniform
mass upper bound. Thus a word $d_0$ of length
$O(n^s\log(2n))=o(H)$ gives $Y=Qd_0$ on which every test of
every retained target through $H/2$ reads at most $k$ inputs.

By disjointness at least one retained $F$ has bounded size.
It cannot be avoided through $H$. Use
[L-TRIPLE-NECESSITY](lem-triple-necessity.md) on $Y$ to find
a word $w$ of length $O(n+|d_0|)$ merging three distinct
members of $Y$. Append a route $t$ of length at most $\Delta$
from their common output into $F$. The test of $F$ by $wt$
therefore reads at least three inputs, proving $k\ge3$.
These three give just one output. Hence
$$
           u=d_0wt,\qquad |Qu\cap F|\le k-2,
                   \qquad |u|\le n^{s+o(1)} .
$$
In fact one can use the same triple for every calibrated
target and choose only the last route separately.

If $s+e_{k-2}d<q-1$, choose $\epsilon$ small enough at the
start that this sum is below $q-1-\epsilon$. Then
[T-OUTPUT-LIFETIMES](thm-output-lifetimes.md) applies with
$y_p,\rho_p$, $L=2n^p$, $b=\max(n\Delta,|u|)$ and $j=k-2$.
It gives $|Qu\cap F|>k-2$, a contradiction. $\square$

## Consequences below exponent two

Use $q=3$. Throughout the open range $1+\gamma<p<2$,
the ratio $R(p)/\alpha$ is at least three at continuity
points. This also follows from the stronger
[occupancy inequality](thm-third-capacity.md).
If the ratio is three, four or five, no proper divisor
of it is at least three. Thus it stays constant up to two,
$d\le p-1$, and the inequality with $s=p$ gives
$$
\begin{array}{lll}
 R(p)/\alpha=3 &\Longrightarrow& p\ge 3/2,\\
 R(p)/\alpha=4 &\Longrightarrow& p\ge 4/3,\\
 R(p)/\alpha=5 &\Longrightarrow& p\ge 17/14.
\end{array}
$$
In particular the lower bounds at continuity points are four
below $3/2$, five below $4/3$ and six below $17/14$. Compare
[the earlier bounds](thm-fourth-hit.md). More generally any
prime ratio $k\ge5$ requires $p\ge1+3/(6k-16)$.

When $\gamma=0$, the strict early drop of
[R-EARLY-RANK-DROP](cor-early-rank-drop.md) thus first
permits a change from six to three. For a profile with this
single change in $(1,2)$ at $r_0\ge3/2$, taking $p\downarrow1$
and $s\downarrow r_0$ from above still gives the equality
$r_0+(2-r_0)=2$. The inequality alone leaves that case open. The later
[residue comparison](thm-residue-windows.md) excludes it
by charging mergers over a longer window.
