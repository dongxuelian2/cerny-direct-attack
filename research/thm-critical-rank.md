---
id: T-CRITICAL-RANK
status: proved
statement: "For m≥6,n≥2m and any (n−m)-set S with c(S)≥3m in a strongly connected synchronizing DFA, every P_{2m−1}⊆H⊆G_m has an independent (s+1)-set or real row rank ≤2m−2 on its independent s-sets."
requires: [L-FIBRE-BUDGET, L-TRAJECTORY-RANK]
---

# A strict rank loss throughout the cut at depth m

[Route](main-budgets.md) · Uses [L-FIBRE-BUDGET](lem-fibre-budget.md), [L-TRAJECTORY-RANK](lem-trajectory-rank.md)

<a id="problem4-critical-cut-rank"></a>

**Theorem.** Suppose $m\ge6$, $n\ge2m$, and $S$ is an arbitrary
$(n-m)$-set in a strongly connected synchronizing automaton with
$c(S)\ge3m$. For **every** graph
$$
                  P_{2m-1}\subseteq H\subseteq G_m
$$
either $H$ admits an independent $(s+1)$-set, or its independent
$s$-sets have real row rank at most $2m-2$. In particular, if the
ordinary rows through depth $m$ have rank at least $2m-1$, there is
already a compatible $(s+1)$-set at depth $m$. In a least-defect
failure with the smaller arbitrary-set bounds, its gain is subject
to (FB6). At the opposite end, a suffix cover of cost less than
$s+1$ at $2m-1$ forces the rank loss for the entire interval.

