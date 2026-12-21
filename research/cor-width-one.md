---
id: R-WIDTH-ONE
status: proved
statement: "In the cubic rank profile R(p)≥2R(q) for continuity points 1+γ<p<q−1 and q<3, so open constant intervals in (1+γ,3) have length at most one."
requires: [T-INTEGER-RATIOS, L-EQUAL-FIBRE-MASS, T-COMMON-PREFIX]
---

# The possible length of a constant interval

[Route](main-rank-ratios.md) · Uses [T-INTEGER-RATIOS](thm-integer-ratios.md), [L-EQUAL-FIBRE-MASS](lem-equal-fibre-mass.md), [T-COMMON-PREFIX](thm-common-prefix.md)

<a id="global-width-one"></a>

**Corollary LXIII.** For continuity points
$1+\gamma<p<q-1$ with $q<3$,
$$
                         R(p)\ge2R(q).                               \tag{AE12}
$$
In particular every open interval of constancy in $(1+\gamma,3)$
has length at most one.

*Proof.* Take the version of [Lemma LX](lem-equal-fibre-mass.md) at $q$, with
$K>2/\alpha$. On any prescribed window of length
$H=n^{p+o(1)}$, the discrepancy of some nonempty proper
target $F$ with $m_F=1/R(q)+o(1)$ satisfies
$$
                  \max_{|w|\le H}|xM_w b_F-m_F|=o(1).
$$
To see this use the common determinant design of [Proposition I](prop-inverse-mass.md)
for the rows $xM_w-x$. By [(AE6)](lem-equal-fibre-mass.md), for any fixed $e>0$ a fibre
with $m_F\le K$ and maximum discrepancy $D_F\ge e$ contributes
at least
$$
                 \frac{D_F^2}{n(1+K)^2(1+K+D_F)}
$$
to the left side averaged over the design, before averaging
over $u$. Hence the expected number of these fibres is at
most $O_{K,e}(n\lambda H)=o(n)$. Use [(AE3)](lem-equal-fibre-mass.md) with tolerances
decreasing slowly. The mass is bounded away from zero and
properness follows also from the rank lower bound for $u$.

Take $X=Qa$ attaining $r(n^p)$, $T=\lceil 6n\log(2n)\rceil$
and $l=|a|+T\Delta$. The window can include $n+bl+2|a|$
for $b=10\lceil\log_2(n+1)\rceil$. If $R(p)=R(q)$ then
[(AD6)](thm-common-prefix.md) gives $\mathbb E |U_{sw}|\le 1+1/16$ for large $n$.
Every $U_t$ through $n+bl$ is nonempty by testing $at$.
The contraction without the antichain, as in [(AD10)](thm-fewer-hits.md), is
impossible. The integer ratio in [Theorem LIX](thm-integer-ratios.md) now gives
(AE12). $\square$
