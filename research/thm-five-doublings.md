---
id: T-FIVE-DOUBLINGS
status: draft
statement: "For complete synchronizing n-state automata over arbitrary finite alphabets, the proposed bound (W4) is limsup R_n/n³<111/1000. The analytic reduction in Theorem XVII awaits independent review."
requires: [T-ONE-NINTH, T-TWO-TIME-INTEGRAL, C-KERNEL-BOXES]
---

# A coefficient from five time doublings

[Route](main-kernel.md) · Uses [T-ONE-NINTH](thm-one-ninth.md), [T-TWO-TIME-INTEGRAL](thm-two-time-integral.md), [C-KERNEL-BOXES](calc-kernel-boxes.md)

**Review status.** The source handoff explicitly labels this a proof draft. The [rational comparisons](calc-kernel-boxes.md) have been reproduced. See [the review route](main-kernel.md) for the analytic steps.

<a id="global-doubling-coefficient"></a>

**Theorem XVII.** For complete synchronizing automata over arbitrary
finite alphabets,
$$
                     \limsup_{n\to\infty} R_n/n^3<111/1000 .           \tag{W4}
$$

*Proof.* Assume a strongly connected sequence has limiting ratio
at least $111/1000=1/9-\delta$, where $\delta=1/9000$. Use the
profiles of [Theorem VIII](thm-one-ninth.md) and [Theorem XVI](thm-two-time-integral.md). Again $0<c<1$,
$\alpha>0$ and [(T8)](lem-linear-stable-image.md) holds by [(I6)](thm-single-jump.md).

**Reduction to small $c$.** For $\alpha>m/2$ use the bound $1/10$
in [Theorem VIII](thm-one-ninth.md) if $b_*\ge2m$. Otherwise for $c\ge0.01$ use
$3-6c+7c^2\ge12/7$ in the last bound of that case. For $c<0.01$,
[(T6)](prop-prune-neighbours.md) caps all single rank costs above $m/4$ by $3k$ in normalized
units. This gives at most $m/8-m^2/32+3k<0.094$.

For $\alpha\le m/2$ and $c>1/5$, the linear integral in [Theorem VIII](thm-one-ninth.md)
is strictly below $111/1000$ by monotonicity on $[1/5,1/2]$ and
the $c^2$ term thereafter. For $0.0015\le c\le1/5$ and
$\alpha\le m/3$ we have $A(c)>\delta$, using $A(c)\ge0.108c$
up to $0.01$ and $A(c)\ge c/18$ thereafter. For
$m/3<\alpha\le m/2$ on the same $c$ interval apply the rational
box argument of [Theorem VIII](thm-one-ninth.md) with eight removal steps, initial
$c$ interval $[0.0015,1/5]$ and the strict test
$E+\delta<A+S$. The [same checker](../scripts/direct_attack/check_kernel_bound.py)
finishes with $2239$ terminal boxes.

**Forcing a large third threshold.** Now $0<c<0.0015$ and
$\alpha\le m/2$. Integrating $1/2-s$ up to $\alpha$ gives
$\alpha>0.332$, so $d(t)\le1-\alpha<0.668$ at every regular time.
Use $a=\alpha/m$, $\rho=(3a-1)_+$, $L=\kappa_3$ and
$g=1/2-\alpha-c(\alpha-c/2)$. Then
$$
                g\le0.168-0.33\rho .
$$
For $\rho>0$ this follows from $g=1/6+5c^2/6-(1-c^2)\rho/3$.
Equations [(T17)](thm-one-ninth.md) and [(T18)](thm-one-ninth.md) still apply when $a\le1/3$. The first
and third assertions of [(T18)](thm-one-ninth.md) use [(M4)](thm-stable-mixing.md) and [(T7)](prop-prune-neighbours.md) alone, and the
middle one then follows from $B_i\ge a$. In all cases, the cost
above $m/3$ is at most $\rho L/3$. If $\kappa_4\le H$, the cost
below $m/3$ is at most $1/9-A(c)-S(c,H)$, allowing zero gaps
above $\alpha$.

If $L\le0.026$, use $H=2L+g\le0.22-0.33\rho$ by [(T17)](thm-one-ninth.md).
The magnitude of the slope of $S(c,H)/(1-c)$ in $H$ is at least
$0.03$ for $0\le H\le0.22$. Hence
$$
     S(c,H)\ge(1-c)(0.03^2/2+0.03\cdot0.33\rho)
                           >\delta+0.026\rho/3 ,
$$
a contradiction. For $L>0.026$ the first ten removal steps
have $F_i>0.0518$. Iterating with this common lower bound in
[(T18)](thm-one-ninth.md) gives $B_{10}<0.664<2a$. Thus we can take
$$
             H=L+10k+g\le L+0.16802 .
$$
Also $3k/L<0.00013$, so [(T18)](thm-one-ninth.md) at $i=0$ gives
$$
                     \rho L/3\le0.251c^2/(3L^2).                      \tag{W5}
