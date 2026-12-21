---
id: L-PROJECTIVE-DESCENT
status: proved
statement: "In reducible E₂, state pairs representing the same projective root direction in V/T have the same merging words. In particular d·3^d=O(n²) suffices for quadratic reset cost."
requires: [D-RADICAL-HEAD]
---

# Projective root-direction descent and head-dimension exclusion

[Route](main-e2.md) · Uses [D-RADICAL-HEAD](def-radical-head.md)

**Projective root-direction descent and head-dimension exclusion.** Let $N_\ell$ and $P_\ell$ count projective root directions in $\mathbb P(V/T)$ represented by all state pairs and by core pairs $\Lambda$, respectively. Because pairs sharing a direction merge under identical words, a shortest pair geodesic realizes distinct directions; for any $k$-set $Y$ of affine dimension $j$, an affine bijection onto $j$ Boolean coordinates yields at least $D(k,j)=\max\{\binom{j+1}{2},\lceil\binom k2/\lfloor k/2\rfloor\rceil,\sum_{t=1}^j\binom jt\lceil(k-2^{j-1})_+/2^{j-t}\rceil\}$ represented directions, supplying a simultaneous state- and head-rank reduction in length at most $N_\ell+1-D(k,j)$. Boolean cut-basis packing bounds $N_\ell\le\mathcal N(n,d)\le(3^d-1)/2$, while any $T$-killing word of rank $m$ satisfies $m\le d$, $n\le m2^{d+1-m}$, and $N_\ell\le(\binom m2+\frac12)3^{d+1-m}-\frac12$. Combining Pin–Frankl, simultaneous direction descent, dense-cube pointer bounds, Support Escape (for proper support), and our exact $n=5$ ($d=3$) SAT classification unconditionally proves $\operatorname{rt}(A)\le(n-1)^2$ (eliminating minimal reducible $\mathcal E_2$ counterexamples) for all $n\ge n_0(d)$:

| Head dimension $d$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Unconditional exclusion $n_0(d)$ | 4 | 5 | 11 | 23 | 43 | 81 | 152 |
| Proper radical support $n_0^{\mathrm{prop}}(d)$ | — | 5 | 9 | 15 | 25 | 41 | 69 |

In general, $d3^d=O(n^2)$ suffices for a quadratic reset bound, while a direct-sum circuit family on $n=4m+2$ states ($d=3m+1,h=m,|\Lambda|=\binom n2,k_{\min}=1$) shows linear $h$ can preserve all $\binom n2$ distinct projective directions.
