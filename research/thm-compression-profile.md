---
id: T-COMPRESSION-PROFILE
status: proved
statement: "On a strongly connected synchronizing sequence with defect profile d(t), c=d(0+), m=1−c, sets of limiting density s>0 have limsup τ/n²≤min(g_c(s),(c+q(m,(m−2s)₊))²/2) for m>0, with g_c(s)=1/2−s−c(2s−c)₊/2 below m/2 and c²/2 otherwise."
requires: [D-RESET-PROFILE, T-FAST-CLOSURE]
---

# From a slow set to a degree bound

[Route](main-reset.md) · Uses [D-RESET-PROFILE](def-reset-profile.md), [T-FAST-CLOSURE](thm-fast-closure.md)

<a id="global-skew-profile"></a>

Take a sequence of strongly connected synchronizing automata with
$n\to\infty$. Set $D(j)=\max_{|w|\le j}(n-|Qw|)$.
After passage to a subsequence let
$$
 d(t)=\lim_n D(\lfloor tn^2\rfloor)/n,\qquad
 c=d(0+),\qquad m=1-c .
$$
Here and below a monotone profile is taken at its continuity points.
Indeed, extract on the positive rationals and use the left limits of
the resulting function. Squeezing between rationals gives convergence
at continuity points, including under $o(n^2)$ perturbations of time.
By taking continuity points tending sufficiently slowly to zero one
gets words $v$ of length $o(n^2)$ with $A=Qv$ of size $(m+o(1))n$.
Every word of length $o(n^2)$ has defect at most $(c+o(1))n$, by
comparison with each fixed positive continuity point. In particular
every return $uv$ with $|u|=o(n^2)$ maps $A$ into $A$ missing $o(n)$
points, since its image is $Qvuv$.

