---
id: L-COMMON-LABELS
status: proved
statement: "If B is compatible at t, a fractional clique cover of P_h costs |B| and t+j+h<c(S), every Bw with |w|≤j has size |B| and meets every positive cover clique exactly once."
requires: [L-TWO-SIDED]
---

# A common set of labels for all words at a cut

[Route](main-budgets.md) · Uses [L-TWO-SIDED](lem-two-sided.md)

<a id="problem4-label-components"></a>

Keep the notation $L\le c(S)$, $T=L-1$. Suppose $B$ is compatible
at time $t$, $|B|=D=s+g$, and a weighted clique cover of $P_h$
has cost $D$ and incidence rank $\rho$. Put
$$
 C=Q\setminus B,\qquad d=|C|=m-g,\qquad 0\le j\le T-t-h.
$$
Use the positive columns of the cover. We label their pullbacks
by **input points of $B$**, so columns from different words have
a common interpretation.

For every $|w|\le j$, $Bw$ still has size $D$, and each cover
clique meets it exactly once. Indeed the rows are feasible by
(BR1), so the cover achieves equality. Each inverse clique thus
contains exactly one $b\in B$, its label. For $A\subseteq C$
write $L_j(A)$ for all labels of inverse cliques meeting $A$,
taking the union over every word through $j$. For each fixed
word the columns with a given label have weight sum one.
Every pair $a,b$ with $b\in L_j(\{a\})$ lies in $P_{h+j}$
by concatenation, hence in $G_t$ when $U_t=Q$.

## A component inequality with a rank term

Take any compatible $s$-set $Y$ at time $t$, put $A=Y\setminus B$,
and for $A'\subseteq A$ form the bipartite graph between $A'$
and $L_j(A')$ of the label incidences just defined. Let $c_j(A')$
count its connected components, zero for empty $A'$. Let $r_j$
be the rank of **all** inverse clique columns through $j$. Then
$$
\begin{aligned}
 &\rho+j\le r_j\le n,\qquad L_j(A)\subseteq B\setminus Y,\\
 &|L_j(A')|\ge |A'|,\qquad
 c_j(A')\le |L_j(A')|-|A'|+n-r_j,\\
 &\boxed{c_j(A)+|(B\setminus Y)\setminus L_j(A)|\le g+n-r_j.}
                                                               \tag{LB1}
\end{aligned}
$$
In particular every new independent column reduces the available
sum of component count and unused vacancies by one in this upper
bound. The bound uses a single rank for all $Y$.

**Proof.** The affine equations of the columns prescribe sum one
and have the common solution $\chi_B$. A rank plateau would make
their solution space invariant under each letter, by pulling
equations back one more step. A reset sends $\chi_B$ to $D e_z$,
which fails those equations. This proves the rank growth. Each
inverse clique contains at most one point of $Y$, proving the
inclusion. For a fixed word the columns hitting $A'$ have total
weight at least $|A'|$, and those with a label in $L_j(A')$ have
total weight exactly $|L_j(A')|$. This proves the first size bound.

Apply that bound separately to the parts of $A'$ in each
component. If a component has equally many points $U$ and labels
$V$, every column of every word with label in $V$ must hit $U$,
by equality and positivity. The vector $\chi_U-\chi_V$
annihilates every inverse column. These vectors from distinct
balanced components are independent by disjoint support.
At most $n-r_j$ components are balanced, and each remaining
component costs at least one extra label. This proves (LB1).
The same argument gives a joint version: take balanced components
from any number of compatible sets and any subsets of them.
The rank of **all** their difference vectors is at most $n-r_j$.

At full rank and $g=1$, any $Y$ using $C$ has a connected label
graph and
$$
                         B\setminus Y=L_j(Y\setminus B).          \tag{LB2}
$$
This determines the whole $B$ part of the row from its outside
part. For a partition cover one can read (LB1) directly from maps
$p_w:C\to B$: the label of $a$ is the unique $b$ with $aw,bw$
in the same block. On $A$ each $p_w$ is injective. The matched
point for a fixed $a$ can vary with $w$, while the **union** of
all their images of $A$ must fit in the same $|A|+g$ positions.

## The first gain and the last missing pair

Assume $U_{t-1}=Q$, $g=1$, $r_j=n$. The graph of labels on **all**
of $C$ has at most two components, counting just the labels used.
Indeed $B$ is the unique compatible $(s+1)$-set at $t$, since
every such row solves the full system. If $B$ were compatible at
$t-1$, every $Bf$ for a letter $f$ would be compatible at $t$ and
equal to $B$, contradicting synchronization. Also every compatible
$(s+1)$-set at $t-1$ would equal $B$. Thus some pair $x,y$ of $B$
first appears at $t$. Every component has a point occurring in
an actual row through $t-1$. By (LB2) that row misses points only
among the labels of that component. It must miss $x$ or $y$.
Since components have disjoint label sets, there are at most two.

For two components every such new pair has one end in each.
Every earlier row using one component omits **all** the ends of
new pairs on that side. Every pair of outside points in different
components remains absent through $t$ by (LB2). Moreover for
each $a\in C$ the labels in $B$ incompatible with $a$ at $t$
are exactly
$$
 \bigcap_{\substack{|u|\le t\\ a\in Su}} L_j(Su\setminus B).
                                                               \tag{LB3}
$$
Indeed this is the intersection of the missing parts of those
actual rows. In particular no such incompatibility crosses
components. These statements concern the whole family of words,
including words that give different matchings.

For $L=3m$, $t=m+1$, $h=m-1$, the hypotheses on rank follow
automatically if $\beta_{m-1}\le s+1$ and a compatible $(s+1)$-set
exists at $m+1$. Here $j=m-1$, $\rho\ge s+1$ for an extreme
optimum, and $\rho+j\ge n$. All inequalities are tight. The
positive columns have weight one and can be trimmed to a
partition, to which the same full-rank argument applies. More
generally this calculation works at $t+h=2m$ when $U_{t-1}=Q$.
It applies even when the cliques have more than two points.
