---
id: T-INTEGER-CAPACITY
status: proved
statement: "Under strongly connected cubic delay with Δ=o(n), on a subquadratic minimum-density image A=Qa there is G⊆A missing o(n) points and a Proposition I subfamily missing o(n) targets with x(F)=n k_F/|A|+o(1), k_F=|A∩F|≥1 and |G∩w⁻¹F|≤k_F through σn² for some σ>0, with equality if A∩w⁻¹F⊆G."
requires: [L-STABLE-COUPLING, P-INVERSE-MASS]
---

# Integral upper bounds for all inverse sets at once

[Route](main-selectors.md) · Uses [L-STABLE-COUPLING](lem-stable-coupling.md), [P-INVERSE-MASS](prop-inverse-mass.md)

<a id="global-quantized-capacity"></a>

**Theorem LIV.** On a strongly connected sequence with
$\operatorname{rt}\ge\delta n^3$ and $\Delta=o(n)$, take
$A=Qa$ with $|a|=o(n^2)$ and $|A|/n\to m$, the minimum limiting
rank density for subquadratic words. Use the common $x$ and
$\mathcal F$ from [Proposition I](prop-inverse-mass.md). There are $G\subseteq A$
with $|A\setminus G|=o(n)$, a subfamily $\mathcal F'$ omitting
$o(n)$ targets, and $\sigma>0$ with the following properties.
Writing $\rho=n/|A|$ and $k_F=|A\cap F|$, we have
$$
 \begin{aligned}
   x(F)&=\rho k_F+o(1),\qquad 1\le k_F\le K
                                               &&(F\in\mathcal F'),\\
   |G\cap w^{-1}F|&\le k_F
                &&(F\in\mathcal F',\ |w|\le\sigma n^2).
 \end{aligned}                                                       \tag{AD2}
$$
If $A\cap w^{-1}F\subseteq G$, equality holds in the second
line. One can in addition choose a single law on words $s$ of
length $o(n^2)$ such that
$$
          \mathbb P\{|G\cap(sw)^{-1}F|=k_F\}=1-o(1)
                 \qquad(F\in\mathcal F',\ |w|=o(n^2))               \tag{AD3}
$$
uniformly up to any specified subquadratic budget. The
probability estimate concerns each test under the same law.

*Proof.* Here $m\ge\alpha>0$. Take $T/n\to\infty$ sufficiently
slowly that $T\Delta=o(n^2)$. In [(AD1)](lem-stable-coupling.md) the rank bound for $ava$
gives $b=o(n)$, whence
$$
       \|y-\rho\mathbf1_A\|_1=o(n),\qquad
       |yM_w b_F-x(F)|\le L\sqrt{|a|+T\Delta+|w|}/n                 \tag{AD4}
$$
within the budget of [Proposition I](prop-inverse-mass.md). Choose $\epsilon_n\downarrow0$
slowly enough that $G=\{q\in A:|y(q)-\rho|\le\epsilon_n\}$
misses $o(n)$ points of $A$. Remove the targets meeting
$A\setminus G$. Disjointness bounds their number by $o(n)$.
Each remaining target has nonempty intersection with $A$
and size at most $K$. The empty word in (AD4) gives the first
line of (AD2). Choose $\sigma$ so small that the right side
of (AD4) is at most $1/4$ throughout the indicated window.
A count of $k_F+1$ on $G$ would give mass at least
$(k_F+1)(\rho-\epsilon_n)$, impossible since $\rho\ge1$.
If the entire test on $A$ lies in $G$, a count of at most
$k_F-1$ would give mass at most $(k_F-1)(\rho+\epsilon_n)$,
again impossible.

Write $y=(\rho-\epsilon_n)\mathbf1_G+z$, where $z\ge0$ has
mass $o(n)$. For positive $|z|$ use [(Q1)](lem-suffix-domination.md) with $x,z$ and
$|z|=o(T')$, $T'=o(n)$. This gives a law on suffixes $s$ of
length $o(n^2)$ satisfying
$$
                \mathbb E z M_{sw}b_F=o(1)
$$
uniformly by [Proposition I](prop-inverse-mass.md). For $z=0$ use the empty word.
The left side of (AD4) for $sw$ is $o(1)$. Whenever the count
in (AD3) is below $k_F$, the residual contributes at least
$\rho-o(1)$. Apply Markov's inequality and (AD2). $\square$

The same proof applies on any sequence with [(AD1)](lem-stable-coupling.md) of order
$o(n)$ at a subquadratic cost. It suffices more generally to
have a convex combination of $xM_u$ supported on $A$, with
$|u|=o(n^2)$ and $\ell^1$ distance $o(n)$ to $\rho\mathbf1_A$.
