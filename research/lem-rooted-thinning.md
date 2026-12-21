---
id: L-ROOTED-THINNING
status: proved
statement: "For the stable profile with m>0 let T be the supremal limiting compression time above density m/3, k=c²/2. For fixed j≥1 with jk<T, iteration (M6) yields d((jk)⁺)≥1−B_j and limsup τ(S)/n²≤jk for limiting density above B_j."
requires: [T-STABLE-MIXING, T-FAST-CLOSURE]
---

# A sparse neighbourhood that can be used repeatedly

[Route](main-reset.md) · Uses [T-STABLE-MIXING](thm-stable-mixing.md), [T-FAST-CLOSURE](thm-fast-closure.md)

<a id="global-rooted-thinning"></a>

Let
$$
 T=\sup_{m/3<s\le 1}\limsup_n
          \max_{|S|=\lceil sn\rceil}\tau(S)/n^2,\qquad k=c^2/2.
$$
In this display the supremum is over **fixed** real $s$.
Extract the profiles $d,f$ before defining $T$. In particular, if
$t<T$ we may take a further subsequence with sets of some fixed
limiting size strictly above $m/3$ and compression time above $t n^2$
by a fixed positive multiple of $n^2$. All previously extracted
profile limits persist. For a sequence with limiting size $s>m/3$,
the normalized compression time has upper limit at most $T$, by
using any fixed size strictly between $m/3$ and $s$ and taking subsets.

We first record a lower bound for $f$. For $0<u<T$ put
$$
 \begin{aligned}
 z&=(\sqrt{2u}-c)_+,\qquad
 Q_m(z)=
 \begin{cases}
 z^2/m & 0\le z\le m/4,\\
 (z-m/8)/2 & z\ge m/4 ,
 \end{cases}\\
 F_c(u)&=\max\left(0,\ 2u-c,\ \frac{2u-2c^2}{1+c},\ Q_m(z)\right).
                                                                    \tag{M5}
 \end{aligned}
$$
Use $F_c(u)=0$ for $u\le0$. At every continuity point $0<u<T$,
$f(u)\ge F_c(u)$. In fact lifting along the word for a short image
$Aw$, $|w|\le P$, bounds its maximum degree at time
$\lfloor un^2\rfloor+P$ by $(f(u)+o(1))n$. The last distinct pairs
of a shortest compression as in (S6) and Theorem 3 give
$\sqrt{2u}\le c+q(m,f(u))$, also true by the pair count when
$q\ge m$. Inversion gives $Q_m$. The degree count of (S6) with
$m-f(u)$ in place of $2s$ gives
$$
              2u\le c+f(u)-c(m-f(u)-c)_+,
$$
which implies both linear bounds in (M5). In particular $f(u)>0$
whenever $k<u<T$ is a continuity point.

**Lemma 9.** For each fixed integer $j\ge1$ with $jk<T$, set
$$
 B_0=m,\qquad B_{i+1}=B_i-P_m(B_i,F_c(T-jk))
                 \quad (0\le i<j),                                  \tag{M6}
$$
using $P_m(0,f)=0$. Then
$$
 \begin{aligned}
 \liminf_n D(\lfloor(jk+\epsilon)n^2\rfloor)/n&\ge1-B_j
                              &&(\epsilon>0),\\
 \limsup_n \tau(S)/n^2&\le jk
                              &&\text{if }\lim_n |S|/n>B_j .
 \end{aligned}                                                       \tag{M7}
$$
In particular the first step saves at least $F_c(T-k)$ in rank
density beyond $c$ when $T>k$.

*Proof.* Choose continuity points $k<\lambda<t<T$ with $j\lambda<t$,
and $0<h<t-j\lambda$ also a continuity point.
On the further subsequence supplied by $t<T$, the graph $H_t$ has
an independent set $Sv$ of size strictly above $(m/3+\epsilon')n$
for some fixed $\epsilon'>0$.

For any fixed simple graph, counts of labelled embeddings in $H_t$
with one specified vertex mapped to $x\in A$ differ by $o(n^{a-1})$
between choices of $x$, where $a$ is the number of vertices.
Indeed, route one specified image to the other by a return,
discarding $o(n)$ arguments to make the return injective while
keeping the specified input. The discarded tuples number $o(n^{a-1})$.
For each edge incident with the root use (M1) on its row. For every
other edge sum (M1) over the first endpoint. Thus the changed tuples
also number $o(n^{a-1})$. Route in the reverse direction for the
other inequality. Consequently a positive limiting embedding density
forces $|Sv|/|A|\le\alpha_{\rm ind}/a+o(1)$, where $\alpha_{\rm ind}$
is the independence number of the fixed graph. Indeed count incidences
of embeddings with vertices in $Sv$ in all $a$ roles.

Taking a triangle shows that $H_t$ has $o(n^3)$ triangles.
Since $H_\lambda$ has a positive density of edges, some edge $xy$
of $H_\lambda$ has $o(n)$ common neighbours in $H_t$.
Fix a word $u$ of length at most $\lambda n^2$ merging $x,y$.
Write $X=Qvu$ and $p=xu=yu$.
For **every** word $w$ with $|w|\le(t-h-\lambda)n^2$, the vertex
$pw$ has $o(n)$ neighbours at time $\lfloor hn^2\rfloor$ in $Xw$,
uniformly. One preimage in $A$ of each such neighbour under $uw$
gives a distinct common neighbour of $x,y$ in $H_t$.

Start with $z_0=v$ and $Y_0=A$. Given $Y_i=Qz_i\subseteq A$,
choose a maximum-degree vertex $y_i$ of $H_h[Y_i]$.
Route $p$ to a preimage of $y_i$ under $z_i$ with $|r_i|\le n-1$.
Set
$$
       z_{i+1}=vu r_i z_i,\qquad
       Y_{i+1}=X r_i z_i\subseteq Y_i .
$$
The new image contains $y_i$ but omits all except $o(n)$ of
its neighbours in $Y_i$. The preceding uniform estimate applies
since $|r_i z_i|\le i\lambda n^2+o(n^2)$ and $h+j\lambda<t$.
Thus if $|Y_i|/n\to b$, its next upper limit is at most
$b-P_m(b,f(h))$ by (M4). This expression is nondecreasing in $b$
and nonincreasing in $f(h)$. In the middle range it equals
$2a-a^2/b$ for $a=(m-f(h))/2$. In the last range its derivative
in $b$ is $1-mf(h)/b^2\ge0$. These formulas also show continuity
at the junctions. Take subsequences for the finitely many sizes
and use $f(h)\ge F_c(h)$.

The resulting word has length at most $j\lambda n^2+o(n^2)$.
At any continuity point of $d$ strictly above $j\lambda$, the
defect bound passes back to the original subsequence, because the
profile was fixed before the choice of $t$. Let $t\uparrow T$,
$\lambda\downarrow k$ and $h\uparrow T-jk$ within the strict
constraints. Monotonicity of $D$ gives the first assertion of (M7)
even at discontinuities. A word whose total rank is below $|S|$
compresses $S$, proving the second. For $j=1$ the initial loss
in (M6) is exactly $F_c(T-k)$. $\square$
