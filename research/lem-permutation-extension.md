---
id: L-PERMUTATION-EXTENSION
status: proved
statement: "In a synchronizing n-state DFA (n≥2) let L≥1 be an integer and ψ,λ>0. If every centered real row y has a permutation word g of length ≤L with ‖yM_g−y‖²≥ψ‖y‖², set R=2n−2+L⌈24 ln(n)/ψ⌉. Alternatively if each such y has g with 1≤|g|≤L and ‖yM_g−y‖²≥λ|g|‖y‖², set R=2n−2+L−1+⌈24 ln(n)/λ⌉. In either case each nonempty proper set has a larger preimage within R letters and rt≤1+(n−M)R where M is the largest fibre of a letter. In the first case rt≥εn³, n≥8/ε and L≤εn²/4 imply ψ≤48L ln(n)/(εn²)."
requires: [D-ACTIONS]
---

# From Euclidean displacement to a strict extension

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md)

Use the Euclidean norm. A centered row has coordinate sum zero.
A permutation word uses only the permutation letters. For $L\ge1$
put

$$
 \psi_L=\min_{y\mathbf1=0,\ \|y\|=1}
          \max_{g\ {\rm permutation\ word},\ |g|\le L}
          \|yM_g-y\|^2.
$$

It is positive exactly when the permutation letters act transitively.
A nonconstant row constant on each orbit obstructs positivity.
Conversely a vector fixed by every letter of a transitive group is
constant, and the minimum is attained by compactness. In the first
case take any $0<\psi\le\psi_L$. The second case measures squared
displacement per letter of the particular word chosen for $y$.

## A small norm suffices

Fix a nonempty proper set $T$ and an integer row $z$ of sum zero
with $\|z\|\le n$ and $z\mathbf1_T\ne0$, using a column for $T$.
For any nonzero centered row $y$ choose a word $g$ as in the hypothesis.
Write $a=\psi$ in the first case and $a=\lambda|g|$ in the second.
Then

$$
 \left\|y\frac{I+M_g}{2}\right\|^2
 =\|y\|^2-\tfrac14\|yM_g-y\|^2\le\exp(-a/4)\|y\|^2 .
$$

Apply this operation to $z$ and its successors until zero is reached
or the sum of the $a$ reaches $24\ln n$. In the first case this takes
at most $\lceil24\ln(n)/\psi\rceil$ steps. In the second, immediately
before the last step the total length is less than $24\ln(n)/\lambda$
and the last word costs at most $L$. Thus in either case the total
length is at most $C=R-(2n-2)$. The resulting row $u$ lies in the
convex hull of $zM_w$ with $|w|\le C$ and has squared norm at most
$n^2\exp(-6\ln n)=n^{-4}$.

Choose a basis of the span of all columns $M_b\mathbf1_T$ for
permutation words $b$, consisting of such columns $x_1,\ldots,x_j$
with $|b|\le n-1$. This follows by taking spans through successive
lengths, starting with dimension one. Equality in one step implies
invariance and hence stabilization.

For **every** permutation word $w$, some $zM_w x_i$ is nonzero.
Indeed the span includes the translate by the inverse of the
permutation $w$, and $z\mathbf1_T\ne0$. Inverses are used only to
prove nonvanishing. If no positive value occurred for $|w|\le C$,
integrality would give

$$
 zM_w\sum_{i=1}^j x_i\le -1
$$

for all those words. This also holds for $u$ in their convex hull,
contradicting $\|u\|\,\|\sum_i x_i\|\le n^{-2} n^{3/2}<1$.
Thus $zM_{wb}\mathbf1_T>0$ for some actual permutation word of
length at most $C+n-1$. This use of a basis avoids any lower
bound on the coefficient of the identity in a convex combination.

## Returning to arbitrary singular letters

For a nonempty proper $S$ take a shortest word changing its preimage
size. Such a word exists by synchronization. Its length is at most
$n-1$ by the same increasing-span argument applied to **all** letters
and the column $\mathbf1_S-(|S|/n)\mathbf1$. The test for change is
a nonzero sum of the resulting column. This is the usual
[short change argument](thm-positive-defects.md).

Write the word $fv$ with $f$ its first letter, and set $T=v^{-1}S$.
Then $|T|=|S|$ and $f$ is singular. The integer row
$z=\mathbf1^{\mathsf T}M_f-\mathbf1^{\mathsf T}$ has sum zero,
$z\mathbf1_T\ne0$ and squared norm at most $n^2-n$, by summing
squares of the fibre sizes. The preceding argument supplies a
strictly extending word $fwbv$ of length at most $R$.
Starting with the preimage of a single state under a letter
attaining $M$, prepend these words until the preimage is $Q$.

In the first case $\operatorname{rt}\le n(2n+L)+24nL\ln(n)/\psi$.
Under the cubic hypothesis the first term is at most half the
lower bound, proving the necessary inequality for $\psi$.

The [partition theorem](thm-permutation-partitions.md) gives explicit
values of $\psi$. The [transitive bound](thm-transitive-subcubic.md)
provides a value of $\lambda$ from the largest pair merging length.
The argument uses arbitrary fibre sizes and counts all letters of
the resulting words.
