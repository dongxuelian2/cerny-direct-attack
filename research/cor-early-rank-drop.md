---
id: R-EARLY-RANK-DROP
status: proved
statement: "For a strongly connected cubic sequence with Δ=n^o(1), some continuity points 1<p<q<2 satisfy R(p)≥2R(q). In particular R(1+)/α is a composite integer."
requires: [T-INTEGER-RATIOS, T-FOURTH-HIT, T-MANY-EXCEPTIONS, T-POLYNOMIAL-RELATION]
---

# A strict rank drop before quadratic time at small diameter

[Route](main-pair-orbits.md) · Uses [T-INTEGER-RATIOS](thm-integer-ratios.md), [T-FOURTH-HIT](thm-fourth-hit.md), [T-MANY-EXCEPTIONS](thm-many-exceptions.md), [T-POLYNOMIAL-RELATION](thm-polynomial-relation.md)

<a id="global-first-rank-drop"></a>

**Corollary LXXI.** If a strongly connected cubic sequence has
$\Delta=n^{o(1)}$, then on the extracted profile of [Theorem LIX](thm-integer-ratios.md)
there are continuity points $1<p<q<2$ with
$$
                          R(p)\ge 2R(q).                            \tag{AG10}
$$
In particular $R(1+)/\alpha$ is a composite integer.

*Proof.* Otherwise $R$ is constant on $(1,2)$ by [(AE1)](thm-integer-ratios.md).
Take [(AG1)](thm-pair-fans.md) from [Theorem XLIX](thm-polynomial-relation.md) with $B=n^{2-o(1)}$ and
$|v|\le n^{2-\xi}$ for some fixed $\xi>0$. Decrease $B$ to
a smaller $n^{2-o(1)}=o(n^2)$ if necessary. Take a row $x$
and a target $F$ of bounded size and mass from [Proposition I](prop-inverse-mass.md).
The diameter hypothesis and [(AF5)](thm-fourth-hit.md) give an image $X=Qa$
at a power $p>1$ as close to one as desired, and a convex
combination $y$ of the rows $xM_u/\rho$ with $|u|\le 2n^p$,
$\rho=n/|X|$, such that
$$
                \|y-\mathbf1_X\|_1\le n^{p-1+\epsilon}
$$
for any sufficiently small fixed $\epsilon>0$ and all large
$n$. Only constancy from $p$ up to $2$ is used in deriving
[(AF5)](thm-fourth-hit.md). The hypothesis [(AG8)](thm-many-exceptions.md) holds with $c=x(F)/\rho$,
bounded below by a positive constant by routing a largest
atom into $F$ and using $\rho\le 2/\alpha$ for large $n$.
Use threshold $1/\log(2n)$ for the exceptional coordinates.
Here $h\le 1+n^{p-1+\epsilon}\log(2n)$ and $k$ is bounded
independently of $p$. Choose $p-1,\epsilon$ so small that
$(k+1)(p-1+\epsilon)<\min(\xi,1/2)$ and $p<3/2$.
Then [(AG9)](thm-many-exceptions.md) holds, a contradiction. Thus two distinct values
occur. The latter is at least $2\alpha$ by [(AE12)](cor-width-one.md) and divides
the former, proving the last assertion. $\square$
