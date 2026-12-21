---
id: D-AVOID-COMPRESS
status: proved
statement: "In a complete DFA with right actions, let |Q|=n≥2, S=Qv, A⊊S, 1≤r=|A|<s=|S|≤n. ac(S,A) is the minimum |w| with |Sw|<s or A⊈Sw, c(S) requires |Sw|<s, and min ∅=∞. F and F_bin maximize ac over strongly connected synchronizing DFAs with arbitrary finite and binary alphabets respectively. Put m=n−s, q=n−r."
requires: [D-ACTIONS]
---

# Avoidance and compression in a reachable image

[Route](main-problem4.md) · Uses [D-ACTIONS](def-actions.md)

<a id="problem"></a>

A complete DFA acts on the right on a state set $Q$ of size $n\ge2$. The length $|w|$ counts original letters. A reset word satisfies $|Qw|=1$. The Černý conjecture asks for a reset word of length at most $(n-1)^2$ in every synchronizing DFA.

Fix an actual word $v$ (possibly empty), the reachable image $S=Qv$ and a nonempty proper subset $A\subsetneq S$. Write $s=|S|$, $r=|A|$, $m=n-s$, $q=n-r$, where $1\le r<s\le n$. For a proper dense image require $s<n$, hence $m\ge1$ and $q\ge m+1$. Statements allowing $s=n$ include $m=0$.

$$
\begin{aligned}
c(S)&=\min\{|w|:|Sw|<s\},\\
\operatorname{ac}(S,A)&=\min\{|w|:|Sw|<s\text{ or } A\nsubseteq Sw\}.
\end{aligned}
$$

Both minima use $\min\varnothing=\infty$. We have $\operatorname{ac}(S,A)\le c(S)$, so an upper bound on avoidance or compression alone gives no such upper bound on pure compression. In particular, $\operatorname{ac}\le q$ does not imply $c\le q$.

Maximize $\operatorname{ac}$ over the permitted $S,A$ in **strongly connected synchronizing** DFAs. Write $F_{\rm bin}(n,s,r)$ for binary alphabets and $F(n,s,r)$ for arbitrary finite alphabets.

## Scope and boundary cases