**Reduction.** Each such $H$ contains $S$ as an independent set
and every ordinary row through $m$ is independent there. If
$\alpha(H)=s$, the [maximum-set rank argument](lem-short-span.md#problem4-short-pair-span--2-rank-of-maximum-independent-sets)
gives rank at most $2m-1$. At equality its varying coordinates
consist of $m$ outside and $m-1$ inside a fixed maximum set.
Indeed the balanced case has rank at most $m+1$. All remaining
vertices are isolated since they occur in every maximum set and
the union of the ordinary rows is $Q$. The
[full-rank graph classification](lem-critical-cycle.md#problem4-odd-cycle-span-refinement--a-graph-classification-used-in-the-general-reduction)
gives a cycle on $N=2m-1$ vertices. A shortest compression traces
pairs at every distance from one through $N$. Hence $P_N$ is the
entire cycle with these isolates, with exactly one edge at each
distance. We prove that this last possibility is impossible.
The [earlier cycle estimate](thm-all-odd-cycles.md#problem4-odd-cycle-all-lengths-bound)
at $h=N$ gives $3m$ and allows equality.

## A path forced by the first and last edges

Write $k=m-1$, so $N=2k+1$. Denote the cycle by $X$ and the
nonempty set of isolates by $J$. Call the unique edge of distance
one $E$ and the unique edge of distance $N$ $D$. The graph
$P_{N-1}[X]$ is the path obtained by removing $D$.
Every letter pulls back each path edge to cycle edges, and its
only possible collision is $E$. Each permutation therefore
preserves $X$ and acts on it by a rotation or reflection: the
inverse path spans the cycle vertices and omits just one cycle edge.

Every singular letter $f$ misses one output and doubles $E$.
Its double output, if in $X$, must have all its path neighbours
missing, since a hit neighbour makes a triangle in $P_N$ by
pullback. The same omission holds at an entry from $J$, since
a hit neighbour gives an edge touching $J$. These are the two
counts in (FB7), applied directly to the suffix graphs.
The two path ends have distinct neighbours. Thus there is exactly
one such target $x\in X$, an endpoint of $D$, and its path
neighbour $z$ is the omitted output. Indeed if the double lands
in $J$ at least one input of $J$ must enter $X$. If it lands in
$X$ all of $J$ stays in $J$. In the entry case precisely one input
enters and the double fills its replacement slot in $J$.

Consequently $f$ maps $X\setminus E$ bijectively onto
$X\setminus\{x,z\}$. The path on the latter vertices pulls back
to the whole path on the former, by counting edges. Write $y$
for the other endpoint of $D$, and $r_f$ for the input mapping
to $y$. It is one of the two neighbours just outside $E$.

## The last unseen vertex is common to all singular letters

Through depth $m$ every image of $S$ is $J$ together with a
maximum independent $k$-set of the cycle. Call these rows windows.
Indeed the images avoid $P_N$ since $m+N=3m-1$, and
$s=|J|+k$ forces equality in both parts.
They are the $N$ intervals of length $k$ in step-two order:
the gaps along the cycle have length two with one gap of length
three. Each vertex occurs in $k$ windows. Exactly one window
misses both ends of $E$.

Strong connectivity gives an entry letter, necessarily singular.
For that letter all windows attained by depth $k$ omit $r_f$,
since $x$ is supplied by $J$ and $x,y$ together are forbidden
at the next step. There are $k+1$ windows avoiding $r_f$ and
at least $k+1$ attained by then: the cumulative image family
grows at every step, since a plateau would be invariant under
reset. They are therefore exactly the attained family, with
exactly $k$ windows by depth $k-1$.

Orient and number the cycle so that $r_f=0$ and $E=\{1,2\}$.
For any other singular letter the alternative input $r_f=3$
is impossible. Of the $k$ windows containing $3$, just one
contains $0$ as well, since their separation in step-two order
is $k-1$. Thus $k-1$ attained windows contain $3$, and all but
at most one hit $E$. On such a window the letter supplies both
$x$ and $y$, whether the supplier of $x$ is the double or an
entry. This contradicts safety through $m$. In particular
**every** singular letter has the form, modulo $N$,
$$
 f(i)=y+\sigma i\quad(i\in X\setminus E),\qquad
 x=y+\sigma,\quad z=y+2\sigma,\quad \sigma\in\{1,-1\}.         \tag{FB8}
$$
Here the path isomorphism determines all the displayed arrows.

The union through depth $k$ contains all vertices except $0$.
Indeed the $k+1$ windows avoiding $0$ are consecutive in step-two
order. Removing one of them loses at most one more vertex, and
that vertex can only be $2$ or $-2$, the neighbours of $0$ in
that order. Strong connectivity forces a strict increase of the
union at each step until full. Hence through $k-1$ exactly
$0,h$ are missing, for $h\in\{2,-2\}$. Some letter sends $h$ to
$0$: a path first arriving at depth $k+1$ must use this last
new vertex. No letter supplies $0$ from outside $\{0,h\}$.

## The first two distances contradict the last one

Write $e_i=\{i,i+1\}$ modulo $N$, so $E=e_1$. A singular letter
can omit $0$ only when $z=0$. Otherwise it supplies $0$ from
$0$ or $h$. Supply from $0$ gives $y=0$.
The target $x$ is supplied on some window through $k-1$:
an entry always supplies it and at most one window misses $E$.
Thus $x\ne0$. Supply from $h$ requires $h=-2$, since $2\in E$.
Formula (FB8) gives the following list. In the two rows with
source $-2$ the supplier belongs to $X\setminus E$, so
$0=y-2\sigma$.

| Source of $0$ | $y$ | $\sigma$ | $D$ | Pairs pulled back from $E$ |
|---|---:|---:|---|---|
| omitted | $-2$ | $+1$ | $e_{-2}$ | $e_3$ |
| $0$ | $0$ | $+1$ | $e_0$ | none |
| $0$ | $0$ | $-1$ | $e_{-1}$ | $e_{-2}$ |
| $-2$ | $2$ | $+1$ | $e_2$ | $e_{-1}$ |
| $-2$ | $-2$ | $-1$ | $e_{-3}$ | $e_{-4}$ |

The other omitted option $y=2,\sigma=-1$ gives $D=E$.
The last column follows by inverting (FB8) on $1,2$ when both
are hit. All singular letters use the same line because $D$
is fixed. There is exactly one edge at distance two, so every
pullback of $E$ distinct from $E$ must be that same edge.

A permutation fixes $0$ or sends $h$ to $0$. Its possibilities
on $X$ are the identity, $i\mapsto-i$, $i\mapsto h-i$, and
$i\mapsto i-h$. The rotation $i\mapsto i-h$ forces
$D=e_{1-h}$: the $N$ successive inverse rotations of $E$ visit
all edges, one per step, determining all layers. For $h=-2$
the table lacks $e_3$ in the $D$ column. For $h=2$ the rotation
pulls $E$ back to $e_3$, conflicting with $e_{-2}$ in the
$D=e_{-1}$ line. This excludes the rotation.

If a permutation supplies $0$ from $h$, its reflection pulls
$E$ back to $e_{h-2}$, either $e_0$ or $e_{-4}$. Thus in the
first three lines, where this supplier is necessary, only the
second line survives. The reflection fixing $0$ would pull
$E$ back to $e_{-2}$, so it is excluded here. In the second
line singular letters fix $X\setminus E$ pointwise, and neither
$1$ nor $2$ can supply an endpoint of $e_{h-2}$: the double
lands in $J$ or at $1$, while $h=2$ would give $e_{h-2}=D$,
impossible at distance two. For $h=-2$ the reflection interchanges
$E$ and $e_{-4}$. Hence there is no third edge.

In the fourth line both reflections conflict with $e_{-1}$ at
distance two. A singular letter sends $D=\{2,3\}$ to $5$ and
either $3$ or a point of $J$. Such a pair lies outside $P_N$.
The identity on $X$ also fails to lower the distance of $D$.
In the last line the only possible nonidentity permutation on
$X$ is the reflection $i\mapsto-2-i$, interchanging $E$ and
$e_{-4}$. Every singular letter misses $-4$, preventing a
pullback of $e_{-4}$. Again there is no third edge. All these
comparisons hold for $N\ge11$. This finishes the rank theorem.

**Extension to earlier times and one later step.** At every
$0\le t\le m+1$ let $\widehat G_t$ extend $G_t$ to $Q$ by adding
all pairs touching unseen vertices. For every
$$
 P_{3m-1-t}\subseteq H\subseteq\widehat G_t
$$
the same alternative holds. For $t<m$, equality in the old rank
bound again forces a cycle and isolates: the equality conditions
$|U|=m$, $|B|=m-1$ in the maximum-set argument already ensure
that every vertex occurs in a maximum set of $H$. But the suffix
now contains more than $N$ edges. At $t=m+1$, if $H$ is a cycle
with isolates, $P_{N-1}$ is either this whole graph or has just
$N-1$ edges. In the first case
[the all-length cycle bound](thm-all-odd-cycles.md#problem4-odd-cycle-all-lengths-bound)
gives $c(S)\le N-1+m+1=3m-1$. In the second case $P_1$ has
one edge. All ordinary rows through $m+1=k+2$ are windows of
$H$. Some letter enters the cycle from the isolates and its
images of the at least $k+2$ windows through $k+1$ all contain
its entry target. At most $k$ windows contain that target.
The [window independence lemma](lem-cycle-preservation.md#problem4-odd-cycle-span-refinement--odd-cycle-transformation-lemma-self-contained)
gives input rank at least $k+2$ and output rank at most $k$,
impossible for a letter of defect at most one.

In particular for every such $t$ with $U_t=Q$, one of the
following two inequalities holds, where $\mathcal A_t$ consists
of all compatible $s$-sets:
$$
       \alpha(G_t)\ge s+1
       \qquad\text{or}\qquad
       \operatorname{rank}\{\chi_A:A\in\mathcal A_t\}\le2m-2.     \tag{FB9}
$$
The first option forces $\beta_{3m-1-t}\ge s+1$. If equality holds,
all the compatible $(s+1)$-sets at $t$ have affine dimension
at most $d_{3m-1-t}$. At any earlier suffix layer $h$ of the
same mass their dimension is at most $d_h-(3m-1-t-h)$ by (BR3).
Thus an increase of integral mass at this cut immediately spends
dimension at every later prefix cut of the same mass.
