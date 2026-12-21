---
id: T-TRIANGLE-PATH
status: proved
statement: "In the strongly connected synchronizing triangle-hole case h≥2 with full next-layer family {A₀,A₁,C₀,C₁}, c(S)≤h+4 for all (n−4)-sets."
requires: [D-TRIANGLE-HOLES, L-JOHNSON-COMPONENT]
---

# Two actual layers and letter squares on the four-row Johnson path

[Route](main-short-pairs.md) · Uses [D-TRIANGLE-HOLES](def-triangle-holes.md), [L-JOHNSON-COMPONENT](lem-johnson-component.md)

<a id="problem4-triangle-exchange-four-path"></a>

**Analytic proof.** For the same graph, let h≥2, J be allowed to be empty, and the complete independent set family s of P_(h+1) has the shape 3. Renumber them as F={A₀,A₁,C₀,C₁}. Then each set S within the family s satisfies

$$
                       \boxed{c(S)\le h+4.}             \tag{TE-path}
$$

Here, the Johnson graph of F is the path C₀—A₁—A₀—C₁, Z=⋃F=Q\{u₂}.
Different from the previous section, C₂ outside of Z is indeed Johnson adjacent to A₀ and A₁, so (JEB) cannot be used directly in this case.

**In practice, only the C th row in the second layer may be missing.** Assume c(S)≥h+5 holds; then the cumulative actual image satisfies
R₃=F, |R₂|=3, |R₁|≥2, R₁f⊆R₂, R₂f⊆F.
If R₂ is missing A₀ or A₁, and the remaining three rows already cover Z, then all letters will result in Z being mapped to Z, which violates the property of strongly connectedness. Therefore, due to symmetry, it can be assumed that R₂={A₀,A₁,C₁} is missing C₀.
These three rows still cover Z\{u₀}; the only possible exit for Z must be such that some original letter g satisfies u₀g=u₂.

**Two forms of coercion for exiting the letter.** C₀g is independent within G and contains u₂; therefore, C₀g=C₂.
Due to the injectivity of g onto M and (J+x₀)g=J+x₂, there are only two possibilities:
Jg=J, x₀g=x₂, or Jg=(J−q)+x₂, x₀g=q, q∈J.
A₁g∈F also contains J+x₂, therefore x₂g∈{x₀,x₁}.
If it is the second type of J image, then for A₀g=Jg+{x₁g,x₂g} to complement q, x₁g=q=x₀g must be the only option, which contradicts the injectivity on M. Therefore, it can only be

$$
 Jg=J,\quad x_0g=x_2,\quad x_2g=x_\ell,\quad
 x_1g=u_\ell,\quad u_1g=x_\ell,\qquad \ell\in\{0,1\}.    \tag{TE-exit}
$$

The latter two equations are respectively enforced by A₀g∈F and C₁g∈F: if x₁g is another x point, then A₀g will become A₂ outside of F; the row containing u_ℓ in F consists only of C_ℓ.

When ℓ=1, the original G non-edge x₀x₁ becomes x₂u₁ through g, and then is immediately merged again through the same original letter g, thus d(x₀x₁)≤|gg|=2≤h results, which leads to a contradiction. When ℓ=0, A₀g=C₀, and C₁g=C₀.
At this point, at most one of the three rows from R₂ will remain in R₂ through g, but R₁g⊆R₂ requires that at least two rows remain, which violates the exit capacity specified by (PFX). Since neither outcome is possible, all original letters remain within the true subset Z. The strongly connected property leads to a final contradiction, thus proving (TE-path). Neither the corank of letters nor the budget for the initial and final layers were utilized in this proof.

**Related checks.** [check_triangle_exchange.cpp](../scripts/problem4/check_triangle_exchange.cpp)
