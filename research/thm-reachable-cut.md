---
id: T-REACHABLE-CUT
status: proved
statement: "Under (S3) on stable A of density m=1−c>0 at time j with degree parameter h, put r=m−h, a=min(c,r), b=r−a. The limiting number L of unordered fast pairs per n² reachable together in some Aw is ≤(1−r−cb)/2−(a−h)₊²/8."
requires: [T-STABLE-MIXING, T-FAST-CLOSURE]
---

# Which fast pairs can occur together in an image?

[Route](main-reset.md) · Uses [T-STABLE-MIXING](thm-stable-mixing.md), [T-FAST-CLOSURE](thm-fast-closure.md)

<a id="global-reachable-cut"></a>

Keep the [stable image](thm-compression-profile.md#global-skew-profile) $A=Qv$ of limiting
density $m=1-c>0$. Write $O=Q\setminus A$ and
$$
 \mathcal R(A)=\bigcup_{w\in\Sigma^*}\binom{Aw}{2}.
$$
In particular the two states in a pair use the **same** word, of
arbitrary length. Fix an integer time $j=j_n\ge0$. Suppose (S3)
holds with $b_0=m$, $t=j$ and $h\in[0,m]$, and put
$$
 G=G_j,\quad r=m-h,\quad a=\min(c,r),\quad b=r-a,\quad
 \delta=(a-h)_+.
$$
Pass to a subsequence on which the following limits exist, counting
the cut once and unordered pairs once.
$$
 K=\lim\frac{e_G(A,O)}{n^2},\qquad B=K-cb,\qquad
 L=\lim\frac{|E_j\cap\mathcal R(A)|}{n^2}.
$$
Here $e_G(A,O)$ counts edges from $A$ to $O$. Every vertex belongs to
some $Au$ with $|u|\le n-1$ by strong connectivity. Its degree in $G$
is at least $(r-o(1))n$, so every outside vertex has at least
$(b-o(1))n$ neighbours in $A$. In particular $B\ge0$.

**Theorem 11.** The reachable fast pairs satisfy
$$
 L\ \le\ \frac{1-r-cb}{2}-\frac{\delta^2}{8}.                     \tag{R1}
$$
If $B<\delta^2/4$, write
$\gamma=(\delta-\sqrt{\delta^2-4B})/2$. There are sets
$U\subseteq O$, $V\subseteq A$ with
$$
 |U|\le(\gamma+o(1))n,\qquad |V|\le(m-a+\gamma+o(1))n
$$
such that **every** image $Aw$ is contained in $A\cup U$ or in
$O\cup V$. In this case, writing $q=q(m,h)$ as in (S2), we also have
$$
 L\le \frac{(\gamma+q)^2+(c-a+\gamma+q)^2}{2}
 \qquad(q<m).                                                     \tag{R2}
$$

*Proof.* Sum the degrees inside $A$, the full degrees of vertices of
$O$, and the cut once more. This gives
$2|E(G)|/n^2\ge r+cb+B-o(1)$. For $B\ge\delta^2/4$ this proves (R1).
Assume $B<\delta^2/4$ and fix $\gamma<z<\delta/2$, so
$B<z(\delta-z)$. All strict inequalities below have fixed slack
before $z$ decreases to $\gamma$.

For $p\in O$ its excess $\deg_G(p,A)/n-b$ is at least $-o(1)$,
uniformly. The sum of these excesses on any subset of $O$, divided
by $n$, is at most $B+o(1)$. Define
$$
 U=\{p\in O:\deg_G(p,A)/n\ge r-z\},\qquad
 V=\{p\in A:\deg_G(p,O)/n\ge\delta-z\}.
$$
Thus $\limsup |U|/n\le B/(a-z)<z$. A short image $Y=Au$,
$|u|\le P=\lceil n^{5/4}\rceil$, with $x=|Y\cap O|/n$ satisfies
$$
 x(a-x)\le B+o(1),                                                \tag{R3}
$$
since every vertex in $Y\cap O$ has at least $(r-x-o(1))n$
neighbours in $Y\cap A$. Consequently $x<z$ or $x>a-z$,
uniformly away from the endpoints. In the first case $Y\subseteq
A\cup U$. In the second case each vertex of $Y\cap A$ has degree
into $O$ at least $(x-h-o(1))n$, so $Y\subseteq O\cup V$.
There is a short image of the second kind, since $|U|<|O|$ and the
short images cover $Q$.

We prove $\limsup|V|/n<m-a+z$ and exhibit a large subset of $A$
with little incidence to $O$. If $c\ge r$, then $a=r$, $b=0$ and
$\limsup |V|/n\le B/(\delta-z)<z$, with total cut density $B$.
If $c<r$, then $a=c$ and $b=r-c$. Fix a short image $Y$ of the
second kind, and put $e=c-x$, taking limits along a further
subsequence. Thus $0\le e<z$. Each vertex in $Y\cap O$ uses at least
$(b+e-o(1))n$ neighbours in $Y\cap A$. Hence
$$
 e_G(Y\cap O,A\setminus Y)/n^2\le B-(c-e)e+o(1).
$$
Every vertex of $V\setminus Y$ needs at least
$(\delta-z-e-o(1))n$ neighbours there, with $\delta-z-e>0$.
Since
$$
 B-(c-e)e < (z-e)(\delta-z-e)
$$
by $B<z(\delta-z)$ and $c\ge\delta$, this gives
$\limsup|V\setminus Y|/n<z-e$. Adding $|Y\cap A|/n\to m-c+e$
proves the asserted bound on $V$. The argument applies on every
subsequence attaining its upper limit.

**Propagation to all lengths.** Use the monotone closures from
[Theorem 3](thm-fast-closure.md#global-skew-closure) with input threshold
$D=\lfloor(r-\eta)n\rfloor$ for sufficiently small fixed $\eta>0$.
The spectral packing and simultaneous stabilization there use just
the uniform degree margin of short images over $D$ and their
$o(n)$ losses. Each new vertex has at least $D-o(n)$ distinct
earlier neighbours in $G$. Starting inside $A\cup U$, an added
outside vertex has at least $D-|U|-o(n)>(r-z)n$ neighbours in $A$,
so it belongs to $U$. Starting inside $O\cup V$, an added vertex
of $A$ has at least $D-|V|-o(n)>(\delta-z)n$ neighbours in $O$,
so it belongs to $V$. The strict bounds on the two sizes allow a
common $\eta$. Every long image lies in one of the stabilized
closures. Letting $z\downarrow\gamma$ sufficiently slowly gives the
two claimed size bounds.

In particular the rectangle $(A\setminus V)\times(O\setminus U)$
is disjoint from $\mathcal R(A)$. Choose $(a-z+o(1))n$ vertices
of $A\setminus V$ and $(c-z+o(1))n$ of $O\setminus U$. The slow
edge density between them is at most $B+o(1)$. For $c\ge r$ use
the whole cut. For $c<r$ use $Y\cap A\subseteq V$ and the bound
on $e_G(Y\cap O,A\setminus Y)$, adding at most $e(c-z)+o(1)$
for the remaining outside points. Thus at least
$(a-z)(c-z)-B-o(1)$ in fast pair density can be subtracted from
the global count. The total saving in (R1) is at least
$$
 (a-z)(c-z)-B/2\ge(\delta-z)^2-B/2\ge\delta^2/8 .
$$

For (R2) take $\eta$ also small enough that $q+2\eta<m$ and use
the forms of Theorem 3 in dimension
$d=\lfloor(m-q-2\eta)n\rfloor$. Since $q\ge h$, $D-o(n)\ge d$.
Run the final span argument separately on each ground set $A\cup U$
and $O\cup V$. The seed and all witnesses among earlier neighbours
lie in that ground set. On $M$ vertices the relation dimension is
$\binom{M-d}{2}$, with one independent relation per fast pair in
the associated closures. Both ground sets contain a short image.
Sum the bounds, then let $\eta\downarrow0$ and $z\downarrow\gamma$.
This proves (R2). $\square$

**First positive density.** Suppose $0<c\le m$, $f(t)=0$ at
a continuity point $t>0$, and some positive-density sets have
$\liminf\tau(S)/n^2>t$. Take $j=\lfloor tn^2\rfloor$, $h=0$.
Lifting neighbours to $A$ gives (S3), and the last distinct pairs
in the proof of (S6) give $t\le L$. Thus
$$
 \liminf\frac{e_{G_j}(A,O)}{n^2}
 \ \ge\ c(m-c)+u(c-u),\qquad u=\min(\sqrt t,c/2).                 \tag{R4}
$$
Indeed, take a subsequence attaining the lower limit. For
$B<c^2/4$, (R2) reads $t\le\gamma^2$ and
$B=\gamma(c-\gamma)$. For $B\ge c^2/4$ use $u\le c/2$.
In particular $e_{G_j}(A,O)/n^2\to c(m-c)$ forces $L=0$ by
(R2), even without the assumption on $S$.

Consequently a sequence with $0<c\le 1/2$ has reset time $o(n^3)$
if the cut densities tend to $c(m-c)$ at continuity points
arbitrarily close to zero. Indeed a cubic subsequence would give
a positive-density slow set, and the
[multiscale matching argument](thm-small-corank.md#direct-attack-multiscale-merge-graphs)
would force $f$ to vanish throughout an initial interval, contrary
to (R4) at a fixed point of that interval. The case $c=0$ follows
directly from the same matching argument.
