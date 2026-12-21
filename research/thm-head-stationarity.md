---
id: T-HEAD-STATIONARITY
status: proved
statement: "In Eulerian reducible E₂ the threshold is strictly below (n−1)². Under the stated cut-stationarity hypothesis and proper radical support, rt≤1+(n−2)d."
requires: [D-RADICAL-HEAD]
---

# Eulerian and cut-stationary reducible $\mathcal E_2$

[Route](main-e2.md) · Uses [D-RADICAL-HEAD](def-radical-head.md)

**Proposition (Eulerian and cut-stationary reducible $\mathcal E_2$).** *Actual Eulerian reducible $\mathcal E_2$ automata satisfy $\operatorname{rt}(A)\le 1+(n-2)(n-1)-(K-1-\epsilon)<(n-1)^2$ for all $h\ge 1$ ($K=\max_{b\in\Sigma}(n-|Qb|)\ge\lceil u_{\min}/2\rceil\ge 2$, and $\epsilon=1$ iff the maximizing letter's nonsingleton fibres are all doubletons partitioning $Q$). Under uniform stationarity on $W_{\mathcal F}$ ($\pi P-\pi\in T$ for $\pi=\tfrac1n\mathbf 1$):*
- *when $o=|O|>0$, $\operatorname{rt}(A)\le 1+(n-2)d$ for all $h\ge 1$, and for $n\ge 5$, $\operatorname{rt}(A)\le 1+(n-3)d+\min(d,o)-2(d-d_2)$ where $d_2=\dim\operatorname{span}\{\mathbf 1_S-\tfrac2n\mathbf 1:|S|=2,\mathbf 1_S\in W_{\mathcal F}\}$ (yielding $\operatorname{rt}\le d^2$ at $h=1$ and at $h=2,o=1,d_2<d$);*
- *when $U_T=Q$, $\operatorname{rt}(A)\le d^2$ at $h=1$, $\operatorname{rt}(A)\le d^2$ at $h=2$ for $n\ge 12$, and $\operatorname{rt}(A)\le \ell_T+d(n-3)$ for all $h\ge 1$.*
