---
id: T-ARRIVAL-CUTOFF
status: proved
statement: "For m≥1 set B=binom(m+2,2), N=B−1+max(m,2), T=N+B−2. For either reachable or arbitrary sets in strongly connected synchronizing DFAs with arbitrary finite alphabet, C(n,m)=C(N,m) for n≥N and F(q+r,q+r−m,r)=C(N,m) for q≥T. For q<T replace r by min(r,q+m) at fixed q."
requires: [D-AVOID-COMPRESS, L-ARRIVAL-SUPPORT, L-RESERVOIR-EXCHANGE, L-PURE-TRANSFER]
---

# First appearances of pairs and a finite formula for all defects

[Route](main-arrivals.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md), [L-ARRIVAL-SUPPORT](lem-arrival-support.md), [L-RESERVOIR-EXCHANGE](lem-reservoir-exchange.md), [L-PURE-TRANSFER](lem-pure-transfer.md)

<a id="problem4-arrival-cutoff"></a>

Use right actions, $s=n-m\ge2$, $1\le r<s$, $q=n-r$. In this section
$F$ uses strong connectivity, synchronization and a reachable $S$.
Write $F^\circ$ for the same maximum allowing arbitrary $S$, the
strongly connected synchronizing case of
[Szykuła's Open Problem 4](https://arxiv.org/pdf/2608.24245#page=4).
All alphabets in the reduction below are arbitrary and finite.
Let $C(n,m)$ and $C^\circ(n,m)$ be the corresponding **pure compression**
maxima at size $n-m$. The superscript convention applies throughout.

**Theorem.** For $m\ge1$ put
$$
 B=\binom{m+2}{2},\qquad K=B-1,\qquad N=K+\max(m,2),\qquad T=N+B-2.
$$
For either convention, suppressing superscripts,
$$
\begin{aligned}
 C(n,m)&=C(N,m) &&(n\ge N),\\
 F(q+r,q-m+r,r)&=C(N,m) &&(q\ge T),\\
 F(q+r,q-m+r,r)&=F(q+b,q-m+b,b),\qquad
 b=\min(r,q+m) &&(q<T).
\end{aligned} \tag{FA1}
$$
In the second line $T$ can be reduced to $N+C(N,m)-2$.
For $F^\circ,C^\circ$ one can also use $N=K+2$ throughout,
since the pair simulation below uses just two extra points.
For $m=6$ the [layer argument](thm-six-cutoff.md#problem4-arrival-hajnal)
reduces $N$ further to 21 and 17 respectively.
For $m=0$ the first singular letter succeeds. For $m\ge1$ the
[finite formula below](thm-pair-flags.md#problem4-pair-flag-formula) evaluates the
right sides using at most $2^{O(m^3\log(m+1))}$ elementary operations
after reading the parameters. On the constant tail the exponent drops
to $O(m^2\log(m+1))$. These are worst-case bounds for a finite
optimization. Their growth leaves the evaluation at large defect expensive.

In particular the saturation constant in (LC2) equals $C(N,m)$.
For each $m\ge4$, (LC) for **all** sizes, protected cardinalities and
both alphabet conventions is equivalent to the single inequality
$$
                       C\left(\tfrac{m(m+5)}2,m\right)\le3m-1.                 \tag{FA2}
$$
Indeed the tail equality gives necessity. For sufficiency, each
putative exception has $q\ge3m$ and can be enlarged to the tail
by [parameter monotonicity](thm-parameter-order.md#problem4-parameter-monotonicity).
The binary constructions give the other direction of the bound.
The same argument works for arbitrary initial sets using the enlargement
proved below. For $m=6$ the test in (FA2) is pure compression on a
reachable 27-set in 33 states. A failure for arbitrary sets alone
would concern $F^\circ$.
