---
id: R-RANK-GAP
status: proved
statement: "In a strongly connected synchronizing DFA with n≥2, diameter Δ and minimum rank r, take integers 0≤s≤H with R=r(H)≥2, D=r(s)−R≤R/128. Set T=max(1,⌈128nD/R⌉), t=⌈2(s+TΔ)log₂(2n)⌉. Then H≤(1+14D)(2t+n). In particular if r(H)≥an for fixed a>0, then r(s)−r(H)+1≥cₐ min(n,H/((s+n)log(2n)),√(H/(Δ log(2n)))) for some cₐ>0 and all sufficiently large n."
requires: [T-FINITE-RANK-LOSS, L-INCIDENCE]
---

# A necessary gap between two finite ranks

[Route](main-rank-ratios.md) · Uses [T-FINITE-RANK-LOSS](thm-finite-rank-loss.md) and [L-INCIDENCE](lem-incidence.md)

The estimate is uniform over alphabets and state diameters.

*Proof.* For every integer $j\ge0$ with $r(j)>1$,
$$
                         r(2j+n)<r(j).                            \tag{3}
$$
Indeed choose $a$ realizing $r(j)$, $X=Qa$, and let $F$ be
any fibre of $a$. If every $Xwa$ for $|w|\le n$ had size
$|X|$, then every map $wa$ would be a bijection of $X$ onto
itself. All the tests of $F$ through $n$ on $X$ would read
one on $\mathbf1_X$, contradicting
[L-INCIDENCE](lem-incidence.md).

We have $1\le T\le n$ and $1-(1-1/n)^T\ge T/(2n)$.
Thus $D\le U/64$ in [T-FINITE-RANK-LOSS](thm-finite-rank-loss.md).
If $2t+n\le H$, apply that theorem and (3) to get
$$
          1\le r(t)-r(2t+n)\le n^{-2}+10D(2t+n)/H .
$$
This gives $H\le14D(2t+n)$. The case $2t+n>H$ is immediate.

For $R\ge an$ and $D\le R/128$ the bound just proved gives
$$
     H\le C_a\big((D+1)(s+n)+(D+1)^2\Delta\big)\log(2n),
$$
using $\Delta\le n-1$. At least one term accounts for half
the required size. If $D>R/128$, use $D\ge an/128$ instead.
This proves the stated minimum. $\square$

For example, if $H=\lfloor n^3/\log(2n)\rfloor$ and $r(H)$
is linear, then at $s=n$ the gap is $\Omega(n/\log(2n))$
even for linear diameter. The bound can be applied at a
horizon depending on the amount of rank already lost. See
[the obstruction at the quadratic scale](thm-quadratic-rank-gap.md).
