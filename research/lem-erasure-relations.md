---
id: L-ERASURE-RELATIONS
status: proved
statement: "Over any field for the priced Y, h=⌊B/8⌋ and J=⌊B/(16(ℓ+n))⌋, quotient the space on inverse tests through 2h by incidence relations decomposed into ≤J-term pieces with errors on one common set of ≤J coordinates per relation. Coefficient sum θ and incidence π descend, with θ nonzero on ker π."
requires: [P-PRICED-INCIDENCE, P-COLUMN-ELIMINATION, L-INCIDENCE]
---

# Relations after discarding a small set of coordinates

[Route](main-joint.md) · Uses [P-PRICED-INCIDENCE](prop-priced-incidence.md), [P-COLUMN-ELIMINATION](prop-column-elimination.md), [L-INCIDENCE](lem-incidence.md)

<a id="global-erasure-relations"></a>

Keep the selector $v$, length $\ell\le Ln$, target $F$, fibre
$P=v^{-1}F$ and $B=\lfloor\tau n^2\rfloor$ of [Proposition XII](prop-priced-incidence.md).
Take its $Y=Qz$, so $|z|\le n^2/K$, $K>8/\tau$. Put
$$
       h=\lfloor B/8\rfloor,\qquad
       J=\left\lfloor\frac{B}{16(\ell+n)}\right\rfloor,\qquad
       \mathcal U=\mathcal H_{2h}(Y,P).
$$
Thus $J=\Omega(n)$, $|\mathcal U|=O(n)$, and every member of
$\mathcal U$ has at most $D+1$ points. These follow from [(U3)](prop-priced-incidence.md)
and the slack $2h+\ell\le H$ for large $n$.

Fix a field $\mathbb K$. Write $E$ for the vector space with
basis $e_U$ for $U\in\mathcal U$, and define
$$
    \pi e_U=b_U\in\mathbb K^Y,\qquad \theta e_U=1\in\mathbb K .
$$
Define $N\subseteq E$ as the span of vectors $c$ satisfying
the following conditions.
* $\pi c=0$.
* For some $W\subseteq Y$ of size at most $J$ there is a finite
  decomposition $c=\sum_i c_i$ such that $c_i$ uses at most
  $J$ basis vectors and $\pi c_i$ is supported on $W$.

The set $W$ may depend on $c$. This definition allows the coordinate
errors of the summands to cancel in the sum.

**Lemma XIX.** We have $N\subseteq\ker\theta$ and
$N\subseteq\ker\pi$. On $V=E/N$ the two induced maps, denoted
again by $\theta,\pi$, satisfy
$$
                 \theta\big|_{\ker\pi}\ne0 .                         \tag{J2}
$$

*Proof.* Start with $c,W,(c_i)$ as above. Use [Proposition II](prop-column-elimination.md)
successively for the points of $W$ still present, retaining each
such point and isolating it in every test containing it.
Let $Y'\subseteq Y$ be the resulting image. The suffix length
has increased by at most $J(\ell+n)$. Every test still meets
$Y'$. Every test meeting $Y'\cap W$ restricts to a singleton.
The total coefficient of these tests in $c$ is zero by
$\pi c=0$, summing over $Y'\cap W$.

Remove these terms from every $c_i$ and restrict the remaining
columns to $Y'$. This gives an actual relation in each summand.
If its coefficient sum were nonzero, combining repetitions would
give a certificate of size at most $J$. The proof of [(I4)](prop-column-elimination.md) works
over every field, with tests in $\mathcal H_{2h+\ell}(Y',F)$.
Indeed $|z|+2J(\ell+n)+2h+\ell\le B$ for large $n$, so at least
$J$ more elimination steps are available. This is impossible.
Adding the coefficient sums proves $\theta c=0$.
Finally the [incidence lemma](lem-incidence.md) for $\mathcal H_n(Y,P)$ works over
$\mathbb K$ by the same span and reset argument. Its certificate
has nonzero total and zero projection, proving (J2). $\square$
