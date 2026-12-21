---
id: T-SMALL-HEAD
status: computer-assisted
statement: "Every strongly connected reducible E₂ automaton with d≤3 and arbitrary finite alphabet satisfies rt≤d²−1. Larger-d search leaders have only their stated coverage."
requires: [D-RADICAL-HEAD]
---

# Complete arbitrary-alphabet classification for $d\le 3$

[Route](main-e2.md) · Uses [D-RADICAL-HEAD](def-radical-head.md)

**Theorem (Complete arbitrary-alphabet classification for $d\le 3$).** *Every strongly connected reducible automaton $A\in\mathcal E_2$ with head dimension $d\le 3$ satisfies $\operatorname{rt}(A)\le d^2-1$. Since $d+2\le n\le 2^d$, $d\le 1$ is empty and $d\in\{2,3\}$ consists solely of five $(n,h)$ strata; the exact unrestricted maxima across arbitrary alphabets are:*
- $(n,h)=(4,1)$: $\operatorname{rt}_{\max}=3$ (paper proof via diagonal preservation and matching exchange on $\{0,1,2,3\}$);
- $(n,h)=(5,1)$: $\operatorname{rt}_{\max}=8$ for support $4$ (259 maps, dual SAT encodings UNSAT at $8$, SAT at $7$) and $\operatorname{rt}_{\max}=4$ for support $5$ (65 maps, UNSAT at $4$, SAT at $3$), where the Z3 UNSAT bounds hold over all simple strongly connected synchronizing alphabets preserving the radical space (containing $\mathcal E_2$) and the attained maxima are verified in $\mathcal E_2$;
- $(n,h)=(6,2)$: $\operatorname{rt}_{\max}=7$ (three spanning 6-point sections of $\{0,1\}^3$ up to cube symmetry, pools $141,311,323$, Z3 UNSAT at $7$ over all radical-preserving simple strongly connected synchronizing alphabets, attained in $\mathcal E_2$ by the planar witness `((1,2,0,4,5,3),(1,1,2,4,4,5),(1,1,4,2,2,5))`);
- $(n,h)=(7,3)$ and $(8,4)$: $\operatorname{rt}_{\max}=6$ (dense-cube pointer bound $d(d+1)/2=6$ for $|X|>3\cdot 2^{d-2}=6$, attained at both sizes).

*Finite landscape ($4\le n\le 10$).* Audited maxima over tested strata (`exact` marks arbitrary-alphabet maxima; remaining entries are audited search leaders):

| $(n,h)$ | $h=1$ | $h=2$ | $h=3$ |
|---|---:|---:|---:|
| $n=4$ | **3** (exact) | — | — |
| $n=5$ | **8** (exact) | — | — |
| $n=6$ | 15 ($d^2=16$) | **7** (exact) | — |
| $n=7$ | 22 ($d^2=25$) | 12 ($d^2=16$) | **6** (exact) |
| $n=8$ | 31 ($d^2=36$) | 20 ($d^2=25$) | 11 ($d^2=16$) |
| $n=9$ | 43 ($d^2=49$) | 29 ($d^2=36$) | 16 ($d^2=25$) |
| $n=10$ | 57 ($d^2=64$) | 30 ($d^2=49$) | — |

The ternary family exceeds $(1-\varepsilon)d^2$ for every fixed $\varepsilon>0$ and excludes asymptotic bounds strictly below $(n-1)^2$; whether any reducible $A\in\mathcal E_2$ achieves $\operatorname{rt}(A)\ge d^2$ or $\operatorname{rt}(A)>(n-1)^2$ remains **OPEN**.

**Related checks.** [check_open_problem_81.py](../scripts/direct_attack/check_open_problem_81.py)
