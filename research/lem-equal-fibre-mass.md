---
id: L-EQUAL-FIBRE-MASS
status: proved
statement: "Under strongly connected cubic delay with minimum subcubic rank density α, a mass-n x≥0 and law on fibre partitions of words u give E∑_F|x(F)−1/α|=o(n), expected size (α+o(1))n and E∑_{x(F)≤K}|xw(F)−x(F)|≤C_K√(nλ|w|) for each fixed K, every w, λ=n^(−2+o(1))."
requires: [P-INVERSE-MASS]
---

# A partition with almost all the mass at one level

[Route](main-rank-ratios.md) · Uses [P-INVERSE-MASS](prop-inverse-mass.md)

<a id="global-full-fibre-mass"></a>

**Lemma LX.** There is a row $x\ge0$ of mass $n$ and a law on
words $u$ with partitions $\mathcal P_u$ into their nonempty
fibres. Put $m_F=x(F)$. The law and row satisfy
$$
   \mathbb E_u\sum_{F\in\mathcal P_u}|m_F-1/\alpha|=o(n),
       \qquad \mathbb E_u|\mathcal P_u|=(\alpha+o(1))n.             \tag{AE3}
$$
For each fixed $K$ and every word $w$,
$$
    \mathbb E_u\sum_{F\in\mathcal P_u,\ m_F\le K}
              |xM_w b_F-m_F|
              \le C_K\sqrt{n\lambda |w|},
                 \qquad \lambda=n^{-2+o(1)} .                       \tag{AE4}
$$
The same estimate holds for a convex combination of words $w$
of bounded length, using the length bound, provided the
combination is independent of $u$.

More generally, for a continuity point $q\in(0,3)$ one can use
$R(q)$ in place of $\alpha$ in (AE3), with
$\lambda=n^{1-q+o(1)}$ in (AE4).

*Proof.* For the first version fix a word $a_*$ with
$|a_*|=o(n^3)$ and $|Qa_*|/n\to\alpha$. Choose $b\to\infty$
so slowly that $b=n^{o(1)}$ and $b^2|a_*|=o(n^3)$.
Set $\lambda=b^2/n^2$. Write $\psi(t)=t/(1+t)$ and
$\Phi(z)=\sum_i\psi(z_i)$. Maximize
$$
     \min_u\big\{b\,|Qu|+\Phi(xM_u)+\lambda|u|\big\}
                                     \qquad(x\ge0,\ |x|=n).        \tag{AE5}
$$
This uses the rank price and the distribution of gradients of
the [weighted formulation](thm-weighted-packing.md#weighted).
The empty word gives a cutoff $(b+1)n/\lambda=o(n^3)$.
An active word at a maximum has rank at most
$|Qa_*|+(n+\lambda|a_*|)/b$, by comparison with $a_*$.
Its rank is also at least $(\alpha-o(1))n$, uniformly by the
definition of $\alpha$.

As in [Proposition I](prop-inverse-mass.md) choose a law on active words with expected
input gradient $g$ satisfying $(z-x)g\le0$ for every feasible
$z$. On $F$ the gradient of the individual term is
$\psi'(m_F)$. For $z_*$ uniform of mass $n$ on $Qa_*$, every
$z_*M_u$ has all but $o(n)$ of its output mass on points of
multiplicity one. Indeed $|Qa_*u|=(\alpha+o(1))n$ uniformly.
Its entries on occupied points of multiplicity one equal
$n/|Qa_*|$. Thus
$$
        \Phi(z_*M_u)=n\alpha\psi(1/\alpha)+o(n),\qquad
        \Phi(xM_u)\le n\alpha\psi(1/\alpha)+o(n)
$$
by concavity on the $|Qu|$ occupied positions for the latter
bound. Taking expectations and applying the gradient inequality
to $z_*$ also gives
$\mathbb E\Phi(xM_u)\ge\mathbb E\Phi(z_*M_u)$. Consequently the
expected Jensen deficit at the common level $a=1/\alpha$ is
$o(n)$,
$$
      \mathbb E\sum_{F\in\mathcal P_u}
             \frac{(m_F-a)^2}{(1+a)^2(1+m_F)}
        =\mathbb E\sum_{F\in\mathcal P_u}
             \big(\psi(a)+\psi'(a)(m_F-a)-\psi(m_F)\big)
        =o(n).
$$
Cauchy–Schwarz and $\sum_F(1+m_F)\le2n$ give (AE3).

Comparison of $wu$ with $u$ and the gradient inequality for
$xM_w$ give, with $t_F=xM_w b_F$,
$$
       \mathbb E\sum_{F\in\mathcal P_u}
             \frac{(t_F-m_F)^2}{(1+m_F)^2(1+t_F)}
                                       \le\lambda|w|.              \tag{AE6}
$$
Here a rank decrease contributes with favourable sign. Use
Cauchy–Schwarz again, now on $m_F\le K$, proving (AE4).

For the second version take $a_*$ attaining $r(n^q)$,
$b=\log(2n)$ and $\lambda=n^{1-q}$. The upper estimate for
the rank still gives $(R(q)+o(1))n$. All lengths used for
the lower rank bounds are at most $(b+2)n^q$. Continuity at
$q$ gives the same lower bound by comparison with $n^{q+\epsilon}$
for each fixed $\epsilon>0$. This proves the lemma. $\square$
