---
id: T-STABLE-MIXING
status: proved
statement: "On the stable image A of density m>0 in (S5), at a positive continuity time of normalized fast degree f, subsets U,V of densities x,y satisfy liminf e(U,V)/n²≥p(x+y+f−m−p) for 0≤p≤min(x,y,f), counting ordered incidences."
requires: [T-COMPRESSION-PROFILE]
---

# Mixing estimates on a stable image

[Route](main-reset.md) · Uses [T-COMPRESSION-PROFILE](thm-compression-profile.md)

<a id="global-pollard"></a>

We retain $A=Qv$, $|v|=o(n^2)$, $|A|/n\to m>0$ from [(S5)](thm-compression-profile.md).
The estimates below use original letters, including the cost of $v$
on each return. Write $H_t=E_{\lfloor tn^2\rfloor}[A]$.
We extract a monotone limit $f(t)$ of $\Delta(H_t)/n$.
At any positive continuity point of $f$, all degrees in $H_t$ are
$(f(t)+o(1))n$, uniformly. To see this, route any $p\in A$ to the
maximizing vertex at the earlier time $\lfloor tn^2\rfloor-n-|v|$
using a return $g=uv$, $|u|\le n-1$. Since $Ag$ misses $o(n)$
vertices, lifting the hit neighbours gives the lower bound.

Fix such a time and write $H=H_t$, $f=f(t)$. Let $H(x,y)$ be the
zero-one adjacency function, zero on the diagonal. Then
$$
 \max_{p\in A}\sum_{q\in A}|H(p,q)-H(pg,qg)|=o(n)                   \tag{M1}
$$
uniformly over the returns, and over products of any bounded number
of them. Indeed, each product misses $o(n)$ points, and the neighbours
of $pg$ at the earlier time with the length of the product subtracted
pull back to neighbours of $p$. The two rows being compared have
$(f+o(1))n$ ones and share at least $(f-o(1))n$ of them.
The same argument works simultaneously at finitely many continuity
points.

## An inequality for two sets

