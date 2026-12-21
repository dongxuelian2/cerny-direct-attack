---
id: T-PREFIX-EXTREMIZER
status: proved
statement: "For the unconditioned quadratic-prefix relaxation the unique extremal measure is (x₀/4)δ_{x₀}+(1/2)1_{(x₀,y₀)}ds, x₀=25/129 and y₀=125/258."
requires: [L-PREFIX-RELAXATION]
---

# The unique unconstrained prefix extremizer

[Route](main-prefix.md) · Uses [L-PREFIX-RELAXATION](lem-prefix-relaxation.md)

1. **Unique unconstrained extremizer.** Transferring weight below $\beta$ to $\beta$ and clipping $F$ to $\min(F,t^2/4)$ weakly reduces ordinary mass $F(B)/B+\int_\beta^B F(t)/t^2\,dt$. With multiplier $\nu\ge 0$ and $Y=F(B)$,
   $$
   \int_\beta^B F(t)\,dt \le \nu\beta-\frac{\nu Y}{B}+\int_{\max(\beta,\sqrt\nu)}^B \left(1-\frac{\nu}{t^2}\right)\min(t^2/4,Y)\,dt.
   $$
   For $\beta\in[5/29,1/5]$, taking $y=(5/2)\beta$ and $\nu=y(B-y)\le\beta^2$ gives concave derivative $B-z-\nu/z$ vanishing at $z=y$, attained by $F(t)=\min(t^2/4,y^2/4)$ with objective $\Phi(\beta)=(-2\beta^3-4y^3+3y^2)/24$. For $\beta<5/29$, fixing $\nu=(5/29)^2$ reduces $\nu\beta$ strictly; for $\beta>1/5$, even the unclipped $\int_\beta^B t^2/4\,dt$ is strictly smaller. Differentiating $\Phi$ isolates the unique global maximum $15625/798768$ at
   $$
   x_0=\beta=\frac{25}{129},\qquad y_0=\frac{125}{258},\qquad \mu_*=\frac{x_0}{4}\,\delta_{x_0}+\frac12\,\mathbf 1_{(x_0,y_0)}(s)\,ds.
   $$

2. **Exact conditioned critical curve.** The cheapest way for $\mu_*$ to supply early mass $\kappa\le x_0$ determines the sharp prefix threshold separating the relaxation from Shitov's value $S$:
   $$
   \alpha_{\mathrm{crit}}(\kappa)=
   \begin{cases}
   50\kappa/129,&0<\kappa\le 25/516,\\
   (25/258+2\kappa)^2/2,&25/516\le\kappa\le 25/129,\\
   +\infty,&25/129<\kappa\le 1/2.
   \end{cases}
   $$
   Specifically $\alpha_{\mathrm{crit}}$ equals $1/258$ at $\kappa=1/100$, $625/33282$ at $\kappa=25/516$, $146689/3328200$ at $\kappa=1/10$, and $15625/133128$ at $\kappa=25/129$. Every strongly connected synchronizing DFA sequence satisfying $\lambda_{\lceil\kappa n\rceil}\le\alpha n^2+o(n^2)$ for fixed $\kappa\in(0,1/2]$ and $\alpha<\alpha_{\mathrm{crit}}(\kappa)$ admits a strict uniform cubic reduction below $S$ (in particular both $\kappa^2/2$ from paths and $\kappa^2$ from full cycles lie below $50\kappa/129$ for small $\kappa>0$).