$$
For $0.026<L\le0.04$ this is below $0.000279$, while
$S(c,H)>0.00087$. For $0.04\le L\le0.066$ the right side of
(W5) is below $0.108c\le A(c)$ and $S(c,H)>\delta$.
Consequently $L>0.066$ and (W5) is below $0.000044$.

**Five doublings.** The first eight $F_i$ now exceed $0.1318$.
Iteration with this constant gives $B_8<0.501$. The actual images
in the proof of [(T18)](thm-one-ninth.md) have limiting normalized length at most
$8k\le0.000009$ as the slacks tend to zero, and limiting rank
density at most $m B_8$. Thus choose
$\ell_0\in(0.00000901,0.00000902)$ with all $\ell_i=2^i\ell_0$,
$0\le i\le5$, regular for $d$. We have $d(\ell_0)>0.499$.

The next table proves $d(\ell_i)\ge a_i$ implies
$d(\ell_{i+1})>a_{i+1}$.

| $i$ | $a_i$ | $a_{i+1}$ | $\eta$ | $j$ |
|---:|---:|---:|---:|---:|
| 0 | 0.499 | 0.549 | 0.005 | 500 |
| 1 | 0.549 | 0.594 | 0.005 | 500 |
| 2 | 0.594 | 0.632 | 0.006 | 344 |
| 3 | 0.632 | 0.662 | 0.008 | 214 |
| 4 | 0.662 | 0.671 | 0.009 | 154 |

Suppose a row fails, and put $D=d(\ell_i)$, $x=\ell=\ell_i$,
$\lambda=2^i\cdot0.00000902$. In [Theorem XVI](thm-two-time-integral.md) we have
$e\le a_{i+1}-D$. Define
$$
 \begin{aligned}
 q_i&=2(a_{i+1}-a_i+\eta)+(1-a_i)/8,\\
 T&=(a_i+q_i)^2/2+2\lambda,\quad r_0=a_i/2-T,\\
 p&=(j-1)\lambda+(1-a_i)(1-\eta/(1-a_i))^j.
 \end{aligned}
$$
Since $q(1-D,e+\eta)\le 2(e+\eta)+(1-D)/8$, we have
$D+q(1-D,e+\eta)\le a_i+q_i<1$ by cancellation of $D$ against
the upper bound on $e$. Thus $U=T-2\ell$ is admissible.
For each row the exact comparisons are
$$
    T>1/6,\qquad 2r_0>p,\qquad
    \tfrac12(r_0^2-p r_0-(j-1)\lambda^2)>0.00016 .
$$
They and the two iterations above are verified in the same checker.

Use [(W3)](thm-two-time-integral.md) with $s_0=1/3$, and write $r=D/2-T\ge r_0$.
The error term in [(W2)](thm-two-time-integral.md) is at most
$(p r+(j-1)\lambda^2)/2$ since $1-D\le1-a_i$.
The saving from $1/9$ up to $1/3$ is therefore at least
$(r^2-p r-(j-1)\lambda^2)/2>0.00016$ by monotonicity.
The contribution above $1/3$ is at most that above $m/3$,
which is below $0.000044$. Since $0.00016-0.000044>\delta$,
this contradicts the assumed ratio. Each row follows. The last
gives $d(\ell_5)>0.671$, contrary to $d(\ell_5)<0.668$.
The sink component reduction proves (W4). $\square$

## Review of the time comparison

[Theorem XVI](thm-two-time-integral.md#global-two-times) uses the maximum slow
clique density $\omega(t)$ on the full automaton. Choose minimum
images at $x$ and $\ell$ in units of $n^2$, with $x,\ell,x+\ell$
regular for $d$. Put $b=1-d(x)$ and $e=d(x+\ell)-d(\ell)$.
When $e$ is small, [Theorem 3](thm-fast-closure.md) forces many fast neighbours in an
image near time $\ell$. A route followed by the word for that
image transfers these neighbours to each point of the image at
$x$, losing at most $(e+o(1))n$. Sampling translates of a maximum
slow clique and applying Hajnal's inequality gives [(W1)](thm-two-time-integral.md), which
bounds the excess $(\omega(t+x)-b/2)_+$ by a difference in time.
Integrating makes this difference cost at most the width $x$
times a height bound. A second integration over rank gaps gives
[(W3)](thm-two-time-integral.md).

[Theorem XVII](#global-doubling-coefficient) applies this
to exclude a limit at least $0.111$. On $0.0015\le c\le1/5$
the same exact box calculation uses eight removal steps and the
additional margin $1/9000$. For smaller $c$ a proposed example
would have $\alpha>0.332$, $d(t)<0.668$ and $\kappa_3>0.066$.
Eight applications of [(T18)](thm-one-ninth.md) give $d(\ell_0)>0.499$ at a regular
time near $0.000009$. Five applications of [(W3)](thm-two-time-integral.md) with $x=\ell$
give lower bounds $0.549,0.594,0.632,0.662,0.671$ at successive
doublings. The last contradicts the upper bound.
