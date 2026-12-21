---
id: R-CAPACITY-WINDOWS
status: proved
statement: "In the setting of T-RANK-WINDOW-COMPARISON let 1+γ<p,s<q−1 be continuity points of R, s also of B. Put A=R(q) if q<3 and α if q=3, K=R(s)/A, k=R(s)/B(s), j=1+⌊(K−k)/2⌋ and d=1−r+p for the right endpoint r at p. Then K≥k≥3, s+eⱼd≥q−1 with e₁=1, e₂=2 and eᵢ=2i−7/3 for i≥3."
requires: [T-RANK-WINDOW-COMPARISON, T-CAPACITY-QUANTIZATION, T-OUTPUT-CAPACITY, T-OUTPUT-LIFETIMES]
---

# Combining the capacity and rank intervals

[Route](main-rank-ratios.md) · Uses [T-RANK-WINDOW-COMPARISON](thm-rank-window-comparison.md), [T-CAPACITY-QUANTIZATION](thm-capacity-quantization.md), [T-OUTPUT-CAPACITY](thm-output-capacity.md) and [T-OUTPUT-LIFETIMES](thm-output-lifetimes.md)

*Proof.* Use the mass row $x$, the almost integral row $y_p$
and one bounded target $F$ from the proof of
[T-RANK-WINDOW-COMPARISON](thm-rank-window-comparison.md).
The calibration horizon is $H=\lfloor n^{q-1-\epsilon}\rfloor$
for an arbitrarily small fixed $\epsilon>0$. Here $M=1/A$
in the upper test bound. There is a common open interval of
constancy of the two profiles around $s$, by their finite
ranges at continuity points.

Pass to a further subsequence for the minimum output count
of $F$ as in [T-OUTPUT-CAPACITY](thm-output-capacity.md).
This count is positive below the calibration horizon. Inside
the common interval choose a smaller open interval of constant
minimum count just to the right of $s$, below $q-1-\epsilon$.
On this interval the theorem bounds that count by $j$ and
gives $K\ge k$. The lower bound on $k$ follows from
[T-CAPACITY-QUANTIZATION](thm-capacity-quantization.md).

If $s+e_jd<q-1$, take $\epsilon$ sufficiently small initially.
A word $u$ attaining the minimum count at an interior power
$s'>s$ arbitrarily close to $s$ has $|Qu\cap F|\le j$.
With $h\le n^{d+o(1)}$ the exception budget satisfies
$$
                 h^{e_j}\max(n\Delta,|u|)=o(H).
$$
This contradicts [T-OUTPUT-LIFETIMES](thm-output-lifetimes.md).
The argument works on every further subsequence, proving the
inequality. $\square$

## Small ratios

Since $k\ge3$, one can always use
$j_0=\lfloor(K-1)/2\rfloor$ in the exponent, in place of
$K-2$ from the single triple. For $q=3$ and $p=s$ the small
values with no proper divisor at least three give
$$
\begin{array}{lll}
  K\in\{3,4\} &\Longrightarrow& p\ge3/2,\\
  K=5 &\Longrightarrow& p\ge4/3,\\
  K=7 &\Longrightarrow& p\ge17/14 .
\end{array}
$$
Indeed the rank stays constant up to two, so $d\le p-1$.
The bounds using $j_0$ extend to all rank continuity points
by taking $s$ arbitrarily close to $p$. In particular
$R(p)/\alpha\ge5$ below $3/2$, and at least six below $4/3$,
throughout the applicable range $1+\gamma<p<2$.

For $K=6$, $e_{j_0}=2$. The position of the next drop now
matters. See [the equality case](note-orbit-gap.md).
