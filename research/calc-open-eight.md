---
id: C-OPEN-EIGHT
status: computer-assisted
statement: "Finite tests include 2,912 transversal windows, proper support sizes 4 to 8, Boolean cube dimensions 2 to 5 and 1,236 annuli. Search maxima are exact only on the classified strata."
requires: [D-RADICAL-HEAD]
---

# Exact checks for Open Problem 8.1

[Route](main-e2.md) · Uses [D-RADICAL-HEAD](def-radical-head.md)

Exact reproducible checks (`py run.py script scripts/direct_attack/check_open_problem_81.py`):

| Check block | Coverage | Verified outcome |
| --- | --- | --- |
| Extremal families & $d\le 3$ maxima | Ternary $4\le n\le 10$, binary $6\le n\le 12$, 15 witnesses/leaders, Z3 SAT at $n=5,6$ | Exact $n^2-5n+7$, $n^2-6n+11$, all $d\le 3$ maxima $< d^2$ |
| Mortality, escape & $3/4$ cube | Planar $h=2$, checkerboard $h=2,3$, proper $s=4..8$, $s=8$ certificate, cube slopes $d=2..5$ | $\ell_T=4$ ($h=2$), $h(h+1)/2$, $(1,1,1,3,3)$, $(165/80, 101/24)$ zero survival, prism $\operatorname{rt}=7>6$ |
| Classical classes & annular head | Ternary $n=4..8$, $g=0,1$ clusters, order-$6$ $n=18$ (510 subsets), Cut-stationary $n=4$, Eulerian $n=7$ | 1,236 annuli (6,162 terms), $\max\deg P=9$ ($504$ dim $\ge 7$), Eulerian $h=2$ ($d_2=3$) |
| Quotient transversals & Frankl barriers | 2,912 windows, Černý-6 pooled witness, ternary $n=6$ & $4$-cube | Windows $\le r-k_T(u)+1$, pooled $6\to 1$, barriers $3>1$ and $4>3$ |
| Direction exclusions & circuits | Cube subsets $d\le 4$, DP $d=2..8$, $4m+2$ circuits | $n_0(d)=(4,5,11,23,43,81,152)$, $n_0^{\mathrm{prop}}=(5,9,15,25,41,69)$, $\Lambda=\binom n2$ |
| Hong–Borisov rational certificates | 7 exact `Fraction` Bernstein proofs, frontier brackets, Case C polynomial | $37664413/259200000$, $\delta\ge 0.300732777897$, $\gamma_\ell=0.9,0.8$ bounds, $f_\kappa>0$ |

## Verification sources

- [check_open_problem_81.py](../scripts/direct_attack/check_open_problem_81.py)
