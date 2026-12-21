---
id: T-DIAMETER-COEFFICIENTS
status: proved
statement: "For any strongly connected synchronizing DFA sequence with limsup log_n Δ<γ₀, the limsup of rt/n³ is at most 7/128 for γ₀=1/10, 5/72 for γ₀=2/5, and 2/25 for γ₀=1/2. In the first case every extracted positive cubic profile has R((1+γ)+)/α≥8, where γ=lim log_n Δ."
requires: [T-RESIDUE-WINDOWS, R-CAPACITY-WINDOWS, T-INTEGER-RATIOS, T-THIRD-CAPACITY, T-COMPRESSION-PROFILE, T-SKEW-COEFFICIENT]
---

# Cubic coefficients under a bound on state diameter

[Route](main-rank-ratios.md) · Uses [T-RESIDUE-WINDOWS](thm-residue-windows.md), [R-CAPACITY-WINDOWS](cor-capacity-windows.md), [T-INTEGER-RATIOS](thm-integer-ratios.md), [T-THIRD-CAPACITY](thm-third-capacity.md), [T-COMPRESSION-PROFILE](thm-compression-profile.md) and the summation of [T-SKEW-COEFFICIENT](thm-skew-coefficient.md)

The bounds count original letters. The number of letters in
the alphabet is unrestricted.

## Rank density

Pass to a subsequence with positive limiting cubic ratio,
if one exists, and extract all the profiles. For $\gamma<1/2$
the initial ratio $R((1+\gamma)+)/\alpha$ is at least five
by [R-CAPACITY-WINDOWS](cor-capacity-windows.md).

If the initial ratio is five, it stays five up to two by
divisibility and the factor of three. Take $p=s\downarrow1+\gamma$
at common continuity points with $q=3$ in
[T-RESIDUE-WINDOWS](thm-residue-windows.md).
The bound $d\le p-1$ gives $3\gamma\ge2(1-\gamma)$.
Thus $\gamma<2/5$ forces initial ratio at least six.

Assume $\gamma<1/10$. If the initial ratio is seven it stays
seven up to two by divisibility and the factor of three.
Now $j\le3$ in the same comparison, so
$(19/6)\gamma\ge1-\gamma$, impossible.

Suppose the initial ratio is six. It cannot stay six up to
two, as the argument for five still applies. Thus a strict
drop occurs at some exponent $r_0<2$. The only possible
successor below two is three, and $r_0\ge3/2$ by
[R-CAPACITY-WINDOWS](cor-capacity-windows.md). On the first
interval take $p=s\downarrow1+\gamma$ once more. The
two-output inequality gives
$$
           3(1/2+\gamma)\ge3(2+\gamma-r_0)\ge2(1-\gamma).
$$
This requires $\gamma\ge1/10$, a contradiction.

## Integrating only the remaining ranks

Since the initial density is at most one, the three restrictions
give $\alpha\le1/8,1/6,1/5$ respectively. In general, for
$0<\alpha\le1/4$ the normalized cost is at most
$$
                        \alpha(1-\alpha)/2 .                      \tag{13}
$$
Indeed the [rank-gap summation](thm-skew-coefficient.md) can
stop at $\alpha$ as a word of length $o(n^3)$ attains that
limiting density. Let $m\ge\alpha$ be the stable density
and $c=1-m$. Up to $m/2$ use the upper bound $1/2-s$
from [the compression profile](thm-compression-profile.md).
If $m/2<\alpha$, then $m<1/2$, and the bound $c^2/2$
on $[m/2,\alpha]$ is at most the **average** of $1/2-s$
there. Indeed
$$
             (\alpha+m/2)/2\le3m/4\le m-m^2/2.
$$
This proves (13) by integration. Substitution of the three
upper bounds on $\alpha$ proves the coefficient claims.
$\square$

The inequalities still allow a positive cubic ratio. For
small diameter see [the next rank profile](note-orbit-gap.md).