| Question | Established range or limitation | Proof or computation |
|---|---|---|
| Černý bound | Open for arbitrary synchronizing automata | [Reset routes](main-reset.md) |
| Exact values | All $m\le5$ and the range $m\ge6,\ q\le3m-1$. Codimension three disproves the old binomial formula. | [Synthesis](thm-dense-extrema.md#problem4-paper-synthesis) and the [paper](../papers/problem4/main.tex) |
| $m=4,\ q=12$ | Both extrema are 11 for every $r\ge1$. | [Thirteen-state calculation](thm-eleven-audit.md#problem4-eleven-audit) and [contraction](thm-twelve-strip.md#problem4-protected-collapse-strip) |
| $m=4,\ q=13$ | Both extrema are 11 for every $r\ge1$. | [Complete split domains](thm-thirteen-strip.md#problem4-q13-exact-eleven) |
| Near equality | For target $L\ge m+3$ and slack $k=q-L$, retain at most $k+1$ protected states. There are at most $2^k$ external entrances and at most $k$ extra dual-space growth steps. | [Slack contraction](thm-slack-collapse.md#problem4-protected-slack-collapse) |
| Odd cycles | For $m\ge4$, if $P_h$ is $C_{2m-1}$ plus isolates, $c(S)\le h+m+1$. | [All lengths](thm-all-odd-cycles.md#problem4-odd-cycle-all-lengths-bound) |
| Large covers | For $n\ge2m,\ m\ge13$, if $\tau(P_h)\ge m$ then $c(S)\le h+2m-3$. | [Explicit threshold](thm-large-cover.md#problem4-large-codimension-cover-improvement) |
| Asymptotics | Under the cover hypothesis and $n\ge2m$, $h+2m-a-1$ holds for each fixed $a$ beyond an explicit triple exponential threshold. No matching lower bound is known. | [Unbounded deficit](thm-unbounded-deficit.md#problem4-unbounded-cover-deficit) |
| Codimension four, short pairs | For $n\ge8,\ h\ge3$, a four-cover lower bound gives $c(S)\le h+5$. The implication fails at $h=2$. | [Third layer and counterexample](thm-four-cover.md#problem4-four-cover-third-layer) |
| Codimension four, exact | $F_{\rm bin}=F=\min(q,11)$. | [Upper and lower bounds](thm-four-exact.md#problem4-four-exact-eleven) |
| Thirteen-step candidates | The 73 three-cover graph types give 1,988 common safe domains. Every domain is excluded. | [Common safety](lem-common-domain.md#problem4-low-cover-common-domain) and [exclusions](thm-four-twelve.md#problem4-four-global-twelve) |
| Codimension five, exact | $F_{\rm bin}=F=\min(q,14)$. | [Matching bounds](thm-five-exact.md#problem4-five-exact-fourteen) |
| Codimension five, short pairs | For $n\ge10,\ h\ge1$, $\tau(P_h)\ge5$ implies $c(S)\le h+7$. | [All 27 cores](thm-five-cover.md#problem4-five-cover-late-layers) |
| A full-cycle letter | Both restricted extrema equal $\min(s-r+1,2m+1)$ for all parameters, including noncoprime and nondense cases. | [Binary sharpness](thm-full-cycle.md#problem4-full-cycle-exact) |
| Exit witnesses | At most $\rho\le\min(\lvert D\rvert,d(d+1)/2)$ original letters preserve every starting distance and yield shortest exit words. Maximum independent sets need $O(m^2)$ letters. | [Quadratic lift](thm-quadratic-exit.md#problem4-quadratic-exit-sparsification) |
| Saturated protected cover | Synchronization and $\tau_A(P_h)=m$ give $\operatorname{ac}\le h+R_*(m-\lvert N(A)\rvert)$. The unsaturated case remains separate. | [Effective codimension](thm-protected-cover.md#problem4-protected-cover-saturation) |
| Singleton petals | Exit takes at most the largest letter kernel size plus one, sharp for binary alphabets at every size. This rules out the shape at sixteen steps for $m=5$. | [Kernel bound](thm-petal-exit.md#problem4-sunflower-kernel-exit) |
| First cardinality face | For $s=r+1$, kernel size $\le K$ and letter corank $\le\delta$, both extrema equal $\min(q,K+1,\delta+2)$. | [Sharp family](thm-bounded-face.md#problem4-bounded-kernel-first-face) |
| Larger petals | Under full displacement of exactly $g$ common states by an original letter, $\operatorname{ac}\le g(\kappa-1)+2$, sharp for binary alphabets at each $g,\kappa$. | [Displacement](thm-common-displacement.md#problem4-full-common-displacement) |
| Barriers | Actual short-word safe families can have rank $n-2m+1$. A single protected column can first deviate at $n-1$ even when $\operatorname{ac}=3$. | [Rank](fail-safe-rank.md#problem4-real-safe-family-rank-barrier) and [column](fail-single-column.md#problem4-single-protected-column-blindness) |
| Open region | For $m\ge6,\ q\ge3m$, the conjecture is $\min(q,3m-1)$. For $m=6$ the bounds are $\min(q,17)\le F_{\rm bin}\le F\le\min(q,24)$. | [Conjecture and reduction](goal-linear.md#problem4-linear-codimension-conjecture) |

The [full Boolean flag check](thm-eleven-audit.md#problem4-eleven-audit) at $(13,9,1)$ includes $K_4$ and all sizes one through three for each of the first two entrances, including overlap. It uses actual short-image ranks, letter powers and common short words. It needs no prior two-point restriction. The two-cover and three-cover classifications of $P_3$ have thirteen and twelve types respectively. Both routes exclude twelve steps over every finite alphabet, and a binary example attains eleven. This proof is computer-assisted. The [codimension-four](thm-four-exact.md#problem4-four-exact-eleven) and [codimension-five](thm-five-exact.md#problem4-five-exact-fourteen) upper bounds also use computations. Their matching lower bounds are analytic.
