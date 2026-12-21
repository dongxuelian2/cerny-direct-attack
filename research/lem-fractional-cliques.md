---
id: L-FRACTIONAL-CLIQUES
status: proved
statement: "For P_h the graph of pairs mergeable within h letters, let ℘_h consist of nonnegative rows of mass ≤1 on every clique. Every length-t word maps ℘_{h+t} into ℘_h by pushforward."
requires: [D-AVOID-COMPRESS]
---

# Fractional occupancy and growth of short-pair cliques

[Route](main-arrivals.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-fractional-clique"></a>

Use the short-pair graphs $P_h$ with $P_0$ empty. In the following
arguments a clique includes the possibility of a singleton. Consider
the fractional stable set polytope with **all clique inequalities**
$$
 {\cal P}_h=\{x\in{\mathbb R}_{\ge0}^{Q}:
                  x(C)\le1\text{ for every clique }C\text{ of }P_h\}.
$$
Let $\beta_h=\max_{x\in{\cal P}_h}x(Q)$ and let $d_h$ be the affine
dimension of its optimal face. Each step uses the actual alphabet.
For any word $w$ of length $t$,
$$
                         {\cal P}_{h+t}D_w\subseteq{\cal P}_h .      \tag{FC1}
$$
Indeed the full preimage of a clique is a clique when nonempty.
This is why constraints of size greater than two matter even when
the starting graph is triangle-free.

The use of the dimension of an optimum face to bound plateaus
has a precedent in [Gonze and Jungers, Theorem 3.8](https://arxiv.org/pdf/1410.4034#page=14)
for the synchronizing probability function. Their columns are
actual word fibres. Here we impose inequalities on every clique
of the short-pair graph. The edges of a clique can have different
merging words. The pullback rule (FC1) lets us work with this
larger constraint family at all depths.

**Strict change at each layer.** In a synchronizing automaton, as
long as $\beta_h>1$ the pair $(\beta_h,d_h)$ decreases strictly in
lexicographic order. If $\beta_{h+1}=\beta_h$ the optimal faces
are nested. At equal dimension their affine hulls would agree
and (FC1) would make the common hull invariant under all letters.
A reset would put $\beta_h e_z$ in this hull for some $z$.
To obtain a contradiction take an optimizer in the relative
interior of the optimal face.
Some clique inequality is tight there, or we could increase all
coordinates slightly. That equality holds on the whole face and
the reset row has sum either zero or $\beta_h>1$ on that clique.

For $s=|S|\ge2$ we have $\beta_h\ge s$ whenever $h<c(S)$.
One can also restrict to $x\in\{0,1/r,\ldots,1\}^Q$ for any
positive integer $r$, taking the affine hull of all maximizers.
Under strong connectivity this discrete version has strict change if the maximizers
lie in a proper affine subspace of their mass hyperplane. Indeed
a reset followed by paths to each point would place all coordinate
vectors scaled by the optimal mass in the common hull. Otherwise
the invariant-hull argument alone gives no strict change.
The continuous optimum avoids that issue.