We give the degree argument of [Gu, Sections 4–5](https://doi.org/10.5281/zenodo.25196201)
in this notation. Suppose $|S|/n\to s>0$ and
$\liminf\tau(S)/n^2>T>0$. Then $Sv$ has size $|S|$, so $s\le m$.
For $0<t<T$ and $P=\lceil n^{5/4}\rceil$,
$$
  \max_{|u|\le P}\Delta(E_{\lfloor tn^2\rfloor+P}[Au])
       \le ((m-2s)_++o(1))n.                                        \tag{S5}
$$

*Proof.* A violating vertex $y\in Au$ would give every $p\in A$ at
least $((m-2s)_++\gamma)n$ neighbours in $E_{\lfloor t' n^2\rfloor}[A]$
for some fixed $\gamma>0$ and $t<t'<T$, on a further subsequence.
Indeed, route $p$ in at most $n-1$ steps to a preimage of $y$ under
$vu$ and append $vu$. This map sends $A$ into $Au$ missing $o(n)$
points. Lift one preimage of each hit neighbour.
Thus all closed neighbourhoods in $G=G_{\lfloor t' n^2\rfloor}[A]$
have size at most $(\min(m,2s)-\gamma/2)n$.

Choose $t'$ also a continuity point of the subsequential limit of
$\omega(G_{\lfloor t'n^2\rfloor}[A])/n$, where $\omega$ denotes
clique number. Write $\mathcal F$ for the maps induced on $A$ by
$uv$, $|u|\le n-1$, and $\mathcal F_i$ for products of at most $i$
such maps including the identity. For fixed $J$ let $H$ be a maximum
clique on $A$ at time $\lfloor t'n^2\rfloor+J(n+|v|)$. Its size
$k$ satisfies $k\ge |S|$ by $Sv$, and $\omega(G)=k+o(n)$.
Each $Hg$, $g\in\mathcal F_J$, is a clique of size $k$ in $G$,
since any earlier compression would compress $H$ in the allowed time.

We use Hajnal's inequality in the following form. For $r$ cliques of
size $k$ in a graph with clique number $k+\delta$, their intersection
and union have sizes summing to at least $2k-(r-1)\delta$. Indeed,
if $I,U$ are the old intersection and union, and $K$ is the next
clique, $(I\setminus K)\cup(K\cap U)$ is a clique. Its size is at most
$k+\delta$, so the sum decreases by at most $\delta$.

Let $b_i$ be the smallest nonempty intersection size of at most $2^i$
sets $Hg$ with $g\in\mathcal F_i$, $0\le i\le J$. The union in
any such intersection lies in the closed neighbourhood of a common
point. Thus $b_J\ge \gamma n/2-o(n)$ for each fixed $J$.
Take $J\to\infty$ by diagonal selection so this bound holds,
$J(n+|v|)=o(n^2)$ and all the translated cliques retain size $k$.
Since $b_i$ decreases, some $i\le J-2$ has $b_i-b_{i+2}=o(n)$.
Let $B$ realize $b_i$.

For $g\in\mathcal F_2$, $Bg$ is a clique of size $b_i$.
The intersection of the defining cliques translated by $g$ differs
from $Bg$ by $o(n)$ points, since each extra point has at least two
preimages in $A$ and $g$ misses $o(n)$ points. Thus if $Bg,Bg'$
meet, they intersect in at least $b_{i+2}-o(n)=b_i-o(n)$ points.
Meeting is an equivalence relation on these translates, by the
strict half-size overlap. The unions of the classes partition $A$,
since even the $Bf$, $f\in\mathcal F$, cover $A$ by routing.
If there is one block, every vertex of $A$ has at least $b_i-o(n)$
points of $B$ in its closed neighbourhood. Summing over $A$ gives
$|A|(b_i-o(n))\le b_i(m-\gamma/2)n$, impossible.

Every block is covered by its sets $Bf$ with $f\in\mathcal F$.
Each $f'\in\mathcal F$ takes meeting sets of this kind to meeting
sets, and takes disjoint ones to disjoint ones since $f'$ loses
$o(n)$ points and a nonempty overlap has size $b_i-o(n)$.
Hence each $f'$ permutes the blocks. Choose one representative per
block in $X$, and put $W=v^{-1}(B')$ for one block $B'$.
Exactly one element of $X$ goes into $W$ under every word of length
at most $n-1$. This holds for all lengths by linearity. Indeed the
span of the pushforward rows $\mathbf1_X u$ for words of length at
most $j$ starts in dimension one and stabilizes by $n-1$, since
one equality makes the span invariant. The rows in question
annihilate the column $\mathbf1_W-\mathbf1_Q/|X|$. A reset gives count
zero or $|X|\ge2$, a contradiction. $\square$

**Theorem 4 (compression profile).** Along the chosen subsequence
for every $S$ with $|S|/n\to s>0$,
$$
 \limsup\frac{\tau(S)}{n^2}\le
 \min\left\{g_c(s),\frac12\left(c+q(m,(m-2s)_+)\right)^2\right\},
 \quad
 g_c(s)=\begin{cases}
 \frac12-s-\frac c2(2s-c)_+&s<m/2,\\
 c^2/2&s\ge m/2 .
 \end{cases}                                                        \tag{S6}
$$
For $s>m$ the left side is zero, so use this directly when $m=0$.

*Proof.* Pass to a subsequence attaining a positive limit and take
$0<t<T$ below it. On a shortest word compressing $Sv$, follow one
merged pair. With $j$ letters left its merge distance is exactly $j$,
by minimality. The last $\lfloor tn^2\rfloor$ positive distances thus
give distinct edges of $E_{\lfloor tn^2\rfloor}$ inside images $Aw$.
Apply (S5) and Theorem 3, or the trivial pair count if $q\ge m$.
This gives the second bound as $t$ increases to the limit, also
giving $g_c$ when $2s\ge m$.

For $2s<m$ use Gu's count. Each vertex lies in some short $Au$ by
routing, hence has at least $(2s-o(1))n$ neighbours in
$G_{\lfloor tn^2\rfloor}$. Those in $A$ have that many inside $A$.
Each vertex outside $A$ has at least $((2s-c)_+-o(1))n$ neighbours
in $A$. Sum the degrees internal to $A$, the full degrees outside,
and the crossing edges once more. This leaves at most
$(1/2-s-c(2s-c)_+/2+o(1))n^2$ pairs for the distinct edges above.
$\square$
