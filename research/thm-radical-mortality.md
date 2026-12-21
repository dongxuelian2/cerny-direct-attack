---
id: T-RADICAL-MORTALITY
status: proved
statement: "In reducible E₂ the shortest word killing T has length ℓ_T≤h·2^h−binom(h+1,2), independent of n."
requires: [D-RADICAL-HEAD]
---

# Radical mortality, support escape, fibre excess, and $3/4$ cube rigidity

[Route](main-e2.md) · Uses [D-RADICAL-HEAD](def-radical-head.md)

<a id="direct-attack-open-problem-81--mortality-and-support-escape"></a>

**Theorem (Universal radical mortality).** *For every $h=\dim T\ge 1$ (independent of $n$),*
$$
\ell_T \le h2^h - \binom{h+1}{2},
$$
*with sharp unrestricted maxima $\ell_T=1$ at $h=1$, $\ell_T=4$ at $h=2$, and $6\le\ell_T\le 16$ at $h=3$ ($\ell_T\le 8$ when an original letter has rank $1$ on $T$). Moreover, $\ell_T\le\binom{h+1}{2}+1$ whenever every singular generator on $T$ has rank at most $1$, $\ell_T\le 2h$ whenever $T$ admits an invariant flag with factors of dimension at most $2$, and for arbitrary support $s=|U_T|$ greedy Pin–Frankl support compression gives $\ell_T\le\binom{n-u_{\min}+3}{3}-\binom{n-s+2}{3}$ (simplifying to $\binom{n-u_{\min}+3}{3}$ at $U_T=Q$).*

*Proof sketch.* Restricting to the integer lattice $T_{\mathbb Z}$ yields a finite mortal real matrix monoid. For any word matrix $A$ on $T$ of rank $r>0$ with image $U$, invertible returns $uA|_U$ preserve an averaged positive-definite tensor $J\in\operatorname{Sym}^2 U$, whereas any singular return (supplied by a reset word) alters $J$. Since $\operatorname{Sym}^2 A:\operatorname{Sym}^2 T\to\operatorname{Sym}^2 U$ is surjective with kernel dimension $\binom{h+1}{2}-\binom{r+1}{2}$, span stabilization lowers rank via $AuA$ in $|u|\le\binom{h+1}{2}-\binom{r+1}{2}+1$ steps; iterating $A\mapsto AuA$ from a singular letter gives the recurrence bound $h2^{h-j}-\binom{h+1}{2}+\binom j2$. For $h=2$, pruning interior rank-$1$ factors leaves $BuC$ ($B=x_By_B,C=x_Cy_C$ rank $1$, $u$ invertible on $T$); finiteness forces $(y_Bgx_C)(y_Cx_B)\in\{0,\pm 1\}$, which cuts the invariant ellipse of $y_Bg$ in at most $2$ projective directions, giving $|u|\le 2$ and $\ell_T\le 4$, attained by the planar 6-state witness `((1,2,0,4,5,3),(1,1,2,4,4,5),(1,1,4,2,2,5))` (`baab`, `rt=7`). For $h=3$ with rank-$2$ singular generators, pruning $\bigwedge^2\mathbb R^3$ yields $BuC$ of rank $\le 1$; restriction to $\operatorname{Sym}^2(\operatorname{im}B)^*$ and the invariant metric trace hyperplane leave difference dimension at most $2$ on invertible returns, yielding $|u|\le 3$, rank $\le 1$ in $\le 5$ steps, and final $\operatorname{Sym}^2$ descent via $AvA=0$ ($|v|\le 6$, giving $\ell_T\le 5+6+5=16$). The $h$-block checkerboard family ($n=4h$, $h\ge 2$: block swaps, 4-cycle and reflection on block $1$, and $b$ folding $\{0,1\}\mapsto 0_1$, $\{2,3\}\mapsto 0_2$) belongs to full-support $\mathcal E_2$ with exact $\ell_T=h(h+1)/2$, giving $\ell_T=6$ at $h=3,n=12$ (`rt=12`). $\square$
