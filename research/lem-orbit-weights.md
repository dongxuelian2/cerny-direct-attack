---
id: L-ORBIT-WEIGHTS
status: proved
statement: "On n states let P be a permutation orbit of size m≥2, O its complement and J the matrix averaging each orbit. Let W be stochastic, sending at least half of each outside row into P. For V=(1−δ)W+δM_f, 0≤δ≤1/2 and any word f, there is a unique nonnegative row πδ equal to one on P with πδ VJ=πδ. It has mass ≤5n and ‖πδ−π₀‖₁≤24δn. For W=(M_u+M_v)/2 with disjoint R_w={x∈O:xw∈O}, e=|R_u|+|R_v| and q the lcm of orbit sizes in O (1 if empty), the entries of π₀ have a common denominator D≤2q(4n)^e."
requires: [D-ACTIONS]
---

# Stationary weights with few residual transitions

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md)

The average $J$ is a projection onto rows constant within each
permutation orbit. We use it first as an exact matrix. Its
approximation by short permutation words enters the
[growth argument](lem-orbit-gain.md).

## The outside equations

Write $[P]$ for the indicator row. Each row indexed by $O$ sends
at least half its mass to $P$ under $W$. Under $V$ at least a
quarter enters. Write $D_\delta$ for the $O$-by-$O$ block of $VJ$
and $c_\delta$ for $[P]VJ$ restricted to $O$. For signed rows on
$O$ the $\ell^1$ operator norm of $D_\delta$ is at most $3/4$.
Consequently
$$
 \alpha_\delta=c_\delta (I-D_\delta)^{-1}
              =\sum_{j\ge0} c_\delta D_\delta^j
$$
is the unique solution of the outside equations. It is nonnegative
and has mass at most $4m$. Put $\pi_\delta=[P]+\alpha_\delta$
with the second row extended by zero. The output mass on $P$ is
$m$ by conservation, and the final $J$ restores unit entries
there. This proves existence, uniqueness and the mass bound.
At $\delta=0$ the sharper norm bound $1/2$ gives
$\|\pi_0\|_1\le3m$.

The difference $\pi_\delta-\pi_0$ vanishes on $P$. Subtract
the two equations on $O$ and use the norm bound to get
$$
 \|\pi_\delta-\pi_0\|_1
 \le\tfrac34\|\pi_\delta-\pi_0\|_1+
        \delta\|\pi_0(M_f-W)J\|_1
 \le\tfrac34\|\pi_\delta-\pi_0\|_1+6m\delta .
$$
This proves the perturbation estimate.

## A small system of integer equations

Now specialize to $W=(M_u+M_v)/2$. Disjointness of the two
missed sets gives the required lower bound of one half for entry
from each outside point. For a product of several stages the
[rank argument](lem-orbit-stages.md) bounds the denominator
in a different way.

Let the orbits in $O$ be $C_i$ of sizes $s_i$ and write $x_i$
for the common entry of $\pi_0$ on $C_i$. Let $d_{ij}$ count
transitions from $C_i$ to $C_j$ by the two words, counted with
multiplicity. Let $c_j$ count transitions from $P$ to $C_j$ in
the same way. Then
$$
 2s_j x_j=c_j+\sum_i d_{ij}x_i,\qquad \sum_{ij}d_{ij}=e.
$$
Use the indices $i$ with $\sum_j d_{ij}>0$ as active indices.
There are at most $e$ of them. The equations at active indices
involve only active unknowns. Their square integer matrix is
nonsingular. Indeed any homogeneous solution extends to the other
indices by their equations, contradicting uniqueness for signed
outside rows unless the solution is zero.

Each row of this smaller matrix has sum of absolute values at
most $2n+e\le4n$. Its absolute determinant $d$ is at most $(4n)^e$
by the determinant bound using row norms. Use $d=1$ for the empty
matrix. All active entries have denominators dividing $d$. Each
other equation requires just one additional division by $2s_j$.
Thus $D=2qd$ clears all denominators. This estimate depends on
the number of transitions staying outside, even if the words have
large defects. Only $\pi_0$ needs this estimate.
