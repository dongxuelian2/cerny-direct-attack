---
id: T-LINEAR-DISCREPANCY
status: proved
statement: "Under strongly connected cubic delay, suppose R is constant with value A on (a,b)⊆(1+γ,3). Fix a<p<b and 0<ε<b−p. Write t=⌊n^p⌋, r=r(t), m=n/r, λ=n^(1−b+ε), ρ=λt/n. For each 0<δ<A a mass-n row x≥0 and one word have ≥(A−δ)n fibres F of bounded size with |xM_w b_F−m|≤Cδ(ρ+λ|w|) for all words w and a constant Cδ. A law on words satisfies E∑_F|xM_w b_F−m|≤C(ρn+λ|w|) over their nonempty fibres for each fixed w."
requires: [T-RANK-LOSS, P-INVERSE-MASS]
---

# A test error linear in the word length

[Route](main-rank-ratios.md) · Uses [T-RANK-LOSS](thm-rank-loss.md) and [P-INVERSE-MASS](prop-inverse-mass.md)

A short reference image now gives a quantitative bound on how
far active fibre masses are from a single level. Smooth the
absolute value at that precision. The local quadratic cost
has large curvature, while deviations above the smoothing
scale have a linear cost.

## A reference image

Use minimum ranks through the indicated lengths. Fix a word
$d$ of length at most $t$ with $|Qd|=r$. For every fixed
$C_0>0$ and uniformly for $0\le L\le C_0 n/\lambda$,
[T-RANK-LOSS](thm-rank-loss.md) gives
$$
           r-r(t+L)=o(\lambda)(t+L).                          \tag{8}
$$
Indeed the exponents from $p$ to $b-\epsilon/2$ are inside
the plateau. The uniform doubling estimate in the proof
there sums geometrically from $t$ to just beyond $t+L$,
with bound $n^{1-b+o(1)}(t+L)$.

Let $\phi(z)=\sqrt{\rho^2+z^2}$ and take a fixed $J>2+2/A$.
For the partition $\mathcal P_u$ into nonempty fibres of $u$
put
$$
 V(u,x)=J|Qu|-\sum_{F\in\mathcal P_u}\phi(x(F)-m)+\lambda|u|.
$$
Maximize $\min_u V(u,x)$ over nonnegative rows of mass $n$.
Since $\sum_F\phi(x(F)-m)\le n+(m+\rho)|Qu|$ and $J>m+\rho$,
the empty word provides a uniform cutoff $C_0 n/\lambda$.
We use this finite family for the optimization. The minimum
still compares with any word.

For $z=m\mathbf1_{Qd}$ and $R_u=|Qu|$ one has
$$
      \sum_F|z(F)-m|=m(R_u-r+2(r-|Qdu|)).
$$
This counts the empty and excess inputs separately in the
map from $Qd$ to $Qu$. Both $R_u$ and $|Qdu|$ are at least
$r(t+|u|)$. By (8) and $\phi(v)\le|v|+\rho$,
$$
       V(u,z)\ge Jr-\rho n-o(\lambda)(t+|u|)+\lambda|u|.
$$
At a maximizing $x$ the value $V_*$ thus satisfies
$$
                Jr-O(\rho n)\le V_*\le V(d,x)\le Jr+\rho n.
                                                               \tag{9}
$$

## The law and its total error

Take the law on active words with expected input gradient $g$
satisfying $(y-x)g\le0$ for all feasible $y$, as in
[P-INVERSE-MASS](prop-inverse-mass.md). Concavity at $x$ gives
$\mathbb E_u V(u,z)\le V_*$. Before replacing $R_u$ by
$r(t+|u|)$, the reference estimate reads
$$
 V(u,z)\ge Jr+(J-m)(R_u-r)-\rho n
                -o(\lambda)(t+|u|)+\lambda |u|.
$$
Its negative rank term, where present, is absorbed by (8).
Using (9) gives
$$
       \mathbb E_u\big[(R_u-r)_++\lambda|u|\big]=O(\rho n).
$$
Consequently the active identity $V(u,x)=V_*$ implies
$$
                \mathbb E_u\sum_F\phi(x(F)-m)=O(\rho n).
                                                               \tag{10}
$$
Also $\mathbb E_u|R_u-r|=O(\rho n)$ by (8).

For any word $w$ compare $wu$ with $u$. The new partition
may omit fibres of $u$, but a missing fibre would have
contributed $J-\phi(-m)>0$ in the sum over $\mathcal P_u$
with row $xM_w$. Thus
$$
     \sum_{F\in\mathcal P_u}\phi(xM_w b_F-m)
       \le\sum_{F\in\mathcal P_u}\phi(x(F)-m)+\lambda |w|
$$
for each active $u$. Taking expectations proves the total
error bound. Subtracting the linear term of $\phi$ instead
and using the gradient inequality gives
$$
 \mathbb E_u\sum_F
 [\phi(v_F+z_F)-\phi(v_F)-\phi'(v_F)z_F]\le\lambda |w|,
      \quad v_F=x(F)-m,\quad z_F=xM_w b_F-x(F).                  \tag{11}
$$

## Uniform control on individual fibres

When $|v|\le K\rho$ with fixed $K$, the bracket in (11)
is at least $c_K z^2/(\rho+|z|)$ for a constant $c_K>0$.
For $|z|\le\rho$ use
$\phi''(s)=\rho^2/(\rho^2+s^2)^{3/2}$ on the segment.
For larger $|z|$ use convexity along the ray and the bound
at distance $\rho$.

Take the determinant design from
[P-INVERSE-MASS](prop-inverse-mass.md) on the rows
$$
                   s_w=(xM_w-x)/(\rho+\lambda|w|).
$$
There are finitely many distinct transition maps, so a
shortest representative of each suffices. Write
$D_F=\max_w|s_w b_F|$. Divide (11) by $\rho+\lambda |w|$,
then average independently with this design. For
$|v_F|\le K\rho$ the divided bracket is at least
$c_K |s_w b_F|^2/(1+D_F)$. The design controls $D_F^2$
by $n$ times the average square. Hence
$$
         \mathbb E_u\sum_{|v_F|\le K\rho}
                              D_F^2/(1+D_F)\le n/c_K .
$$
Choose $K$ sufficiently large using (10), then a sufficiently
large constant bound on $D_F$ using the last inequality.
At most $n/L$ fibres of any word have size greater than $L$.
Taking $L$ sufficiently large and using the expected rank
estimate leaves at least $(A-\delta)n$ fibres of one word
with all three bounds. The triangle inequality proves the
claim for every word $w$. $\square$

For example, on a final plateau $(2,3)$ the error through
length $n^s$, $1\le s<2$, can be taken to be
$n^{s-2+o(1)}$ by letting $p\downarrow2$ and
$\epsilon\downarrow0$ sufficiently slowly. The centre is
$n/r(\lfloor n^p\rfloor)$, which tends to $1/A$. Replacing
that centre by its limit need not preserve the error rate.
