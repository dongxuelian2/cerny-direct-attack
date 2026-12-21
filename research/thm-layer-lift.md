---
id: T-LAYER-LIFT
status: proved
statement: "Every strongly connected synchronizing m-state base (m≥2) has a strongly connected lift on 2m states with identical reset length and every nonempty word of rank ≤m."
requires: [D-ACTIONS]
---

# A two-layer lift preserving reset time

[Route](main-subcubic.md) · Uses [D-ACTIONS](def-actions.md)

For any strongly connected synchronizing base $\mathcal B_m=(Q_m,\Sigma)$ on $m\ge2$ states, form a lift on $Q_m\times\{0,1\}$ with letters $g_i:(q,b)\mapsto(qg,i)$ for $g\in\Sigma$ and $i\in\{0,1\}$. It is strongly connected (use a nonempty base path and choose its final layer), and every nonempty word has rank at most $m$. Projection onto $Q_m$ sends a lift word to a base word of the same length. Consequently the reset threshold equals that of the base, and the compression time of $\bar S\times\{0\}$ equals that of $\bar S$ for every base subset $\bar S$ of size at least two. Yet, with $n=2m$, $P_n(h)\ge m$ for every $h$ and $H_n(L)\ge m$ whenever finite. The fibre congruence of this lift has a one-letter collapsing class, so Theorem 3 explains why a reduction to the base is appropriate; the global cheap-edge/transit hypotheses cannot be forced before such a reduction.

Even simplicity alone does not make those hypotheses universal. Take the base $\mathcal C_m$ with cycle $a$ and fold $b$, retain $a_0,a_1,b_0,b_1$, and add a letter $e$ given by
$
(q,0)e=\begin{cases}(0,1)&q=0,\\(q,0)&q\ne0,\end{cases}
\qquad (q,1)e=(q+1\bmod m,0).
$
Every letter has rank at most $m+1$ (hence every nonempty word has corank at least $m-1$). Strong connectivity and a reset bound $\operatorname{rt}\le(m-1)^2$ follow from the lifted cycle and fold. Any nontrivial congruence identifies two distinct points in layer zero: apply $a_0$ if their first coordinates differ, or $ea_0$ if they coincide. The restriction to layer zero is invariant under the base cycle and fold, hence universal there by simplicity of $\mathcal C_m$. Applying $a_1$ identifies all of layer one, and applying $e$ to $(0,0)\sim(1,0)$ connects the two layers. Thus the lift with $e$ is simple, strongly connected and synchronizing, but $P_n(h)\ge m-1$ and $H_n(L)\ge m-1$ whenever finite. It is not a cubic counterexample and no lower bound on its reset threshold is claimed.

This rules out proving the global square-root edge-supply and power-saving transit assumptions for all simple DFAs as a standalone route. The relaxed criterion remains useful on classes satisfying it; any unconditional extension must first reduce high-corank systems or use a genuinely relative rank budget. In particular, near-linear global transit corank is not, by itself, evidence of intrinsic compression difficulty.
