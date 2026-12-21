---
id: L-UNCOVERED
status: proved
statement: "For fixed compatible size D at t, let R_i be points of the union through t+i lying in no exact transversal. At safe cuts i≤j, every word of length ≤j−i maps R_i into R_j."
requires: [L-ARRIVAL-SLACK]
---

# Propagation without a clique partition

[Route](main-budgets.md) · Uses [L-ARRIVAL-SLACK](lem-arrival-slack.md)

<a id="problem4-uncovered-propagation"></a>

Fix $D=s+g\ge2$, $g\ge0$, $k=n-D$. Start at a time $t$ when
a compatible $D$-set exists. At index $i$ use **all** compatible
$D$-sets at time $t+i<c(S)$, denoted by $\mathcal A_i$. Put
$$
 U_i^D=\bigcup\mathcal A_i,\quad d_i=|U_i^D|-D,\quad
 V_i=\operatorname{span}\{\chi_Y-\chi_B:Y,B\in\mathcal A_i\},
 \qquad a_i=\dim V_i .
$$
Here $U_i^D$ may be smaller than the set of points already
reached from $S$. Each letter sends members of $\mathcal A_i$
injectively to members of $\mathcal A_{i+1}$. Thus $d_i\le k$,
$d_i=k$ by $i=k$ if safe, and $a_i$ increases at every step
until $n-1$ by the reset argument. The forward part of (PF12)
still applies. In particular, when $a_i<n-1$,
$$
 a_i\ge i+a_0+\sum_{l=1}^i
       \bigl(z_l+\max(0,\operatorname{rank}T_l-1)\bigr),          \tag{UP1}
$$
using all the sets at their first available times from $t$
and the first changes through $i$. This follows directly from
the dimension increments in (PF12), without choosing $F$.

Call $C\subseteq U_i^D$ a transversal here if $|C\cap Y|=1$
for every $Y\in\mathcal A_i$. Let $R_i$ consist of the points
of $U_i^D$ in **no** such transversal. This definition requires
neither a partition nor an equality of fractional optima.
All transversals are cliques of the graph on $U_i^D$ joining
points that occur together in no member of $\mathcal A_i$.
This graph can have more edges than $G_{t+i}$.

## Two opposite directions of propagation

For $i\le j$ and $|w|\le j-i$, a transversal at $j$ pulls
back, after restriction to $U_i^D$, to a transversal at $i$.
In particular, writing $N_l^+(A)=\bigcup_{|w|\le l}Aw$,
$$
                   N_{j-i}^+(R_i)\subseteq R_j .                \tag{UP2}
$$
This also holds for $w$ shorter than the available time
because the families are cumulative. A point in $R_i$
cannot be sent to a covered point at $j$ by **any** such word.

To use information from the opposite end, take any collection
of subsets of $Q$ each meeting every independent $D$-set of
$P_h$ exactly once, with $t+j+h<c(S)$. Denote their union by
$P$. They restrict to transversals at $j$. For example, when
$\alpha(P_h)=D$ every isolated vertex gives a singleton, and
any independent set with equally many neighbours that can be
matched to them gives all the matched pairs. Indeed every
maximum set must saturate that matching by replacement.
One can also use any of the prefix transversals at $j$.
Then
$$
 R_i\subseteq E_i(P,j):=
 \{x\in U_i^D:\operatorname{dist}(x,P)>j-i\}.                   \tag{UP3}
$$
Use infinite distance to the empty set. This test needs only
a partial collection of transversals. It permits different
certified targets $P$ and different deadlines $j$ simultaneously
by intersecting the right sides.

## Where the extra rank must live

For $B\in\mathcal A_i$ consider the internal directions
$$
            K_i(B)=\{v\in V_i:\operatorname{supp}v\subseteq B\}.
$$
Projection onto $U_i^D\setminus B$ gives
$\dim K_i(B)\ge a_i-d_i$. Each such $v$ has zero sum and
vanishes on every covered coordinate. In fact a transversal
meeting $B$ at $b$ annihilates $v$ and hence $v_b=0$.
Moreover $D_w$ takes $K_i(B)$ into $K_j(Bw)$ **isometrically
in every $\ell_p$ norm**, by injectivity on $B$. Thus for every
$B\in\mathcal A_i$ and every intersection $E_i$ as in (UP3),
$$
 \boxed{a_i-d_i\ \le\ \dim K_i(B)\
        \le\max(0,|B\cap R_i|-1)
        \le\max(0,|B\cap E_i|-1).}                             \tag{UP4}
$$
The left side incorporates fresh directions, simultaneous
first changes and the number of outside points still unseen.
At $i=k$, if (UP1) supplies $b>0$ extra dimensions, **every**
compatible $D$-set must keep at least $b+1$ points away from
all the prescribed targets for the entire remaining time.
If even one such set has at most $b$ points there, the
proposed delay is impossible. When applying (UP1), if the
full dimension was already reached, use $a_i=n-1$ directly.

There is also a test across sizes. For any compatible set $A$
at $t+i$ of any size, $D_w$ acts injectively on $A$. If each
target used in (UP3) is a union of sets meeting every such
transported $A$ **at most** once, the same argument gives
$$
      a_i\le |U_i^D\setminus A|+
                       \max(0,|A\cap E_i|-1).                  \tag{UP5}
$$
Indeed a vector of $V_i$ supported in $A$ annihilates each
pulled-back column, which meets $A$ in at most one point.
The hypothesis holds for target cliques in $P_h$ under the
stated time bound, even for the original smaller rows.
It need not hold for arbitrary transversals of $\mathcal A_j$.

## Either a partition is forced or the next gain has a deadline

If $R_i$ is empty, take a basis of transversal indicators.
It covers $U_i^D$, since all other columns are linear
combinations. It has at least $D$ members by evaluating on
one $B$, and at most $|U_i^D|-a_i$ since it annihilates $V_i$.
Thus $a_i\le d_i$. At equality those $D$ basis sets partition
$U_i^D$. Otherwise a point covered twice would occur in a row
with more than $D$ incidences, as every other point is covered.
Every row is a transversal of the resulting partition.
In particular at $i=k$, $R_k=\varnothing$ forces the partition
and $a_k=k$. The partition concerns the compatible family.
Using its blocks as short-pair cliques requires merger bounds.
Its equalities suffice for the forward rank and common-language
arguments up to this cut.

In the other direction suppose no compatible $(D+1)$-set
exists at $t+j$. In the graph of pairs missing from
$\mathcal A_j$ the independence number is exactly $D$,
since a larger independent set would itself be compatible.
Every vertex belongs to a maximum set. The
[maximum-set argument](lem-short-span.md#problem4-short-pair-span--2-rank-of-maximum-independent-sets)
gives at most $2d_j$ nonisolated vertices. All isolates are
covered, and at equality a perfect matching on the support
also gives transversals. Thus whenever $R_i\ne\varnothing$,
$$
 \boxed{|R_i|+j-i\ \le\ |N^+_{j-i}(R_i)|
              \le |R_j|\le 2d_j-1\le 2k-1}                    \tag{UP6}
$$
provided $n\ge2k$. Strong connectivity supplies at least
one new point per step until the whole space is reached,
which the upper bound excludes. Consequently compression
or a compatible $(D+1)$-set occurs by
$$
                    t+i+2k-|R_i|                              \tag{UP7}
$$
if $R_i\ne\varnothing$ and there is no gain yet. The
actual growth of the directed neighbourhood can improve
this deadline. In particular, after any gain at time $t$,
one can repeat the argument at the new size without
supposing that the new set is a reachable image.
