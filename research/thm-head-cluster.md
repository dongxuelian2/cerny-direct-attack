---
id: T-HEAD-CLUSTER
status: proved
statement: "In reducible E₂ with one-cluster letter of positive level and cycle C, rt≤d² if T∩Aug(C)=0 or h=1."
requires: [D-RADICAL-HEAD, T-ONE-CLUSTER]
---

# One-cluster, circular, and Eulerian reducible $\mathcal E_2$ bounds

[Route](main-e2.md) · Uses [D-RADICAL-HEAD](def-radical-head.md), [T-ONE-CLUSTER](thm-one-cluster.md)

<a id="direct-attack-open-problem-81--classical-classes"></a>

**Theorem (Radical-quotient one-cluster theorem).** *Let $a\in\Sigma$ be a one-cluster letter with cycle $C$ of size $m\ge 1$ and level $L\ge 1$ (circular $L=0$ treated below). Set $t=n-m$, $T_C=T\cap\operatorname{Aug}(C)$, $g=\dim T_C$, and $e=t-h+g$. Then:*
1. *On $H=V/T$, the nilpotent part of $a_H$ has dimension $e$, yielding $a_H^{e+m}=a_H^e$, hence $a^{e+m}=a^e$ by $H$-injectivity on roots and $L\le e$.*
2. *Projecting Zhu's single-seed spaces $L_r(f), M_r(f)=L_r(f)a^L$ to $H$ preserves the full $m$-th root denominator, period-$m$ padding, $+1$-coefficient annular sums, and signed-cardinality pairing for $0\le r\le d-1$, so every proper nonempty cut $S\subset C$ annihilating $T_C$ extends within $m+e+L$ letters ($m+e$ before paid $a^L$).*
3. *Consequently, every positive-level one-cluster reducible $A\in\mathcal E_2$ satisfies $\operatorname{rt}(A)<(n-1)^2$, with sharper bounds:*
   - *if $g=0$ (automatic whenever $C\cap O\ne\emptyset$): $\operatorname{rt}(A)\le(m-1)d+mL\le d^2$ ($m\ge 2$, or $\operatorname{rt}\le L\le d$ at $m=1$);*
   - *if $h=1$ (any $g\in\{0,1\}$): $\operatorname{rt}(A)\le d^2$ (at $g=1$, the alternating character forces even relative cuts with $m\ge 4$ and $\operatorname{rt}(A)\le 1+L+(m/2-1)(m+e+L)<d^2$);*
   - *if $g>0$ (forcing $m\ge 4$) and $O\ne\emptyset$: $\operatorname{rt}(A)\le t+L+(m-3)(m+e+L)$ (saving $\ge n+1+2L+(m-3)(h-g)$ below Zhu's bound);*
   - *if $g>0$ and $U_T=Q$: $g<h$ gives slack $\ge m(h-g)+t(t-1)>0$ below $(n-1)^2$.*
