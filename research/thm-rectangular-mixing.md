---
id: T-RECTANGULAR-MIXING
status: proved
statement: "On stable A of density m>0 let W∈[0,1] have column mass ≥β−o(1) and uniformly o(1) row L¹ change up to a column permutation per short return. With column measure uniform of mass m and rows of mass 1/n, liminf e(U,V)≥p(x+y+β−m−p) for limiting masses x,y and 0≤p≤min(x,y,β)."
requires: [T-STABLE-MIXING]
---

# Mixing for an incidence relation with one transitive side

[Route](main-reset.md) · Uses [T-STABLE-MIXING](thm-stable-mixing.md)

<a id="global-rectangular-mixing"></a>

Use the stable set $A=Qv$ of limiting density $m>0$ and the returns
$g=uv$, $|u|\le n-1$, from [Theorem 8](thm-stable-mixing.md#global-pollard). Give each
row in $A$ mass $1/n$. Let $I=I_n$ be a nonempty finite column set
with uniform measure $\nu$ of total mass $m$, and
$W:A\times I\to[0,1]$. Write $\mu$ for the row measure and
$e(U,V)=\int_{U\times V} W\,d\mu\,d\nu$.

**Theorem 15.** Suppose every column has integral at least
$\beta-o(1)$ and for each return $g$ there is a permutation $\pi_g$
of $I$ with
$$
 \max_{z\in A}\int_I |W(z,i)-W(zg,\pi_g i)|\,d\nu(i)=o(1)           \tag{R12}
$$
uniformly over the returns. If $\mu(U)\to x$, $\nu(V)\to y$, then
$$
 \liminf e(U,V)\ge p(x+y+\beta-m-p)
 \qquad(0\le p\le\min(x,y,\beta)).                                  \tag{R13}
$$
The number of columns can grow arbitrarily fast.

*Proof.* Assume $0<p<\beta\le m$ and put $b=m-\beta+p$.
For $x\ge b$ use the column estimate
$\liminf e(U,V)\ge y(x+\beta-m)$, sufficient since
$(y-p)(x-b)\ge0$. The row integrals agree up to $o(1)$ by (R12)
and routing. Their common lower bound is $\beta-o(1)$ by averaging.
Maximize the limiting value of
$$
 J(U,V)=p(\mu(U)+\nu(V))-e(U,V)
$$
subject to $p\le x\le b$, allowing **all** column sizes. As in
Theorem 8, take subsequences and minimize $x$, then $y$, among
maximizers. Both boundary values give $J\le pb+o(1)$. At $x=p$
use $e(U,V)\ge e(U,I)-\mu(U)\nu(I\setminus V)$, and at $x=b$
use the column estimate for arbitrary $y$. Hence a violation of
(R13) would give $p<x<b$ and a maximum strictly above $pb$.

Translate the maximizing pair by $(g,\pi_g)$ and by any bounded
product of these maps. The return loses $o(n)$ rows, and (R12)
iterates by the triangle inequality, so the limiting triple stays
fixed. For two translates take limits of the intersection sizes.
If the row intersection and union both have limiting sizes in
$[p,b]$, the intersection-union inequality of Theorem 8 for
nonnegative incidences gives two maximizing pairs. The first
minimization forces the two row sets to agree up to mass $o(1)$.
The second, applied to the pair with intersected columns, forces
their column sets to agree up to mass $o(1)$ as well. Otherwise
the row difference in either direction has lower limiting mass
at least $\min(x-p,b-x)>0$.

For $D_V(z)=\int_V W(z,i)\,d\nu(i)$ the outside estimate and (M3)
apply on the row side, since $p<x<b$. In particular separated row
sets force the functions $D_V$ of the two translates to have
$L^1(\mu)$ distance bounded below by a fixed positive constant.
The bounds are uniform by (R12), including for bounded products.
These functions have a bounded packing number at that distance.
Indeed the operator from $L^2(\nu)$ to $L^2(\mu)$ with kernel $W$
has squared Hilbert-Schmidt norm at most $m(m+o(1))$. Keeping its
singular values above a fixed $\eta>0$ gives bounded rank and
operator norm error at most $\eta$. Apply this to indicators of
norm at most $\sqrt m$ and take $\eta$ sufficiently small.

The finite-family argument at the end of Theorem 8 now applies.
In detail, maximize the number of separated translates over
subsequences allowing any bounded number of factors. Every return
permutes this finite family up to vanishing errors in both measures,
since it preserves separation and each further translate must agree
with an existing member. Uniformity follows by choosing a sequence
of exceptions if necessary. For the column sets $V_i$ of the family,
(R12) permutes the coordinates of $(D_{V_i}(z))_i$ up to $o(1)$
uniformly in $z$. Routing and rounding the common limiting sorted
list gives an exact partition permuted by every return. By (M3)
and the outside estimate at $0<x<m$, at least two classes occur.
This contradicts the span argument of (S5). Taking limits in $p$
proves the endpoints. $\square$
