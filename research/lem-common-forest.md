---
id: L-COMMON-FOREST
status: proved
statement: "In a finite bipartite incidence graph H,F with |N_F(A)|≥|A|+1 for each nonempty A⊆H, each vertex of H can select two distinct neighbours so the selected pairs form distinct edges of a forest on F."
requires: [T-INTEGRAL-CHARGES]
---

# A single forest for rows and word images

[Route](main-budgets.md) · Uses [T-INTEGRAL-CHARGES](thm-integral-charges.md)

<a id="problem4-common-forest"></a>

Use the decomposition $H,F,W$ in (IC4) for any finite graph $G$.
One may choose, simultaneously for every $a\in H$, two distinct
neighbours in $F$ so that the chosen pairs form a forest on $F$,
with distinct edges indexed by $H$. This uses just the strict
expansion $|N_F(A)|\ge |A|+1$ for nonempty $A\subseteq H$.

**Proof of the selection assertion.** Induct on $|H|$, the cases
zero and one being immediate. If some nonempty proper subset $A$
has equality, first select its tree on $N_F(A)$. Contract those
vertices to one vertex. For a nonempty set $D$ of remaining
indices whose neighbourhood meets the contracted set, apply
strict expansion to $A\cup D$. It gives at least $|D|$ neighbours
outside the contracted set, as required. For the other $D$ the
old bound persists. Use induction and lift each contracted
endpoint to any of its original choices. Expanding a vertex of
a forest to a tree preserves acyclicity. If all proper nonempty
subsets have at least two extra neighbours, choose an arbitrary
edge for one index and contract it. The other neighbourhoods
lose at most one vertex. Induction and expansion finish the proof.

Fix **any** such forest. For an independent set $Y$ write $A=Y\cap H$,
$V_A$ for the endpoints of its forest edges, and $c(A)$ for the
number of components of those edges on $V_A$, with $c(\varnothing)=0$.
Then
$$
 \boxed{\alpha(G)-|Y|=
 c(A)+|(F\setminus Y)\setminus V_A|
      +\alpha(G[W])-|Y\cap W|.}                                  \tag{FT1}
$$
Indeed $V_A\subseteq F\setminus Y$, $|V_A|=|A|+c(A)$ and
$\alpha(G)=|F|+\alpha(G[W])$. All three terms are nonnegative.
The same choice of forest therefore works for every $Y$, including
all transported compatible sets at the given cut. For a fractional
row in (IC7) with $A=H\cap\operatorname{supp}y$, one has
$|N_F(A)|-|A|\ge c(A)$. In particular when the gap is at most
the minimum positive coordinate and $A$ is nonempty, these edges
form one subtree and its endpoints are exactly $N_F(A)$.

## One unit below a unique maximum

Suppose $G=G_t$ with $U_{t-1}=Q$, $\alpha(G)=s+1$ and unique
maximum set $B$. For each actual row $Y$ through $t$ the following
are the only possibilities, by (FT1).

* If $Y$ uses an edge, its edges form one subtree. It omits exactly
  their endpoints from $F$ and uses $B\cap W$ on $W$ by uniqueness.
* Otherwise it misses one vertex of $F$ and uses $B\cap W$, or
  it contains all of $F$ and has deficit one on $W$.

There are at most two parts among the nontrivial trees and the
residual part $W$ (count the latter when $Z\ne\varnothing$).
Indeed some pair in $B$ first appears at $t$, since otherwise
every letter preserves $B$. Every part has an outside point
present by $t-1$. A row containing that point can miss members
of $B$ only in the indicated part, so the pair must meet it.
This argument uses uniqueness of the integral maximum alone.

If $G$ is triangle-free and $\chi_B$ is the unique fractional
optimizer, then $W$ is empty. In fact $\delta=0$ by (IC5),
and a nonempty $W$ would permit a second optimizer at half on $W$.
