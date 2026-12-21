---
id: L-TRANSPORT-EXPANSION
status: proved
statement: "In decomposition (IC4), for clique-feasible y with positive coordinates ≥λ>0 and A=H∩supp y, the optimal mass gap is at least the gap on W plus λ(|N_F(A)|−|A|) plus the missing mass on F∖N_F(A)."
requires: [T-INTEGRAL-CHARGES]
---

# Expansion paid by the minimum positive coordinate

[Route](main-budgets.md) · Uses [T-INTEGRAL-CHARGES](thm-integral-charges.md)

<a id="problem4-transport-expansion"></a>

Apply the decomposition (IC4) to any graph $G$ and any feasible
$y$. Put $A=H\cap\operatorname{supp} y$, $N_F(A)=R(A)\cap F$,
and assume all positive coordinates of $y$ are at least $\lambda>0$.
Then
$$
\begin{aligned}
 \Gamma(G)-y(V(G))\ \ge\ &
    \Gamma(G[W])-y(W)\\
    &+\lambda(|N_F(A)|-|A|)
     +\sum_{b\in F\setminus N_F(A)}(1-y_b).                     \tag{IC7}
\end{aligned}
$$
Indeed, match $A$ into $N_F(A)$, assign every remaining neighbour
to an adjacent point of $A$, and sum the edge inequalities.
This proof optimizes the assignment on the **hit** set and hence
charges one extra coordinate for each connected component on
$A\cup N_F(A)$, using just the edges across the two sides.
The strict expansion proved above applies to each component.
At gap less than one every point of $F$ is hit, as can also be
seen by reserving any specified label before matching all of $H$.

For $G=P_h$ take $y=xD_w$, $x\in\mathcal K_l$, $l+|w|+h\le T$.
One may use the minimum positive coordinate of $x$ for $\lambda$.
When $x$ has full support, $A=H\cap Qw$ independently of the
particular weights. The same reasoning applies to $G=G_{l+|w|}$
on the reached vertices. Thus one inequality tests the images
of the whole state set even when all that is known about the
initial set is a fractional occupancy bound.

## The delay between first omission from a larger set and from Q

Assume the hypotheses of (FB11), with $|X|=2m-1$, and suppose a
compatible $(s+1)$-set $B$ exists at $t=m+1$. Write $k=m-1$.
For $0\le i\le k$ take **any** graph
$$
              P_{2m-2-i}\subseteq G\subseteq G_{m+1+i}.
$$
The following sets in its decomposition are independent of this
choice:
$$
\begin{aligned}
 H_i&=Q\setminus\bigcup_{|u|\le i}Bu,\\
 F_i&=\bigcap_{|u|\le i}Bu .
\end{aligned}                                                   \tag{IC8}
$$
For every $w$ of length at most $i+1$ put $A=Qw\cap H_i$. Then
$$
 \boxed{F_i\subseteq Qw,\qquad
 A\ne\varnothing\ \Longrightarrow\
 |N_G(A)\cap F_i|=|A|+1.}                                       \tag{IC9}
$$
In the nonempty case the bipartite incidence graph on these
points and neighbours is connected. Each of its vertices has a
single supplier under $w$, in $X$. The set of neighbours in $F_i$
is identical for every intermediate graph, by nesting.

**Proof.** Each $G$ is triangle-free. Its optimum is $s+1$
by $B$ and the matching in $P_{m-1}$. The integer and fractional
optima agree, so $\delta=0$ by (IC5). The decomposition fixes $H$
to zero and $F$ to one on the optimal face. All coordinates on
$W$ can vary: compare $\chi_B$ with the optimizer using $1/2$
throughout $W$, since $|W|=2|Z|$. By (LB4) the $Bu$ through
depth $i$ span this whole face affinely. Indeed they are feasible,
and the pullbacks of a cost-$s+1$ partition of $P_{m-1}$ through
$k-i$ steps are cliques of $P_{2m-2-i}$. The resulting equations
bound the dimension by $i$. This proves (IC8).

At depth $m$ put one on $J$ and $1/2$ on $X$. Its mass is
$s+1/2$. Transport by $w$ gives a feasible $y$ for $G$ since
$m+|w|\le m+1+i$. Apply (IC7) with $\lambda=1/2$ and gap $1/2$.
For nonempty $A$, strict expansion forces equality and connectivity.
Each member of $A$ has a neighbour in $F_i$, which must be hit.
Both ends of every such edge therefore have weight exactly $1/2$.
This proves the single-supplier assertion and (IC9).

For $b\in B$ let $e_B(b)$ and $e_Q(b)$ be the first times a word
omits $b$ starting from $B$ and from $Q$, respectively. Taking the
last $i\le k$ for which $b\in F_i$ yields
$$
            e_Q(b)\ge\min(e_B(b)+1,k+2).                        \tag{IC10}
$$
In particular every first omission from $B$ by time $k+1$
requires a supplier from outside $B$ under that very word.
At $i=0$ every original letter hits all of $B$. If it hits
any outside points as well, exactly one more point of $B$ than
the number of those outside points is adjacent to them already
in $P_{2m-2}$. All these implications use arbitrary words over
the same alphabet. The remaining issue is to force a violation
of the transport inequalities or to account for a larger initial
gap when (FB11) is unavailable.
