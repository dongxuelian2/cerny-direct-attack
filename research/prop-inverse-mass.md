---
id: P-INVERSE-MASS
status: proved
statement: "With positive minimum subcubic rank density α in a strongly connected synchronizing sequence, for each 0<ε<α one word has ≥(α−ε)n fibres of bounded size and bounded mass under a common mass-n row, with discrepancy ≤L√|w|/n through τn². On Qz the inverses through h form nonempty antichains for |z|+h+n≤τn², jointly within mass width 1/4."
requires: [L-INCIDENCE, D-RESET-PROFILE, L-FIBRE-PRICE, L-INVERSE-ANTICHAIN]
---

# A common family, uniformly over all short images

[Route](main-incidence.md) · Uses [L-INCIDENCE](lem-incidence.md), [D-RESET-PROFILE](def-reset-profile.md), [L-FIBRE-PRICE](lem-fibre-price.md), [L-INVERSE-ANTICHAIN](lem-inverse-antichain.md)

<a id="global-inverse-mass"></a>

We use the design argument for
[fibre discrepancies](lem-fibre-price.md#cycle-rank)
and the
[inverse antichain](thm-weighted-packing.md#weighted).
We keep nearly the entire partition and allow an arbitrary common
suffix $z$ in the choice of the ground set.

For a sequence with $n\to\infty$, pass to a subsequence such that
the minimum rank divided by $n$ within $\lfloor n^3/i\rfloor$
letters has a limit for each positive integer $i$. Write $\alpha$
for the supremum of these limits. Every sequence of words of length
$o(n^3)$ has lower limiting rank density at least $\alpha$, by
comparison with each fixed $i$. By choosing $i$ to increase slowly,
some such sequence has rank density tending to $\alpha$. Thus
$\alpha\le m$ in the notation of [(S5)](thm-compression-profile.md). A positive limiting cubic
reset ratio requires $\alpha>0$, by the pair bound.

**Proposition I.** Suppose $\alpha>0$. For any fixed
$0<\epsilon<\alpha$ there are constants $\tau>0$, $L,K<\infty$,
a nonnegative row $x$ of mass $n$ and a word with a family
$\mathcal F$ of at least $(\alpha-\epsilon)n$ of its fibres, each
of cardinality and $x$-mass at most $K$, with the following properties
for all large $n$.

* For $H=\lfloor\tau n^2\rfloor$ and each $F\in\mathcal F$,
  $|xw(F)-x(F)|\le L\sqrt{|w|}/n$ for every $|w|\le H$.
* For every $X=Qz$ each family $\mathcal H_h(X,F)$ consists of
  nonempty sets forming an antichain whenever $|z|+h+n\le H$.
  One can take the union over any subfamily whose fibre masses
  lie in an interval of width $1/4$.
* If also $h\ge n$, for each selected $F$ the family on $X$ has
  intersecting members of different sizes, one of size at least
  three. Its smallest certificate satisfies
  $$
     r^{r/2+1}\ \ge\ \frac{n}{2L\sqrt{|z|+h}} .                       \tag{I3}
  $$
  In particular for $|z|+h=O(n^{2-\xi})$, with fixed $\xi>0$,
  $r=\Omega_\xi(\log n/\log\log n)$.

*Proof.* Choose a fixed integer $M$ large enough that all words
of length at most $n^3/M$ have rank at least
$(\alpha-\epsilon/3)n$ eventually. With $\lambda=M/n^2$ and
$\psi(t)=t/(1+t)$ maximize
$$
 \min_u\left\{\sum_q\psi((xu)_q)+\lambda |u|\right\}
 \qquad (x\ge0,\ |x|=n).
$$
The empty word gives a cutoff of $n^3/M$, so a maximum exists.
Call the minimizing words active. There is a law on them for which
the expected gradient $g$ satisfies $(y-x)g\le0$ for every
nonnegative row $y$ of mass $n$. Indeed, in the finite game with
entries $(n e_i-x)g_u$ for the individual gradients $g_u$ and unit
rows $e_i$, a strictly positive row guarantee would give a feasible
direction increasing all active values, contradicting maximality.
The minimax theorem gives the desired law.

For a fibre $F$ of an active word put $m_F=x(F)$ and $t_F=xw(F)$.
Compare $wu$ with $u$ as in (C3) and take $y=xw$ in the gradient
inequality. The tangent remainder for $\psi$ gives
$$
  \mathbb E_u\sum_F\frac{(t_F-m_F)^2}{(1+m_F)^2(1+t_F)}
                  \le\lambda |w| .
$$
For $1\le|w|\le H$ put $s_w=(xw-x)/\sqrt{|w|}$.
There is a probability law on these rows for which
$\max_w |s_w b|^2\le n\,\mathbb E_w |s_w b|^2$ for every column $b$.
Indeed maximize the determinant of $\mathbb E_w s_w^{\mathsf T}s_w$
on their span. In positive dimension a basis gives positive determinant.
Differentiating its logarithm towards each point mass bounds the squared
norm in the inverse matrix by the dimension, so Cauchy–Schwarz applies.
In dimension zero the assertion is immediate.

Choose $K\ge6/\epsilon$. At most $\epsilon n/3$ fibres of each
active word have cardinality or mass exceeding $K$.
For every remaining fibre put $D_F=\max_w |s_w b_F|$ on this
window, so $t_F\le K+\sqrt H D_F$. Divide the tangent estimate by
$|w|$ and average with the design law independently of the active
word. For $0<\tau\le1$ this gives
$$
 \mathbb E_u\sum_{|F|,m_F\le K}
     \frac{D_F^2}{(1+K)^2(1+K+nD_F)}
              \le n\lambda=M/n .
$$
Choose $L$ with $M(1+K)^2(1+K+L)/L^2<\epsilon/3$ and take
$\tau$ small enough that $L\sqrt\tau<1/8$. By monotonicity of the
summand, some active word has at most $\epsilon n/3$ additional
failures of the bound $D_F\le L/n$. The remaining fibres form
$\mathcal F$. They are proper for large $n$. Routing an atom of mass
at least one into each such $F$ in at most $n-1$ letters gives
$m_F\ge1/2$ for large $n$.

For $X=Qz$, write $U=X\cap v^{-1}F$, $V=X\cap w^{-1}G$ with
$|v|,|w|\le h$ and $|m_F-m_G|\le1/4$.
Nonemptiness follows by testing $zv$ or $zw$.
If $U\subsetneq V$, route the same large atom by $t$ to a preimage
under $z$ of a point of $V\setminus U$. Then
$$
 1\le xtz(V)-xtz(U)=xtzw(G)-xtzv(F)
       \le1/4+2L\sqrt\tau ,
$$
a contradiction. This argument works for sets from different fibres.

If sizes were constant within each intersection component of a
fixed family, assigning $1/j$ to every point in a component of
set size $j$ would solve [(I1)](lem-incidence.md), contrary to the [incidence lemma](lem-incidence.md).
Singletons are isolated by the antichain property. For (I3) take
a smallest certificate, select $r-1$ independent rows of its
incidence matrix and use the signed maximal minors as coefficients.
The rank statement and Hadamard's inequality give integer coefficients
with $0<|\sum a_i|$ and $\sum |a_i|\le r^{r/2+1}$. Pair [(I2)](lem-incidence.md)
with $xz$. Each term has mass within $L\sqrt{|z|+h}/n$ of $m_F$.
This gives (I3). $\square$
