---
id: D-RADICAL-HEAD
status: proved
statement: "For strongly connected simple synchronizing reducible E₂, T=V Jac(R) has dimension h≥1, H=V/T has dimension d=n−1−h and core-fiber indicator space T^⊥ has dimension d+1."
requires: [L-CORE-ALGEBRA]
---

# The radical, head and cut space in reducible E₂

[Route](main-e2.md) · Uses [L-CORE-ALGEBRA](lem-core-algebra.md)

<a id="direct-attack-open-problem-81-reducible-e2"></a>

This section continues after `#direct-attack-e2-corank-prefix` (`12aef66`) and executes via `py run.py script scripts/direct_attack/check_open_problem_81.py`. Throughout, $A=(Q,\Sigma,\delta)$ is a strongly connected simple synchronizing $n$-state DFA in $\mathcal E_2$ with nonzero radical module $T=V\operatorname{Jac}(R)$, $h=\dim T\ge 1$, $d=n-1-h$, head $H=V/T$, quotient projection $\pi:V\to H$, core-fibre indicator space $W_{\mathcal F}=T^\perp\subseteq\mathbb C^Q$ ($\dim W_{\mathcal F}=d+1$), radical support $U_T=\bigcup_{t\in T}\operatorname{supp}(t)$ of size $s=|U_T|\ge 4$, exterior $O=Q\setminus U_T$ of size $o=n-s$, minimum nonzero radical support $u_{\min}=\min_{0\ne t\in T}|\operatorname{supp}(t)|\ge 4$, and radical annihilation threshold $\ell_T=\min\{|w|:Tw=0\}$. In `#direct-attack-e2-corank-prefix`, the Stage 3 tail-optimization formula records the exact convex minimizer $x=\min(1-\sqrt\gamma,1/2)$, matching $\Delta_{\mathrm{Sh}}(\gamma)$ and `tail_saving`.

## Verification sources

- [check_open_problem_81.py](../scripts/direct_attack/check_open_problem_81.py)
