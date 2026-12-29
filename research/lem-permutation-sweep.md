---
id: L-PERMUTATION-SWEEP
status: proved
statement: "Let B permute m≥2 labels transitively. Suppose every real row y has a B-word u of length 1 to h with ‖yM_u−y‖²≥λ|u|(max y−min y)² for λ>0. A designated label can be removed at cost g≥1, simultaneously permuting the surviving labels by a fixed permutation. Starting with all labels, some sequence removes them all within O(h+m(g+1/λ)log m) letters or removal cost."
requires: [D-ACTIONS]
---

# Visiting every label at a prescribed operation

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md)

At each step the letters of $B$ just move the marked points by
permutations at unit cost. The additional operation erases the mark
at a specified position $p$ if present, and then permutes all positions
by a fixed permutation. This operation may be repeated. The estimate
depends on **range** even for rows with nonzero mean.

## Reducing the remaining mass

Write $N$ for the matrix of the additional operation on rows.
It is the permutation matrix with the row at $p$ set to zero.
Start at the all-ones row, and allow convex combinations of sequences
of operations. The represented row $y$ stays nonnegative. Put
$E=\|y\|^2$ and stop when $E<1/m$.

If $y(p)\ge\frac12\sqrt{E/m}$, apply the additional operation.
The squared norm decreases by $y(p)^2\ge E/(4m)$ at cost $g$.

Otherwise the range is at least $\frac12\sqrt{E/m}$ since some
coordinate is at least $\sqrt{E/m}$. Choose $u$ by the hypothesis
and use the average of doing nothing and applying $u$. Then

$$
 \left\|y\frac{I+M_u}{2}\right\|^2
 = E-\frac14\|yM_u-y\|^2
 \le E\left(1-\frac{\lambda |u|}{16m}\right).
$$

The price is $|u|$. In either case the new energy at price $c$
is at most $E\exp(-\rho c)$ for
$\rho=\min(1/(4mg),\lambda/(16m))$. The initial value is $m$. The first
step bringing the energy below $1/m$ ends within total cost
$2\ln(m)/\rho+\max(h,g)$.

At that point the mass of the row is at most $\sqrt{mE}<1$.
Each term of the convex combination has a nonnegative **integer**
mass, the number of surviving marks. Thus some actual sequence
of at most the charged cost removes every mark.

## Application to a partition

Suppose a set of states $T$ is invariant under $B$, with one
nonempty fibre in $T$ per label, and $B$ induces the given
permutations of the labels. Suppose some $B$-word of length at
most $g$ maps the fibre of $p$ to one point. Use this word for
the additional operation with its actual label permutation.
Each original fibre whose mark has been removed now has a
singleton image. Indeed up to removal it has stayed inside
the corresponding moving fibre, and a singleton stays a singleton.
Other collapses can be ignored. The resulting word thus has rank
$m$ on $T$.

The [range estimate](lem-permutation-rate.md) supplies the
hypothesis from separated distance levels. A bound only on
the squared distance of $y$ from the constant rows could be
much smaller when just the designated position has weight zero.
