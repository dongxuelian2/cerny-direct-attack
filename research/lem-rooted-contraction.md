---
id: L-ROOTED-CONTRACTION
status: proved
statement: "Let B be rooted on n states, C the intersection of its minimum images, |C|≥2, s=n−|C|. Suppose for every row y on C some B-word g of length 1 to n has ∑_{x∈C,xg∈C}|y(xg)−y(x)|²≥λ|g|∑_{x∈C}(y(x)−mean(y))² with λ>0. Put ρ=min(λ/8,1/(8n max(1,s))). For every centered row z of norm ≤n supported on a B-minimum image, a convex combination R of B-words of length ≤n+⌈6 ln(n)/ρ⌉ has ‖zR‖≤n⁻²."
requires: [D-DELETION-KERNELS, L-ROOTED-CLIQUES]
---

# Averaging rows when the supporting clique changes

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and [L-ROOTED-CLIQUES](lem-rooted-cliques.md)

Write $\mathcal I=\mathcal I(B)$. A single $B$-word is an isometry
on rows supported on a single $I\in\mathcal I$, since it maps that
set bijectively to another member. Averages of such rows may be
supported on many different cliques. We keep a finite list of rows
and change their decomposition on $C$ after each step.

## Common coordinates

Represent the current row as $\sum_i p_i z_i$, where the $p_i>0$
sum to one and $z_i$ is supported on $I_i\in\mathcal I$. Begin
with $z$ alone. The individual rows may have nonzero sum, but the
current row has sum zero. Arrange that all $z_i$ coincide on $C$,
with common restriction $y$. Put

$$
 E=\sum_i p_i\|z_i\|^2,\qquad
 V=\sum_i p_i\sum_{x\notin C} z_i(x)^2,\qquad
 \bar y=|C|^{-1}\sum_{x\in C} y(x).
$$

For a $B$-word $g$, replace each term by two of half weight, using
$z_i$ and $z_iM_g$ on $I_i$ and $I_i g$. Energy $E$ is unchanged.
On $C$, replace each entry by the weighted mean at that coordinate
over the entire new list. This step is legitimate because every
supporting clique contains $C$. The current row remains exactly

$$
 \left(\sum_i p_i z_i\right)(I+M_g)/2 .
$$

The decrease of energy is at least

$$
 \tfrac14\sum_i p_i
     \sum_{c\in C}|(z_iM_g)(c)-y(c)|^2.                   \tag{1}
$$

Indeed within each two-term group the variance at $c$ is one
quarter of its squared difference. Replacing the two means by
a common mean can only remove more energy. Later operations act
on the represented row by linearity. The individual rows after
redistribution need no word representatives.

## Choosing a word

Assume $E>0$. If $\sum_{c\in C}(y(c)-\bar y)^2\ge E/2$, use the
hypothesis. For $x,xg\in C$ the entry of $z_iM_g$ at $xg$ is
exactly $y(x)$ for every $i$ by injectivity on $I_i$. Distinct
such $x$ give distinct output coordinates. Thus (1) is at least
$\lambda |g|E/8$.

In the other case $V+|C|\bar y^2>E/2$. The sum of the entries
outside $C$ in the current row is $-|C|\bar y$, so

$$
 \sum_{x\notin C}\sum_{i:x\in I_i}p_i(z_i(x)-\bar y)^2
 \ge V+2|C|\bar y^2>E/2 .
$$

In particular $s>0$. Replacing $\bar y$ by $y(c)$ and averaging
over $c\in C$ only increases the left side. Hence some $x\notin C$
and $c\in C$ have

$$
 \sum_{i:x\in I_i}p_i(z_i(x)-y(c))^2>E/(2s).
$$

This $x$ lies in a minimum image and therefore in the sink.
A $B$-word $g$ of length between one and $n$ takes it to $c$.
In every indicated term $(z_iM_g)(c)=z_i(x)$, again by injectivity.
Thus (1) is at least $E/(8s)\ge |g|E/(8ns)$.

## Cost

Each step leaves energy at most $E\exp(-\rho|g|)$. Its initial
value is at most $n^2$. Stop at energy at most $n^{-4}$.
Before the last step the total length is less than $6\ln(n)/\rho$.
The product of the averaging operators is a convex combination
of words within the stated budget. The squared norm of the
represented row is at most the energy by convexity. This proves
the estimate without returning to the original clique after
each contraction. The [reset application](thm-rooted-subcubic.md)
pays separately for a word reaching minimum rank.
