---
id: L-FIBRE-BUDGET
status: proved
statement: "At a safe cut U_t=Q, t+|w|<c(S), let X be the nonisolates of G_t and I the outputs in X with fibre a maximal G_t-clique. Then I is independent in G_{t+|w|} and its neighbours there lie in X∖Qw."
requires: [L-TWO-SIDED]
---

# A joint budget for missing outputs and clique slack

[Route](main-budgets.md) · Uses [L-TWO-SIDED](lem-two-sided.md)

<a id="problem4-fibre-budget"></a>

Work with a strongly connected synchronizing machine and **any** initial
$s$-set $S$, $s=n-m\ge2$. Write $L\le c(S)$ and $T=L-1$. Use the
[prefix and suffix polytopes](lem-two-sided.md#problem4-two-sided-occupancy), with
actual first appearances. We first derive constraints for one cut and
then intersect the equations from different cuts on the same input rows.

## Which outputs can be filled simultaneously?

Take $t$ with $U_t=Q$ and a word $w$ of length $j$ with $t+j\le T$.
Let $J$ be the isolated vertices of $G_t$, $X=Q\setminus J$.
For $y\in Q$ put $F_y=w^{-1}(y)$. Write
$$
 I=\{y\in X:F_y\text{ is a maximal clique of }G_t\},\qquad
 B=J\cup I,\qquad Z=Q\setminus Qw.
$$
Maximality here means inclusion maximality, with the empty set excluded.
In particular every image in $X$ of an input from $J$ belongs to $I$.

Every nonempty fibre is a clique of $G_t$, since a co-occurring input
pair in a fibre gives compression by $t+j$. Moreover
$$
 I\text{ is independent in }G_{t+j},\qquad
 N_{G_{t+j}}(I)\subseteq Z\cap X.                              \tag{FB1}
$$
Indeed a neighbour in $Qw$ would supply another input extending the
clique, by the pullback rule. Vertices of $J$ stay isolated.
Thus (FB1) also holds in every $P_h$ with $h\le T-t-j$.
This charges the neighbours of **all** maximal fibres to the same
omissions as the entries in [the return inequality](thm-rotation.md#problem4-rotation-entry).

For any $x\in\mathcal K_\ell$, $\ell\le t$, put $M=x(Q)$ and set
$$
 z_y=\begin{cases}1&y\in B,\\ x(F_y)&y\notin B.\end{cases}
 \qquad
 z\in\mathcal K_{t+j},\qquad
 z(Q)=M+\sum_{y\in B}(1-x(F_y)).                               \tag{FB2}
$$
In fact $xD_w$ already belongs to $\mathcal K_{t+j}$.
Each vertex being filled is isolated within $Qw\cup J$, by (FB1).
This proves all clique inequalities simultaneously. Filling just $J$
works at the earlier time $\max(t,\ell+j)$ because $J$ is isolated
there and $xD_w\in\mathcal K_{\ell+j}$. In particular an empty
fibre in $J$ costs a full unit even for fractional inputs.

## The mass identity and the rank of the forced equations

Let $(C,\lambda_C)$ be a positive weighted clique cover of $P_h$,
$h\le T-t-j$, with cost $D$ and vertex loads $a_v\ge1$. Then
$$
 \boxed{D-M=
 \sum_{y\in B}(1-x(F_y))+
 \sum_C\lambda_C(1-z(C))+\sum_v(a_v-1)z_v.}                    \tag{FB3}
$$
Every term is nonnegative by (BR1). The identity follows by summing
the loads. It also works with a cover of $G_{t+j}$, or a cover of
either graph restricted to $Qw\cup J$. In the restricted version
the vertex sum runs over that support bound. In particular one can
optimize the cover again after seeing the omissions.

Fix a grid $x\in r^{-1}\mathbb Z^Q$, $r$ a positive integer local
to this argument. Discard the terms of zero coefficient.
For each remaining term $\lambda f(x)$ on the right, $rf(x)$
is a nonnegative integer. Thus
$$
 \lambda>r(D-M)\quad\Longrightarrow\quad f(x)=0.                \tag{FB4}
$$
Apply this also after deducting constant charges, for example
$|Z\cap J|$, from both sides. More generally, after these deductions
the vector of integer slacks belongs to the finite set
$\{u\ge0\text{ integral}:\sum_i\lambda_i u_i=r(D-M-\text{deductions})\}$.
Every affine equation of this set pulls back to an equation on $x$.
For instance, when two equally priced terms exhaust one unit of
integer slack, their sum is fixed even if either can be positive.

Here is a simultaneous rank test. At input depth $\ell$ use all grid
points of mass $M>1$ in $\mathcal K_\ell$, assuming at least one
exists. For each $i\ge\ell$
assemble equations valid on the corresponding family at $i$,
using **all** choices $t\ge i,w,h$ above, including the earlier
$J$ deadline, and the mass equation. Include the zero coordinates
off $U_i$. Let $\rho_i$ be the rank of their linear parts.
If the starting family has affine dimension $b$, then
$$
             \min(n-1,b+i-\ell)+\rho_i\le n
                      \qquad(\ell\le i\le T).                  \tag{FB5}
$$
The families are nested and a letter transports one into the next.
A plateau of their affine hulls forces invariance. A reset followed
by paths to all states then puts every $M e_v$ in that hull,
giving the full mass hyperplane. This proves (FB5). With $M=s$,
$r=1$ and $\ell=0$ it bounds the joint rank by $n-i$ up to
$i=n-1$. At zero gap the identity forces all positive-weight
columns tight even over the reals. At a positive gap (FB4) can
still force equations from many different words on one space.

For integral $x$ there is a second cap. For $0\le d\le n-2$ let
$B_d$ be any valid upper bound for compression of **all**
$(n-d)$-sets on this machine.
Every compatible set of size $n-d$ at time $u$ gives
$L\le u+B_d$, by appending a merger to a witness for its pair.
Use this at both deadlines in (FB2), and iterate (FB2) with the
new row and its new time. In a least-defect failure of the
arbitrary-set pure bound, at common sizes where the smaller bounds
hold, putting $L=3m$ gives the following for **total** gain
$g=z(Q)-s>0$ at time $u$:
$$
 u\ge
 \begin{cases}
  3g+1 & m-g\ge4,\\
  3g   & 1\le m-g\le3,\\
  3m-1 & g=m .
 \end{cases}                                                  \tag{FB6}
$$
This uses $B_d=3d-1,3d,1$ in the respective ranges. For a
least-defect failure restricted to reachable images the same
calculation requires separate arbitrary-set bounds at the leaves.
One can enlarge to the joint constant tails in (FA1) before
using global bounds. A step with zero available gain forces every
filled fibre to have input mass one, adding its equations to (FB5).
This extends [restoration](thm-refill.md#problem4-refill) to moving outputs,
including outputs of multiple inputs with no common missing partner.

## A neighbourhood inequality and its equality case

Let $d=|Z|$, $a=|Z\cap J|$, $e=|Jw\cap X|$, and let $b$ count the
nonsingleton maximal fibres of $w$ in $G_t$, wherever they land.
Each input in $J$ forms a singleton fibre. Hence $|J|-e$ outputs
in $J$ are already occupied by these inputs and at most $e-a$
more are available. Consequently
$$
 |I|\ge e,\qquad |I|\ge b+a,\qquad
 |N_{G_{t+j}}(I)|-|I|\le d-b-2a.                               \tag{FB7}
$$
The last bound follows from (FB1). In particular the exact cost
of relaxing the double-fibre count is
$d-b=\sum_{|F_y|\ge2}(|F_y|-1-\mathbf1_{\{F_y\ {\rm maximal}\}})$.

Suppose $G_t$ is triangle-free. Then $b=d$. If in a subgraph
$H\subseteq G_{t+j}[X]$ every nonempty **$G_{t+j}$-independent**
$D\subseteq X$ satisfies $|N_H(D)|>|D|$,
no singular word of length $j$ can exist. Indeed $d>0$ forces
$|I|\ge d$ and $|N_H(I)|\le d$. Thus one may test expansion even
on $H=P_{T-t-j}[X]$. More precisely it suffices to test sets of
size at least $d$ with at most $d$ neighbours. Under weak expansion
$|N_H(I)|\ge|I|$ we have $a=0$, $|I|=d$ and all $e$ replacement
slots in $J$ receive doubles. Every one of these doubles must meet
every compatible $s$-set at depth $t-j$ if $j\le t$ and
$\alpha(G_t)=s$, by the earlier deadline in (FB2).

A useful consequence requires just a nonempty proper $X$, strong
connectivity, $\alpha(G_t)=s$, and triangle-free $G_t$. Suppose
$H\subseteq G_{t+1}[X]$ has minimum degree at least one and
distinct leaves have distinct neighbours. If every letter has
defect at most one, **some immediate pair meets every compatible
$s$-set through depth $t-1$**. Take a letter entering $X$ from
$J$. Its entry target has a missing neighbour, so $d=1$, and all
vertices in $I$ must be leaves with the same neighbour. Thus
$|I|=1$ and the equality argument applies. The pair can be located
without knowing the entering letter when $P_1$ has just one edge.
