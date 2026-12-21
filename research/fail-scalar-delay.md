---
id: F-SCALAR-DELAY
status: refuted
statement: "At every m≥6 the nested numerical relaxation retaining (BR1–3), (RG1–4), (MA3) and (FB6) admits delay 3m even with equal masses and face dimensions at complementary cuts. The fibre-neighbourhood constraint prevents realization."
requires: [L-FIBRE-BUDGET, L-COVER-RANK, T-MATCHING-OVERLAP]
---

# A delay of 3m in the numerical constraints, excluded by the fibre budget

[Route](main-budgets.md) · Uses [L-FIBRE-BUDGET](lem-fibre-budget.md), [L-COVER-RANK](lem-cover-rank.md), [T-MATCHING-OVERLAP](thm-matching-overlap.md)

<a id="problem4-scalar-obstruction"></a>

For every $m\ge6$ the following relaxation admits delay $L=3m$.
It retains nested pair layers, simultaneous appearances witnessed by
nested families of $s$-sets, the affine growth lower bound for those
families, the exact mass and dimension comparisons (BR1)–(BR3),
the cover rank penalties (RG1)–(RG4), the matching restriction (MA3)
and the numerical induction bounds (FB6) for all compatible sets.
In fact the two masses and face dimensions **agree at every
complementary cut**. The preceding neighbourhood inequality rules
out realization by a common strongly connected alphabet. Thus even
closing the mass gap at every cut leaves a transition constraint.

**Construction.** Set $k=m-1$, $X=\{0,\ldots,2k\}$ and adjoin a
set $J$ of $p\ge m+2$ points. Put $s=p+k$, $T=3m-1$.
On the cycle $0,1,\ldots,2k,0$ write
$$
 W_i=J\cup\{2+2i,4+2i,\ldots,2k+2i\}\pmod{2k+1}
$$
with residues taken on $X$ alone. Start at $S=W_0$. At times
$0\le t\le k$ use $W_0,\ldots,W_t$. At $m$ use all $2k+1$
windows. Two vertices of the cycle are in some window precisely
when they are distinct and nonadjacent. Indeed the windows are
the intervals of length $k$ in step-two order, in which just the
pairs of circular distance $k$ fail to share an interval.
Thus $G_m$ is the cycle with $J$ isolated.

At $m+1$ delete $\{0,2k\}$, leaving the path in increasing order.
At $m+1+i$, $1\le i\le k$, delete $\{2i-1,2i\}$ from the previous
graph. At $2m$ the remaining edges are
$E_a=\{2a,2a+1\}$ for $0\le a<k$. Delete these from right to left,
one per step, ending with the empty graph at $T$. At each time
after $m$ use all independent $s$-sets of the indicated graph.
Their missing pairs are exactly its edges. For the first deletion
take the even vertices together with $J$ and drop one member of $J$.
For each later deletion the two endpoints can be included together
in a maximum independent set: on splitting off an edge take its
right endpoint and the even vertices of the remaining odd path,
and on removing a matching edge take both freed points. Trim to
size $s$ keeping the pair. Earlier witnesses persist.

Define $P_{T-t}$ by adding to $G_t$ every pair touching $Q\setminus U_t$.
This gives a strictly growing suffix sequence starting at $P_0$
empty, with $P_1=\{E_0\}$. The prefix family is safe against
$P_h$ exactly for $t+h\le T$: at the next layer a newly witnessed
pair supplies the violation, and at $t=0$ one may take $P_L$
complete. There is a new pair at every positive time through $T$.

**Ranks and costs.** The prefix optimum data and the suffix data
at $h=T-t$ are as follows. In the final row $i$ counts deleted
matching edges.
$$
\begin{array}{c|cc}
 t&\gamma_t=\beta_{T-t}& b_t=d_{T-t}\\\hline
 0,\ldots,k &s&t\\
 m&s+1/2&0\\
 m+1+i,\quad 0\le i\le k&s+1&i\\
 2m+i,\quad 0\le i\le k&s+1+i&k-i
\end{array}
$$
For the first row, each shift exchanges one point. The $t$
departing and arriving pairs are disjoint and absent, giving a
partition of $U_t$ into $s$ cliques. The $t$ consecutive
differences are independent. Unseen vertices on the suffix side
are universal and form a clique. Giving them total mass $z$
leaves at most $(1-z)s$ on $U_t$, so $z=0$ at optimum.
On the odd cycle the edge inequalities sum to the half-integral
bound and equality forces all coordinates to be $1/2$ on $X$.
The half-weight edge cover there has rank $2k+1$, in addition
to the singleton columns on $J$. On the subsequent odd path
the unique optimum chooses the alternating vertices starting
at its left end. Pair consecutive vertices leaving the last
singleton, then work backwards from that forced singleton.
Each separate edge contributes one free parameter. The final
matching calculation is immediate. This proves the table,
including strict changes in the required directions. The general
cover inequalities apply to these actual graphs by (RG1)–(RG2).
For any earlier safe comparison with equal masses, the intervening
entries of the table have constant mass and dimension growing
at least one per step, giving (BR2)–(BR3).

The ordinary $s$-rows have affine dimension $t$ at first, then
$2k$ at $m$: cyclic window differences span the zero-sum space
on $X$ since their exchanged endpoints are $k$ positions apart
in step-two order and $\gcd(k,2k+1)=1$. From $m+1$ on, deletions
from the even set with $J$ give all differences between its points,
so the affine dimension becomes $n-1$. The cycle has matching
number $k$, making the size-$m$ antecedent of (MA3) impossible.
Compatible integral gain is zero through $m$, at most one through
$2m$, and at most $1+i$ at $2m+i$. These obey (FB6): for remaining
defect $d$ the first time of gain $m-d\ge2$ is $3m-1-d$.
For $d=0$ this equals $T$.

**Obstruction.** At $t=m$, $G_t$ is triangle-free with independence
number $s$. The path $P_{2m-2}[X]=G_{m+1}[X]$ has distinct
neighbours at its two leaves. Since $P_1$ consists of one pair,
every letter has defect at most one. The last consequence of
(FB7) forces $E_0$ to meet $S$. But $S\cap X=\{2,4,\ldots,2k\}$
misses both $0$ and $1$. This proves the claimed separation.

For a proof of the linear bound the remaining question is whether
every sequence with $L=3m$ must violate a constraint on the common
letters. In (FB7) the two sources of freedom are the surplus $d-b$
from larger or extendible fibres and independent sets with small
neighbourhoods. The rank test (FB5) further constrains the fibres
that can pay for these neighbourhoods. The argument above excludes
the displayed numerical sequence for every $m\ge6$.
