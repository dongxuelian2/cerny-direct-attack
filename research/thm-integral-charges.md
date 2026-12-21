---
id: T-INTEGRAL-CHARGES
status: proved
statement: "For a maximum independent B of G_t at safe t put C=U_t∖B, d=|C|, v=#nonisolates, δ=max_{A⊆C}(|A|−|N(A)∩B|). Some nonnegative integer charges on C total v−2d+δ with z(Y∩C)≤|B|−|Y| for every independent Y."
requires: [L-TWO-SIDED]
---

# Integral charges on the support of a prefix graph

[Route](main-budgets.md) · Uses [L-TWO-SIDED](lem-two-sided.md)

<a id="problem4-integral-charges"></a>

Here is a version without any equality of masses, cover hypothesis,
matching hypothesis or triangle restriction. At a safe time $t$
work on $U_t$ with $G=G_t$, take a maximum independent set $B$,
and put
$$
 g=|B|-s,\quad C=U_t\setminus B,\quad d=|C|,\quad
 R(A)=N_G(A)\cap B\quad(A\subseteq C).
$$
Write $v$ for the number of nonisolated vertices of $G$ and
$\delta=\max_{A\subseteq C}(|A|-|R(A)|)$.
There are nonnegative **integer** charges $z_x$ on $C$ satisfying
$$
 \boxed{\sum_{x\in C}z_x=v-2d+\delta,\qquad
 \sum_{x\in Y\cap C}z_x\le |B|-|Y|
       \quad\text{for every independent }Y\subseteq U_t.}       \tag{IC1}
$$
The total is nonnegative. In particular for $Y$ compatible at
an earlier time $l\le t$ and any word $w$ of length at most
$t-l$, extend the charges by zero off $C$. Then
$$
                z(Yw)+(|Y|-s)\le g.                             \tag{IC2}
$$
Here each restored point spends one unit of the **same** allowance
as a charge hit by the word. One can use all choices of $B$
and all the assignments in the proof simultaneously.

**Proof.** Choose $Z\subseteq C$ attaining $\delta$. In the
bipartite graph from $C\setminus Z$ to $B\setminus R(Z)$,
every subset has at least as many neighbours as points, by
applying maximality of the deficiency to its union with $Z$.
Match the left side into the right. Assign every point of
$R(C)\setminus R(Z)$ to an adjacent left vertex, retaining the
matched assignments. Give each left vertex its assignment count
minus one, and give $Z$ charge zero. Since $v=d+|R(C)|$,
the total is as stated. For $A=Y\cap C$, the labels assigned to
$A\setminus Z$ belong to $R(A)\setminus R(Z)$. Furthermore
$|R(A\cap Z)|\ge|A\cap Z|$, since $A\cap Z$ is independent
and replacing its neighbours in $B$ cannot increase $|B|$.
Thus $|R(A)|\ge |A|+z(A)$. All of $R(A)$ is missing from $Y$.
This proves (IC1), and transport of compatible sets proves (IC2).

**A smaller support from pair witnesses.** Every vertex and every
nonedge of $G$ occurs in an actual $s$-row. Hence $z_x\le g$ and
$z_x+z_y\le g$ on nonedges. In particular the vertices with
$z_x>g/2$ form a clique. With $\omega=\omega(G[C])$ (zero for
empty $C$) this yields
$$
  v\le 2d-\delta+\lfloor g/2\rfloor d+\lceil g/2\rceil\omega.
                                                                  \tag{IC3}
$$
At $g=1$ a clique of size $v-2d+\delta$ must occur inside $C$.
In particular for triangle-free $G$ with $\alpha(G)=s+1$ and
$U_t=Q$ we have $v\le2m-\delta$. The
[near-maximum bound](lem-low-cover.md#problem4-low-cover-support-bound) gives
$3m-3$ from the vertex witnesses alone. For arbitrary $g$,
each pair of positive charges whose sum exceeds $g$ has first
simultaneous appearance strictly after $t$. When a compatible
set reaches size $|B|$ at time $l$, (IC2) forbids its images
from hitting any positive charge through $t-l$.

**Scope of the support inequality.** For $d\ge2,g\ge1$ take
$d$ centres forming a clique, each with $g+1$ private leaves,
and any number of isolates. Use the leaf set with the isolates
as $B$, put $s=|B|-g$, and take all independent $s$-sets.
Every nonedge occurs: two leaves or isolates extend inside $B$,
and a centre occurs with the whole of $B$ outside its own leaves.
Thus the graph is precisely the missing-pair graph of this row
family. Its $v=(g+2)d$ attains (IC3) with $\delta=0$ and
$\omega=d$. This equality example concerns the static row
conditions. Realization by the same letters at successive times
imposes the transport conditions as well.

## The same charges work at a fractional mass gap

Let $\Gamma(G)$ denote the clique-polytope optimum on an arbitrary
finite graph $G$, with value zero on the empty graph. Use an
inclusion-maximal maximizing $Z$ above, and write
$$
 H=C\setminus Z,\qquad F=B\setminus R(Z),\qquad W=Z\cup R(Z).
$$
For every feasible fractional vector $x$,
$$
\begin{aligned}
 \Gamma(G)&=|F|+\Gamma(G[W]),\\
 \Gamma(G)-x(V(G))&\ge
       z\cdot x+\Gamma(G[W])-x(W).                              \tag{IC4}
\end{aligned}
$$
Indeed each assigned label $b$ with owner $a$ gives $x_b+x_a\le1$.
Summing, with singleton inequalities on unassigned points of $F$,
gives $x(F)+x(H)+z\cdot x\le |F|$. Conversely any feasible vector
on $W$ extends by one on $F$ and zero on $H$, since $F$ is independent
and anticomplete to $W$.

Every nonempty $A\subseteq H$ has at least $|A|+1$ neighbours
in $F$, by inclusion maximality of $Z$. For each specified
$a\in H$ one can therefore match $H$ while additionally matching
a second copy of $a$. Retaining both assignments gives $z_a\ge1$.
Consequently the **entire** maximizing face fixes $H$ to zero
and $F$ to one, and is an affine copy of the maximizing face on
$W$. In particular
$$
 \Gamma(G)-\alpha(G)=\Gamma(G[W])-|R(Z)|,\qquad
 |W|=2|Z|-\delta.                                               \tag{IC5}
$$
Here $\alpha(G[W])=|R(Z)|$ by adjoining $F$ to an independent
set of $W$. If the face on $G$ has dimension $b$, the cover rank
bound (RG1) gives $b\le |Z|-(\Gamma(G)-\alpha(G))$.
For triangle-free $G$ the constant half vector on $W$ shows
$\Gamma(G)-\alpha(G)\ge\delta/2$.

These identities apply separately to each prefix and suffix graph.
For instance take $G=P_h$, a prefix point $x\in\mathcal K_l$ of
mass $M$, and $l+|w|+h\le T$. Then
$$
 \boxed{z\cdot(xD_w)+\Gamma(G[W])-(xD_w)(W)\le\beta_h-M.}        \tag{IC6}
$$
In particular every input coordinate exceeding $\beta_h-M$ must
avoid $H$ under **every** such $w$. For a restored row from (FB2)
in place of $xD_w$ the gains in (FB2) are deducted from the right
at its stated deadline. If $x$ is integral one may replace
$\Gamma$ and $\beta_h$ in (IC6) by the two corresponding independence
numbers, by the same assignment proof. Thus the gap due to
fractional optimization is confined to $W$ even while the
constraints on trajectories use the whole alphabet.
