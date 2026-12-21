---
id: L-PREFIX-RELAXATION
status: proved
statement: "With ρ the first index with corank gap >n and i_j=⌈g_j/2⌉, for ρ≤r<⌊n/2⌋ one has g_r≤min{binom(r+2,2),2r+2Σ_{j<ρ,0<i_j≤r} i_j}."
requires: [D-ACTIONS]
---

# Exact quadratic-prefix linear program and rank-two frontier collapse

[Route](main-prefix.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-e2-corank-prefix--quadratic-prefix-lp"></a>

Write $g_j=\lambda_{j+1}-\lambda_j$, let $\rho$ be the first index with $g_\rho>n$, and set $i_j=\lceil g_j/2\rceil$ for positive gaps $j<\rho$. Whenever $\rho\ge\lfloor n/2\rfloor$, $\lambda_{\lfloor n/2\rfloor}=O(n^2)$ and the standard Frankl tail gives $\le \frac{7}{48}n^3+O(n^2)$. Otherwise $\rho<\lfloor n/2\rfloor$ with $\lambda_\rho\le n\rho$, and for every $r\in[\rho,\lfloor n/2\rfloor)$,
$$
g_r \le \min\left\{\binom{r+2}{2},\quad 2r + 2\sum_{j<\rho:\,0<i_j\le r} i_j\right\}.
$$
Here the second bound takes a shortest exact-corank-$r$ word $u$ whose singleton-preimage set $A$ satisfies $|A|\ge n-2r>0$, and a shortest word $v$ to exact corank $\tau$ where $g_\tau>2r$ first occurs; its image $Y$ preserves cardinality under all extensions of length $\le b=n-|A|\le 2r$. If every such extension preserved all of $A$, the indicator differences $\mathbf 1_{Yz}-\mathbf 1_Y$ would lie in the augmentation space supported on $Q\setminus A$ (dimension $b-1$), stabilizing the affine span at step $b$, which contradicts reachability of all singleton reset indicators; thus some $|z|\le 2r$ makes $Yz$ miss $A$, compressing $u$ via $vzu$ of length $\le |v|+2r$.

Normalizing with $B=1/2$, $\beta=\rho/n$, point masses $1/n$ at $s=i_j/n>0$, and cumulative $F(t)=\int_{[0,t]} s\,d\mu(s)$, any prefix guarantee $\lambda_K\le \alpha n^2+o(n^2)$ at $K=\lceil\kappa n\rceil$ restricts weak limit measures on $[0,B]$ to
$$
2\int_{\max(\beta,\kappa)}^B \min\{t^2/4,\,F(t)\}\,dt, \qquad \mu([0,B])\le \beta,
$$
split into early and late measures $\mu_E,\mu_L$ with $|\mu_E|\le\kappa$, $|\mu_L|\le\beta-\kappa$, and $2\int s\,d\mu_E(s)\le\alpha$ (from $2\sum_{j<K} i_j\le \lambda_K+K$) when $\rho\ge K$, whereas $\rho<K$ is bounded directly by the capped integral
$$
J(\alpha)=2\int_0^{1/2}\min(t^2/4,\alpha/2)\,dt=
\begin{cases}
\alpha/2-(2\alpha)^{3/2}/3,&0\le\alpha\le 1/8,\\
1/48,&\alpha\ge 1/8,
\end{cases}
$$
crossing $15625/798768$ at $\alpha_1\approx 0.090228160707965$.