For $U,V\subseteq A$ let $e(U,V)=\sum_{p\in U,q\in V}H(p,q)$ count
ordered incidences, including both orders for internal edges.
The next statement has the form of the
[quantitative Kemperman inequality](https://terrytao.wordpress.com/wp-content/uploads/2012/11/blog-book.pdf)
for connected compact groups. We prove it directly for the graphs
arising here. The role of connectedness is played by the impossibility
of a finite partition permuted by all short returns.

**Theorem 8.** If $|U|/n\to x$, $|V|/n\to y$, and
$0\le p\le\min(x,y,f)$, then
$$
       \liminf_n e(U,V)/n^2\ \ge\ p(x+y+f-m-p).                     \tag{M2}
$$

*Proof.* Take $0<p<f$, with endpoints obtained by continuity or
directly. Maximize the limiting value of
$$
       J(U,V)=p(|U|+|V|)/n-e(U,V)/n^2
$$
over subsequences and pairs with limiting sizes $x,y\ge p$.
The joint set of attainable triples of sizes and incidence density
is compact by diagonal selection. Among maximizers first minimize
$x$, then minimize $y$. By symmetry $y\ge x$.
Suppose the maximum exceeds $p(m-f+p)$. Then $p<x\le y<m$.
Indeed if $x=p$, each vertex in $U$ has at least
$(f+y-m-o(1))n$ neighbours in $V$. If $y=m$, use
$e(U,V)/n^2\to fx$ and $f\ge p$. Fix a sequence attaining the
chosen triple.

For $W\subseteq A$ put $d_W(z)=\sum_{w\in W}H(z,w)/n$.
We use two one-sided degree estimates for $U$ and then for $V$.
Outside $U$ at most $o(n)$ points have
$d_V(z)<p-\epsilon$ for each fixed $\epsilon>0$, since adding
them would improve $J$. Also
$$
 \lim_{\epsilon\downarrow0}\limsup_n
     |\{z\in U:d_V(z)\ge p-\epsilon\}|/n=0.                          \tag{M3}
$$
Otherwise one could remove a fixed small positive fraction on a
subsequence with $\epsilon\to0$, preserving $x\ge p$ and the
maximum while lowering $x$. The same removal argument uses the
second minimization for $V$. These estimates hold also on every
translate $(Ug,Vg)$ by a bounded product, since (M1) gives
$d_{Wg}(zg)=d_W(z)+o(1)$ uniformly and $g$ loses $o(n)$ points.
In particular all such translates attain the same limiting triple.

Two translates $(U_1,V_1),(U_2,V_2)$ are either equal up to $o(n)$
points in each coordinate or separated in at least one coordinate
by a fixed positive fraction, upon taking limits of intersection
sizes. Indeed
$$
 J(U_1\cap U_2,V_1\cup V_2)+J(U_1\cup U_2,V_1\cap V_2)
                   \ \ge\ J(U_1,V_1)+J(U_2,V_2).
$$
This follows by counting incidences between the two differences with the same index,
or by checking each ordered pair. If both normalized intersections
are at least $p$ in the limit, both new pairs attain the maximum.
The first size minimization gives $|U_1\cap U_2|/n\to x$ and
then the second gives $|V_1\cap V_2|/n\to y$.
Otherwise some symmetric difference has size at least
$(2(x-p)-o(1))n$.

There are boundedly many mutually separated translates on any
subsequence. In fact (M3) and the outside estimate imply that two
such translates have either their $d_U$ columns or their $d_V$
columns at distance at least $\eta n$ in $\ell^1$, for a fixed
$\eta>0$. To see this, in a difference of size at least
$(x-p-o(1))n$ use (M3) at $2\epsilon$ inside and the outside
estimate at $\epsilon$, for sufficiently small fixed $\epsilon$.
The required packing bound now follows from the spectral truncation
in [Theorem 3](thm-fast-closure.md) applied to $H$ and tolerance below $\eta$. The bound
is independent of the fixed number of factors used in each translate.

Choose on a further subsequence a family $(U_i,V_i)$ of largest
possible finite size with pairwise separation, including $(U,V)$.
One may maximize over all further subsequences, allowing each
translate a bounded number of factors. Every short return sends
this family into itself up to $o(n)$ errors, uniformly. Otherwise
a sequence of exceptions would supply a new translate after taking
limits of the intersection sizes. Distinct members stay distinct
since the returns lose $o(n)$ points, so each return acts by a
permutation of the family up to these errors.

For each $z\in A$ form the finite vector
$D(z)=(d_{V_i}(z))_i$. Under a short return its coordinates are
permuted up to a uniform $o(1)$ error, by (M1). Since any $z$ can
be sent to any other point, the sorted vectors all agree up to
$o(1)$. Pass to a limit of one sorted vector. Thus every coordinate
at every vertex lies within $o(1)$ of a fixed finite list of limiting
values. Round to the nearest distinct value in the list. For large
$n$, every short return permutes coordinates of the rounded vectors
**exactly**. At least two vectors occur, since by (M3) the original
$d_V$ is below $p$ by a fixed amount on a positive fraction, and
is at least $p-o(1)$ on most of the complement of $U$.
The classes of equal rounded vectors give a nontrivial partition
permuted by all returns. The linear span argument of [(S5)](thm-compression-profile.md) excludes
it. This proves (M2). $\square$

**Corollary.** If $|U|/n\to b>0$ then the maximum degree in $H[U]$
divided by $n$ has lower limit at least
$$
  P_m(b,f)=
  \begin{cases}
     0 & b\le(m-f)/2,\\
     (b-(m-f)/2)^2/b & (m-f)/2\le b\le(m+f)/2,\\
     f(2b-m)/b & b\ge(m+f)/2 .
  \end{cases}                                                       \tag{M4}
$$
Indeed use $V=U$ and optimize over $p$. In particular, for $f>0$
even a set with $o(n^2)$ internal edges has size at most
$((m-f)/2+o(1))n$. This applies also to sequences of sets depending
on the graphs.

## From stable images to positive density

[Theorems 3 and 4](thm-fast-closure.md#global-skew-closure) bound the cost of
compressing a set of limiting density $s$ by $G_c(s)n^2+o(n^2)$.
The closure argument recovers pair functionals from slow edges,
counts reachable fast edges through the dimension of the relations,
and uses the last distinct pairs on a shortest merger. In [(T2)](lem-tuple-gaps.md)
the same two counts on a slow pair from $A$ give $t\le J_c(f(t))$
when $f(t)<m$. In particular $\kappa\le c^2/2$.

The [multiscale matching theorem](thm-small-corank.md#direct-attack-multiscale-merge-graphs)
shows that $\kappa=0$ suffices for subcubic reset. A cubic example
must have $0<c<1$, $\alpha>0$ and $\kappa>0$. In this case there
is a fixed initial interval on which $H_t$ has $o(n^2)$ edges
while the whole pair graph has at least $\lfloor tn^2\rfloor$ fast
edges. They can occur outside $A$ or in different images.

At a regular time, every return $uv$ with $|u|<n$ preserves every
row of the adjacency matrix of $H_t$ up to $o(n)$ entries, uniformly.
Such returns are transitive. An exact nontrivial partition permuted
by all of them is impossible by the span argument of [(S5)](thm-compression-profile.md).
[Theorem 8](#global-pollard) uses these facts, extremal
intersections and spectral truncation to give, for sizes $xn,yn$
up to lower-order terms and ordered incidences $e$,
$$
       \liminf e(U,V)/n^2\ge p(x+y+f-m-p),
                    \qquad 0\le p\le\min(x,y,f).
$$
The internal maximum degree bound is $P_m$ in (M4).
