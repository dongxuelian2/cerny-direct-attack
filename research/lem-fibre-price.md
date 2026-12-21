---
id: L-FIBRE-PRICE
status: proved
statement: "In the strongly connected synchronizing setting take 2≤r≤n, s=n/r, 0<γ≤1/√H. If for each nonnegative row of mass n and each word of rank ≥r at least r/4 fibres satisfy x(F)≤8s and m_H(x,F)≥γ, rank <r costs ≤4096ns²/γ²."
requires: [D-CYCLE-DATA]
---

# From a change of fibre mass to a low-rank word

[Route](main-cycles.md) · Uses [D-CYCLE-DATA](def-cycle-data.md)

<a id="cycle-rank"></a>

Use right actions, let $M_w$ be the transition matrix and write $xw=xM_w$
for a row. For the indicator column $b_F$, we have
$xw(F)=xM_w b_F=x(w^{-1}F)$. Measure changes per square root of length by
$$
        m_H(x,F)=\max_{1\le |w|\le H}
             \frac{|xw(F)-x(F)|}{\sqrt{|w|}} .
$$

**Rank lemma.** Fix $2\le r\le n$, $s=n/r$, a positive integer $H$
and $0<\gamma\le 1/\sqrt H$. Suppose that for every nonnegative row $x$
of mass $n$ and every word $u$ of rank at least $r$, at least $r/4$
of its fibres satisfy
$$
          x(F)\le8s,\qquad m_H(x,F)\ge\gamma .
$$
Then a word of rank below $r$ exists within $4096ns^2/\gamma^2$ letters, and
$$
  \operatorname{rt}\le 4096ns^2/\gamma^2+(r-2)\binom n2. \tag{1}
$$

The witness $w$ can depend on both the fibre and the word $u$. In particular,
if one of several tests with length bounds $H_i$ and discrepancies
$0<\zeta_i\le1$ succeeds for each eligible fibre, take
$H=\max_i H_i$ and $\gamma=\min_i\zeta_i/\sqrt{H_i}$.
The cost in (1) then uses $\max_i H_i/\zeta_i^2$.

**Proof, step 1. Price the letters.** For any $s\ge1$ and $\lambda>0$ put
$$
 f(t)=\frac{st}{s+t},\qquad \Phi(y)=\sum_q f(y_q),\qquad
 V=\max_{x\ge0,\ \sum x_i=n}\min_u\{\Phi(xu)+\lambda |u|\}.
$$
Comparison with the empty word gives the finite cutoff $|u|\le n/\lambda$
since $0\le f(t)\le t$. Choose a maximizing $x$ by compactness and call
a minimizing $u$ at $x$ active. Appending $v$ to any active word gives
$$
              \Phi(xu)-\Phi(xuv)\le\lambda |v|.                    \tag{2}
$$

For prefixes we need a distribution $\pi$ on active words. Let $g_u$ be
the gradient column with entries $f'((xu)_{iu})$ at input $i$.
There exists $\pi$ with $(z-x)\mathbb E_\pi g_u\le0$ for every
nonnegative row $z$ of mass $n$. Indeed, apply finite minimax to the
matrix with entries $n(g_u)_i-xg_u$. If a row mixture gave strictly
positive entries against every active word, moving $x$ a small distance
towards $n$ times that mixture would improve the minimum. The inactive
words in the finite cutoff have positive slack. Thus a column mixture
makes every row payoff nonpositive, as required.

For $y=xu$ and $y'=xwu$ we obtain, for every $w$,
$$
 \mathbb E_\pi\sum_{q\in Qu}
    \frac{(y'_q-y_q)^2}{(1+y_q/s)^2(s+y'_q)}\le\lambda |w|.         \tag{3}
$$
Indeed the summand equals $f(y_q)+f'(y_q)(y'_q-y_q)-f(y'_q)$.
The expected linear term is nonpositive by taking $z=xw$.
The remaining difference is at most $\lambda|w|$ by comparing $wu$
with the active word $u$.

**Step 2. Choose one distribution of prefixes for all fibres.**
For $1\le|w|\le H$ set $z_w=(xw-x)/\sqrt{|w|}$. There is a probability
distribution $\nu$ on these words such that for every column $b$,
$$
        \max_w |z_w b|^2\le n\,\mathbb E_\nu |z_w b|^2 .             \tag{4}
$$
Work in orthonormal coordinates on the span of the rows, of dimension
$d\le n$. The zero-dimensional case is immediate. Otherwise maximize
$\det G$ for $G=\mathbb E_\nu z_w^{\mathsf T} z_w$ on that span.
A mixture on a basis gives positive determinant. At a maximum the
directional derivative of $\log\det G$ towards each point mass gives
$z_wG^{-1}z_w^{\mathsf T}\le d$. Cauchy–Schwarz gives (4).

Divide (3) by $|w|$ and average with this same $\nu$ independently of $u$.
For a fibre $F$ with $x(F)\le8s$, put $m=m_H(x,F)$. Its contribution
averaged over $\nu$ is at least
$$
 \frac{m^2}{81n(9s+\sqrt H\,m)}
       \ \ge\ \frac{\gamma^2}{810ns}\qquad(m\ge\gamma).
$$
Here $y'_q\le8s+\sqrt H\,m$, and $t^2/(9s+\sqrt H\,t)$ increases on
$t\ge0$. Consequently
$$
 \mathbb E_\pi\#\{F\text{ fibre of }u:x(F)\le8s,\ m_H(x,F)\ge\gamma\}
                  \le 810ns\lambda/\gamma^2.                     \tag{5}
$$

**Step 3. Choose the price.** Take $\lambda=\gamma^2/(4096s^2)$.
The right side of (5) is less than $r/4$. The hypothesis forces some
active word to have rank below $r$, and its length is at most $n/\lambda$.
A shortest merger of two states visits each unordered distinct pair at
most once. Finishing in at most $r-2$ such mergers gives (1). $\square$

**How many fibres to test.** At rank at least $r$, at most $r/8$ fibres
have size greater than $8s$ and at most $r/8$ have mass greater than $8s$.
All applications below test every fibre with both bounds. This leaves
at least $3r/4$ eligible fibres.
