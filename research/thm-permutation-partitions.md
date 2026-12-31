---
id: T-PERMUTATION-PARTITIONS
status: proved
statement: "In a synchronizing n-state DFA with transitive permutation letters suppose averaging within k nonempty parts is in the convex hull of permutation words through length L≥2n. Then the squared displacement parameter ψ_L of L-PERMUTATION-EXTENSION is at least min(1,√L/(n k^(3/2)))/2304 and rt=O(n log(n) max(L,n k^(3/2)√L)). In particular a permutation word of length b≥1 with k cycles gives rt=O((bn²+√b k^(3/2)n^(5/2)) log n), with arbitrary singular letters."
requires: [D-ACTIONS, L-PERMUTATION-DISPLACEMENT, L-PERMUTATION-EXTENSION]
---

# Subcubic reset from a partition of the permutation action

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md),
[L-PERMUTATION-DISPLACEMENT](lem-permutation-displacement.md) and
[L-PERMUTATION-EXTENSION](lem-permutation-extension.md)

The partition need only admit one inexpensive averaging operator.
There is no requirement that the entire alphabet preserve it.
For example, a permutation subgroup of directed diameter at most
$L$ in the given letters provides the operator on its orbits by
averaging all its elements. The full permutation group can have
much larger diameter.

## Comparing displacements

Let $P$ average within the $k$ parts. For a centered unit row $y$ put
$z=yP$ and $D=\max_{|g|\le L}\|yM_g-y\|^2$ over permutation words.
Convexity gives $\|z-y\|^2\le D$. If $D<1/2$, then
$\|z\|^2\ge1/2$ by orthogonal projection. In particular $z$ is
nonconstant. It has at most $k$ values, while

$$
 \|zM_g-z\|\le 2\|y-z\|+\|yM_g-y\|\le 3\sqrt D
$$

for every such $g$. Applying the displacement lemma to $z$ gives

$$
 \psi_L\ge \frac{1}{2304}
       \min\left(1,\frac{\sqrt L}{n k^{3/2}}\right).       \tag{1}
$$

The same conclusion holds when $D\ge1/2$. Inserting (1) in the
extension lemma proves the first reset estimate.

## A permutation word

Suppose a permutation word of length $b$ acts by $a$, with cycles
of lengths $s_1,\ldots,s_k$, including fixed points. Write $M$
for its permutation matrix. The product

$$
 P=\prod_{i=1}^k\frac{I+M+\cdots+M^{s_i-1}}{s_i}
$$

is the projection onto rows constant on each cycle. On a given
cycle its own factor averages exactly, and every other factor
preserves that average. Expanding the product gives a convex
combination of words through length $b(n-k)$. Thus
$L=\max(2n,b(n-k))\le 2bn$ suffices. This proves

$$
 \operatorname{rt}
 =O\left((bn^2+\sqrt b\, k^{3/2} n^{5/2})\log n\right).
$$

In particular $bk^3(\log n)^2=o(n)$ gives a subcubic bound.
With one permutation letter this allows
$k=o(n^{1/3}/(\log n)^{2/3})$. Conversely a positive cubic
threshold requires $bk^3=\Omega_\varepsilon(n/(\log n)^2)$
**for every permutation word** of positive length. All implied
constants in the upper bounds are absolute.

For few parts the [cut argument](thm-permutation-cuts.md) gives
a different estimate using short permutations within the parts.
Both arguments use exact finite group actions. Neither requires
a bound on the defect of an individual singular generator.
