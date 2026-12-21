---
id: L-UNCOVERED-RANK
status: proved
statement: "For the proposed delay L=3m the uncovered-point propagation bound applies to all compatible rows at a cut even when no partition into inverse cliques has been found."
requires: [L-UNCOVERED, T-OMISSION-RACE]
---

# A second obstruction even when no transversal is known

[Route](main-budgets.md) · Uses [L-UNCOVERED](lem-uncovered.md), [T-OMISSION-RACE](thm-omission-race.md)

There is a different way to observe the same internal
directions. For three $D$-sets let $M(B,Y,Z)$ consist of the
states belonging to at least two of them. Two points of $M$
lie together in some one of the three sets. Thus for members
of $\mathcal A_i$ their majority set is compatible at $t+i$.
Its signed deficit is
$$
                \delta(B,Y,Z)=D-|M(B,Y,Z)|.
$$
A negative value supplies the next gain immediately.
Fix $B\in\mathcal A_i$. For words with $t+i+|w|<c(S)$ let
$$
           H_w[Y,Z]=\delta(Bw,Yw,Zw)\qquad(Y,Z\in\mathcal A_i).
$$
One may use a subfamily containing $B$ whose indicators span
the original row space at this cut. Each matrix is symmetric
with zero diagonal. Its entries are nonincreasing as letters
are appended. Indeed the old majority maps injectively into
the new one. The decrease counts precisely the output states
having suppliers from at least two different exclusive parts
and no supplier in the old majority. Here the exclusive part
of a set consists of its points absent from both other sets.

Write $n_+$ for the number of strictly positive eigenvalues
with multiplicity. For **arbitrary real coefficients**, including
negative ones, we have
$$
 \boxed{\dim K_i(B)\le
   n_+\!\left(\sum_w\lambda_w H_w\right)
                \quad\text{if }\sum_w\lambda_w=1.}              \tag{UP8}
$$
Only finitely many words need be used. To prove it, write
$v_Y=\chi_Y-\chi_B$. Expanding intersections gives the identity
$$
  H_w[Y,Z]=
    \langle (v_YD_w)_{Bw},(v_ZD_w)_{Bw}\rangle
     -\langle (v_YD_w)_{Q\setminus Bw},(v_ZD_w)_{Q\setminus Bw}\rangle.
$$
Indeed the two terms count points missed by both sets inside
the base and points used by both outside. Choose a linear
section assigning to $v\in K_i(B)$ coefficients $c_Y(v)$
with $\sum c_Y(v)v_Y=v$. On that same coefficient space
**every** $H_w$ has the same positive definite restriction,
since $vD_w$ is supported on $Bw$ with its norm unchanged.
This proves (UP8) by the inertia principle. It also proves
that the differences $H_w-H_{w'}$ vanish as bilinear forms
on this common subspace. Different words need not preserve
the same individual triples.

For a combinatorial consequence, draw an edge $YZ$ where
$H_w[Y,Z]\ne0$. Removing a vertex cover leaves a zero principal
submatrix. Thus every such cover has size at least
$\dim K_i(B)$, by projecting the positive subspace onto the
removed coordinates. Before the next gain the edges represent
strictly positive deficits. If the rank surplus is positive,
**every** allowed word must preserve at least one positive
deficit in the chosen spanning family or produce a gain.
The signed version (UP8) tests their simultaneous persistence
even when none of the separate graphs gives a contradiction.

## A cut for the proposed linear delay

Take $L=3m$, $n\ge3m+1$, $t+k\le L-1$, and suppose $c(S)\ge L$.
At $i=k$ the union is full. Compute a lower bound $b\ge0$
for $a_k-k$ from (UP1), or use the actual dimension. If
$a_k=n-1$, use $b=D-1$ directly. Here are the alternatives
with no prescribed suffix cover.

* If $R_k$ is empty, $b=0$ and a partition is forced on the
  compatible family. If $t$ was the first gain to size $D$,
  the span grows by exactly one each step from a unique initial
  set. The common arrival and omission languages follow by
  the leading coefficient argument: at each step the quotient
  by the preceding span is one-dimensional and a letter maps
  one quotient to the next. For a first binary change, choose
  one word attaining it and use its prefixes as the successive
  generators. Changing a single letter gives a coefficient
  zero or one because the final change has just one possible
  nonzero value.
* If $R_k$ is nonempty, it propagates by (UP2) up to the
  proposed horizon. For $b>0$ every $B\in\mathcal A_k$
  must put at least $b+1$ states in the intersection (UP3)
  and every signed test in (UP8) must have at least $b$
  positive eigenvalues. One can use all $|w|\le L-1-t-k$.
  While the maximum size remains $D$, (UP7) gives the
  deadline for the next gain or compression.

Thus a unit of extra rank has a specific cost even when
there is no partition. The unresolved possibility is that
the uncovered region can grow up to the next gain while the
same internal directions persist. The deadline (UP7) alone
can still cost more than three letters per gain.
