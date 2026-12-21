---
id: T-INTEGRAL-DEADLINE
status: proved
statement: "In a strongly connected synchronizing DFA with n≥2m,m≥2, by ⌊3m/2⌋ letters S compresses or a compatible (s+1)-set exists unless some triangle of G_m contains an immediate collision edge."
requires: [T-INTEGRATED-RANK, L-TWO-SIDED]
---

# A deadline for an integral gain and the triangle forced by delay

[Route](main-budgets.md) · Uses [T-INTEGRATED-RANK](thm-integrated-rank.md), [L-TWO-SIDED](lem-two-sided.md)

<a id="problem4-integral-deadline"></a>

Let $s=n-m\ge2$, $m\ge2$, $n\ge2m$. Put $p=\lfloor3m/2\rfloor$.
If $c(S)>p$ and there is no compatible $(s+1)$-set at $p$, then
$$
 \boxed{\text{Some triangle of }G_m\text{ has an edge in }P_1.}   \tag{ID1}
$$
In particular **compression or a compatible gain occurs by $p$**
if every immediate collision pair is a maximal clique of $G_m$.
This includes every triangle-free $G_m$ and upgrades (IR5) to
an integral conclusion. The proof uses the same maximum rows both to
identify an auxiliary fractional optimum and to pay for every
direction of its face.

## Two dimensions on the same support

Let $e$ be the first time with $U_e=Q$, so $e\le m$ by strong
connectivity. Take $e\le i<c(S)$ and **any** spanning subgraph
$H\subseteq G_i$ with $\alpha(H)=s$. For each $e\le t\le i$
and $H\subseteq D\subseteq G_t$, all ordinary rows through
**$t$** are maximum in $D$. The isolated vertices of all these
graphs are exactly the same set $J$. Indeed an isolate in $H$
belongs to every row through $i$, hence has appeared with
every other point by $e$. Write $X=Q\setminus J$, $v=|X|$,
and let $a_t$ be the affine dimension of the ordinary rows
through $t$.

For such a graph $D$ use just the singleton and edge
inequalities with nonnegativity, even when larger cliques exist.
Write $b^{(2)}(D)$ for the affine dimension of the maximizing face.
Then
$$
 \boxed{v\le 2m,\qquad
 \max x(Q)=|J|+v/2,\qquad
 a_t+b^{(2)}(D)\le v-1\quad\text{if }v<2m.}                    \tag{ID2}
$$
If $v=2m$ then $a_i\le m$. In all cases $a_i\ge i$.

**Proof.** Every independent $A\subseteq X$ has at least $|A|$
neighbours in $X$. Otherwise choose an inclusion-minimal violation.
Its neighbourhood has size $|A|-1$, and after dropping any
one member of $A$ the others match to the entire neighbourhood
by Hall's theorem. A maximum independent set missing that
member uses at most $|A|-1$ points in $A\cup N(A)$ by the
matching. Replacing them by $A$ increases its size. Thus every
maximum set contains every member of $A$, impossible since
each neighbour occurs in an ordinary maximum row and $A$ has
no isolated points. Applying expansion to $S\cap X$ gives
$v-m\le m$.

For any edge-feasible $x$, let $A=\{u\in X:x_u>1/2\}$.
It is independent. Match it into its neighbours. The pairs
contribute at most one each and the remaining points at most
half each. The bound is attained at one on $J$ and half on
$X$. At equality all the paired sums are one and every point
of $X$ outside the pairs has value half. In particular every
neighbour of $A$ is matched, since its value is below half.

Choose an optimizer avoiding $x_u=1/2$ at every coordinate
that can vary on the face. Finitely many
proper hyperplanes cannot cover its relative interior. The
$k=|A|$ matched pairs then give $b^{(2)}(D)\le k$, since the
remaining coordinates are fixed and each matched sum is tight
throughout the face (choose the optimizer in its relative
interior). **Every maximum independent set meets each pair
exactly once.** Otherwise it uses fewer than $k$ points of
$A\cup N(A)$ and replacement by $A$ improves it.

When $v<2m$, $k<v/2$ since otherwise $A$ itself contradicts
$\alpha(D[X])=v-m$. On $X$ the $k$ pair equations and the
total mass equation are therefore independent, giving
$a_t\le v-k-1$. When $v=2m$, match $S\cap X$ to its entire
complement in $X$ to get $a_t\le m$. In particular both bounds
apply at $t=i$ with $D=H$. Finally the ordinary
affine hull grows by at least one per step until it reaches
dimension $n-1$, by (FB5)'s reset argument. Neither upper
bound allows that dimension, proving $a_i\ge i$.

## A collision in a triangle at a specified cut

Assume $v<2m$. For $0\le j\le i-e$ there is the following
alternative. Either
$$
              a_i+j+b^{(2)}(G_{i-j})\le v-1,                    \tag{ID3}
$$
or there is a word $w$ of length at most $j$ and a singleton
or edge $C$ of $H$ such that $w^{-1}(C)$ contains a triangle
of $G_{i-j}$.

Indeed in the absence of such a triangle every indicated
preimage is a clique of size at most two in $G_{i-j}$, by
safety and first appearances. Thus **every** optimizer for the
edge inequalities at $i-j$ transports by every such $w$ to
an edge-feasible point of $H$. The mass is the same optimum
by (ID2). The cumulative images gain at least $j$ affine
dimensions by the invariant-hull argument, since the final
face has dimension below $n-1$. Applying (ID2) at $H$ proves
(ID3).

In particular, when $2i\ge v+e$ take $j=v-i$, positive by
(ID2). Since $a_i\ge i$, (ID3) fails. Follow the three input
states until the first letter merging two of them. Just before
that letter they are distinct and still form a triangle in
$G_{i-j}$, since any earlier co-occurrence by that depth would
give a collision by $i$ or an occurrence of an edge of $H$
by $i$. If $H\subseteq P_h$, all three pairs also merge
within $h+j$ letters by finishing the word and then merging
the output pair if needed. Thus in this case
$$
 \boxed{G_{2i-v}\cap P_{h+v-i}\text{ contains a triangle
 with an edge in }P_1.}                                         \tag{ID4}
$$
In fact the three states have a common word of length at most
$h+v-i$ sending all three to one state. The prefix conclusion
alone needs no bound $h$.

For (ID1) take $H=G_p$. The case $v=2m$ is impossible since
$p>m$. Now $2p-v\ge m\ge e$, proving the assertion. More
generally, for $H=P_h$ with $i+h<c(S)$ and $i>m$, the absence
of the triangle in (ID4) forces $\alpha(P_h)\ge s+1$ whenever
$2i\ge v+e$, where $v$ is the support size of $P_h$.
In a candidate with $c(S)\ge3m$, $i=p$ and $h=3m-1-p$,
failure of this independent-set gain forces a triangle in
$G_m$ with an immediate collision and a common merging word
of length at most $5m-2-2p$. An independent set in $P_h$
need not be compatible at $p$. For the actual compatible gain
in (ID1) one can apply the smaller-defect bound at its first
appearance as in (FB6). Its time still counts in that recursion.
