---
id: T-CAPACITY-QUANTIZATION
status: proved
statement: "On strongly connected DFA sequences let s≥0, h→∞, (s+nΔ)log n=o(h), r(s)/n→R>0 and r(A(s+nΔ)log n)/n→R for every fixed A>0. With fibre capacity C(h) of L-FIBRE-CAPACITY suppose C(⌊th⌋)/n→B>0 for all fixed t in a neighbourhood of 1. Then R/B=k is an integer. Some |d|=O((s+nΔ)log n) has |Qd|/n→R and every fibre through h has size ≤k on Qd. A fractional cover of Q by fibres through (1−δ)h, of cost (B+o(1))n for some δ>0, reads k points from Qd after every prefix through δh outside o(n) cover weight per prefix."
requires: [L-FIBRE-CAPACITY, T-SIMULTANEOUS-THINNING, T-THIRD-CAPACITY, T-INTEGER-RATIOS]
---

# Integral ratios between rank and fractional fibre capacity

[Route](main-rank-ratios.md) · Uses [L-FIBRE-CAPACITY](lem-fibre-capacity.md), [T-SIMULTANEOUS-THINNING](thm-simultaneous-thinning.md), [T-THIRD-CAPACITY](thm-third-capacity.md) and [T-INTEGER-RATIOS](thm-integer-ratios.md)

Here $r(t)$ is minimum rank through $\lfloor t\rfloor$.
The rank hypotheses concern a **shorter** interval and allow
an arbitrary subsequent fall in rank. The conclusion also
holds if the capacity has just a continuous limiting profile
at one in place of the constant neighbourhood, with the
cover assertion as specified below.

*Proof.* Write $a$ for a minimizer at $s$, let $k=\lfloor
R/B\rfloor$, and fix a small $\delta>0$ in the constant
neighbourhood. We have $k\ge1$ since $C(h)\le r(h)\le r(s)$.
For the horizon $H=\lfloor(1+\delta)h\rfloor$ take a
maximizing row for $C(H)$ and normalize it to mass $n$.
Every singleton reads at most $M=n/C(H)$ throughout $H$.
Since
$$
                 |Qa|M/n\to R/B< k+1,
$$
[T-SIMULTANEOUS-THINNING](thm-simultaneous-thinning.md)
at threshold $k+1$ gives $Y=Qd\subseteq Qa$ in
$O((s+n\Delta)\log n)=o(h)$ letters with every fibre through
$h$ reading at most $k$ points of $Y$. By the two rank
assumptions $|Y|/n\to R$. Thus $\mathbf1_Y/k$ is feasible
for $C(h)$, giving $B\ge R/k$. The definition of $k$ now
forces $R=kB$.

For the second assertion put $h_-=\lfloor(1-\delta)h\rfloor$.
The finite linear program for $C(h_-)$ has as its dual a
cover by fibres $F$ through $h_-$ with weights $\lambda_F\ge0$
satisfying
$$
            \sum_{F\ni x}\lambda_F\ge1\quad(x\in Q),
           \qquad\sum_F\lambda_F=C(h_-).
$$
Use any dual optimum. For $|w|\le\delta h$ each
$w^{-1}F$ is a fibre through $h$ or empty. Consequently
$$
  0\le\sum_F\lambda_F\big(k-|Y\cap w^{-1}F|\big)
          \le kC(h_-)-|Y|=o(n).
$$
All summands have nonnegative integer deficits before
multiplication by the weights. This proves the simultaneous
bound on the **total** weight of exceptions for each prefix.
The exceptional fibres may depend on $w$. $\square$

If a nonincreasing limiting capacity profile is only continuous
at one, take $\delta>0$ sufficiently small that the upper
horizon still gives a strict inequality below $k+1$ in the
thinning step. This proves integrality. For the cover take
$\delta=\delta_n\downarrow0$ slowly with $C(h_-)/n\to B$,
using continuity at one. For a constant neighbourhood the
fixed positive choice above applies.

## Power scales

Extract $B(q)=\lim C(\lfloor n^q\rfloor)/n$ by monotonicity,
as for the [rank profile](thm-integer-ratios.md).
At continuity points $1+\gamma<p<q$ of the respective
profiles, $R(p)>0$, $B(q)>0$, we obtain
$$
                           R(p)/B(q)\in\mathbb Z_{>0}.
$$
Take $s=\lfloor n^p\rfloor$ and $h=\lfloor n^q\rfloor$.
Continuity verifies both rank bounds and the constant
neighbourhood assumption by squeezing between fixed powers.
Under cubic delay and $q<2$, [T-THIRD-CAPACITY](thm-third-capacity.md)
gives $B(q)\ge\alpha$ and the integer is at least three.
Thus on $(1+\gamma,2)$ there are only finitely many distinct
values at continuity points. Indeed each $R(p)$ is an integer
multiple of $\alpha$ by [T-INTEGER-RATIOS](thm-integer-ratios.md),
and both the multiplier and the divisor above are at most
$1/\alpha$. No divisibility of two capacity values follows
from this argument alone.
