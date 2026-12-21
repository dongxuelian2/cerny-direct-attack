---
id: T-WEIGHTED-PACKING
status: proved
statement: "On strongly connected synchronizing sequences, subsequential cubic delay is equivalent to a subsequential mass-n row and law on linear disjoint bounded-size fibre packings with the common quadratic window, mass bounds and all-word expected cost bound (7)."
requires: [T-PACKING]
---

# One mass distribution for all tests

[Route](main-inverse.md) · Uses [T-PACKING](thm-packing.md)

<a id="weighted"></a>

We combine the rank price with the concavity and design argument of
[PR 37](https://github.com/dongxuelian2/cerny-direct-attack/pull/37).

**Theorem 2.** A lower bound $R=\Omega(n^3)$ on a subsequence is equivalent to the following
on a subsequence. There exist constants $B,C_0,\rho,\tau>0$, a
nonnegative row $x$ of mass $n$, and a law on disjoint families
$\mathcal L$ of at least $\rho n$ sets of a common fixed size at most
$B$. Write $m_F=x(F)$ and $t_F(w)=xw(F)=x(w^{-1}F)$.

* In each family the members are fibres of one word $u$ and $Qu$
  is uncompressed through $\tau n^2$ letters. Each member satisfies
  $3/4\le m_F\le B$ and $|t_F(w)-m_F|<1/4$ for **all**
  $|w|\le\tau n^2$.
* For **every** word, including longer words,
  $$
  \mathbb E\sum_{F\in\mathcal L}
  \left({\bf1}_{w^{-1}F=\varnothing}+
        \frac{(t_F(w)-m_F)^2}{1+t_F(w)}\right)
  \le C_0 |w|/n^2 . \tag{7}
  $$

At a reset, the first term gives $R\ge(\rho n-1)n^2/C_0$.

## Proof of necessity

Use $f(t)=st/(s+t)$, $\Phi(y)=\sum_i f(y_i)$, and the optimization
$$
 \max_{x\ge0,\ \sum x_i=n}\min_u
 \{b\operatorname{rank}(u)+\Phi(xu)+\lambda |u|\}. \tag{8}
$$
For Theorem 2 take $s=B=\lceil8/\delta\rceil$, $b=1$,
$\lambda=8/(\delta n^2)$ and $R\ge\delta n^3$.
We give the calculus also for $b=0$, $s\ge1$ for use in Section 3.
Comparison with the empty word gives a finite cutoff $(1+b)n/\lambda$.
Compactness gives a maximizing $x$. Call minimizers there active.
In Theorem 2 every active word has length at most $\delta n^3/4$
and rank at least $\delta n$ by pair completion. Since $\Phi$ decreases
weakly under merging coordinates, appending $w$ loses at most
$\lambda|w|$ in the rank term.

Let $g_u$ be the gradient of $\Phi(xu)$ as a function of the input.
Finite minimax gives a law $\pi$ on active words with
$(z-x)\mathbb E_\pi g_u\le0$ for every nonnegative row $z$ of mass $n$.
Indeed use the game with entries $n(g_u)_i-xg_u$. A positive guarantee
by the row player would give a direction from $x$ toward $n$ times
that mixture increasing all active values. The remaining finitely many
words have positive slack.

The input gradient on $F$ equals $f'(m_F)$. We have
$f(m)+f'(m)(t-m)-f(t)=(t-m)^2/[(1+m/s)^2(s+t)]$.
Compare $wu$ with $u$ and use $z=xw$ in the gradient inequality:
$$
 \mathbb E_\pi\sum_{F\text{ fibre of }u}
 \left(b{\bf1}_{w^{-1}F=\varnothing}+
 \frac{(t_F(w)-m_F)^2}{(1+m_F/s)^2(s+t_F(w))}\right)
 \le\lambda|w|. \tag{9}
$$

**A common design.** For integer $H\ge1$ put
$z_w=(xw-x)/\sqrt{|w|}$ for $1\le|w|\le H$.
There exists a law $\nu$ on these words such that every column $c$
satisfies $\max_w|z_wc|^2\le n\mathbb E_\nu |z_wc|^2$.
On the row span maximize the determinant of
$G=\mathbb E_\nu z_w^{\mathsf T}z_w$. A basis gives positive determinant
in positive dimension $d$. Differentiating $\log\det G$ toward each
point mass gives $z_wG^{-1}z_w^{\mathsf T}\le d\le n$, and
Cauchy–Schwarz finishes. Dimension zero is immediate.

For $m_F\le8s$ put $M_F=\max_w |z_w{\bf1}_F|$, with the indicator
written as a column. Divide (9) by $|w|$ and average over $\nu$
independently of $u$. Since $t_F(w)\le8s+\sqrt H M_F$, each such
fibre contributes at least $M_F^2/[81n(9s+\sqrt H M_F)]$.
For $0<\gamma\le1/\sqrt H$ monotonicity gives
$$
 \mathbb E_\pi\#\{F:m_F\le8s,\ M_F\ge\gamma\}
 \le810ns\lambda/\gamma^2. \tag{10}
$$

For Theorem 2 set $H=\lfloor\tau n^2\rfloor$, $\gamma=1/(4\sqrt H)$.
Choose $\tau<\delta/8$ so small that
$810\cdot16\cdot8 B\tau/\delta<\delta/8$.
By (10) with probability at least $1/2$ at most $\delta n/4$ fibres
of mass at most $B$ fail the test. Size and mass above $B$ discard
at most another $\delta n/4$ in total. Every remaining fibre has
the required discrepancy bound, and receives a point of mass at
least one by a path of length at most $n-1$, proving $m_F\ge3/4$.

On this event choose the largest size class among the remaining
fibres, breaking ties by smaller size. One common size occurs with
probability at least $1/(2B)$ and can be fixed on a subsequence.
Condition on its event. We have $\rho=\delta/(2B)$, and (9) gives
(7) since $(1+m_F/B)^2(B+t)\le4B(1+t)$ and conditioning costs at
most $2B$. This proves Theorem 2. $\square$

**Finite consequence of (10).** Take $b=0$, $s=n/r$,
$\lambda=\gamma^2/(4096s^2)$. If every row of mass $n$ and every
word of rank at least $r$ give at least $r/4$ fibres with
$m_F\le8s$ and $M_F\ge\gamma$, then (10) forces an active word of
rank below $r$. Its length is at most $4096ns^2/\gamma^2$.
This is the rank lemma in the normalization used below.
