---
id: L-DENSE-ODD-ROTATION
status: proved
statement: "Under the same cycle setup with N=|X| odd, 3m<2N and N≤2m−2, c(S)≤3m. Equality forces every entry letter to have defect two with the same two kernel edges, one rotation step apart."
requires: [T-ROTATION]
---

# Dense odd lengths below the sharp cycle

[Route](main-arrivals.md) · Uses [T-ROTATION](thm-rotation.md)

Here is a further restriction on the remaining case, allowing
arbitrary ranks. In the setting of (ROT) assume $N$ is odd and
$$
                        3m<2N,\qquad N\le2m-2.
$$
Then $c(S)\le3m$. In case of equality **all** entries have defect
two, with the same two kernel edges, which differ by one step of
$a$. All immediate kernel edges of the whole alphabet belong to
this pair of edges. Every entry sends just one point of $J$ to
$X$. Relative to that target as zero, there is an orientation
$b$ of the kernel difference such that the omitted points are
$-b,b$. One double lands in $J$, the other at $2b$.
The edge $\{2b,3b\}$ has merging distance $N-1$.
In particular the $3m-1$ bound holds throughout this range if
any entry has defect other than two.

**Proof.** Suppose $c(S)\ge3m$. Work in $\mathbb Z/N$ with
$a$ adding one. Put $k=N-m$, $E=3k-N=2N-3m>0$.
Use the uniform distribution on $S,Sa,\ldots,Sa^{N-1}$.
The probabilities are one on $J$ and $k/N>1/3$ on $X$.
All kernel pairs are in $X$ and disjoint for each letter, since
three preimages would have expected occupancy greater than one.
Fix an entry $f$ of defect $d$. Let $B$ consist of both signs
of every kernel difference of the entire alphabet, and put
$t=|B|/2$. The partners $z+B$ of any entry target $z$ are
missing from $Qf$ by (RET) as in (ROT), so $d\ge2t$.

For a difference $b\in B$ the graph of edges $x,x+b$ consists of
odd cycles. If $\ell$ distinct kernel edges occur in this orbit,
all its edges are present in $P_{N-\ell+1}$ by backward rotation.
If $\ell\ge2$, at most one edge can require time $N-1$, since
the cyclic spacings sum to $N$ and $N\ge5$.

Define $w(x)$ on $X$ to be two at entry targets, and elsewhere
the fibre size of $f$. With $j=|Jf\cap X|$ there are at most $j$
slots in $J$ available to $X$ inputs, each receiving at most two.
Thus $\sum_X w\ge N$. On an orbit with $\ell\ge2$ consider the
weight sum on each edge. At entry targets it is two by the
missing partners. For the other edges use (FC3) with the one-letter
word $f$. At merging time $h\le N-2$ the number of late rotations
is at most $E-1$, so the two fibres have at most two points
in total since $3k=N+E$. At time $N-1$ the number of late
rotations is $E$, permitting three points in total.

The edge sums add up to $2\sum_X w\ge2N$.
If every edge had sum two, then every odd component would have
constant weight one, impossible at an entry target.
Thus $\ell=2$, exactly one edge has sum three, one has sum one,
and all others have sum two. Indeed the total is even and the
only possible excess is one. Each cycle has even total, so both
exceptional edges are on the same component. On all other
components $w=1$. On the exceptional component the nonunit
weights form a single alternating segment of zeroes and twos,
bounded by the two exceptional edges. The segment has equally
many zeroes and twos since $\sum_X w=N$.

Every orbit therefore contains at most two immediate kernel edges,
including the orbits with $\ell=1$. Since $d\ge2t$, the chosen
entry uses exactly two of each, and $d=2t$. Thus the preceding
segment conclusion holds for every $b\in B$. Also all missing
points are in $X$, exactly $z+B$. Take $z=0$.

To see that $t=1$, fix $b\in B$. The zeroes $B$ form an interval
of $d$ consecutive points in step $2b$ within the component of
zero, of odd length $l\ge2d+1$. The notation $l$ here refers to
the size of the component. This interval equals its own negative,
so its two endpoints sum to zero: negation exchanges first and
last in step $2b$. Therefore
$$
                       B=\{-(d-1)b,-(d-3)b,\ldots,(d-1)b\}.
$$
If $d\ge4$, then $3b\in B$. The same segment result for $3b$
gives $|B\cap(B+6b)|=d-1$, whereas shifting this displayed
interval by three steps gives $d-3$ since $l\ge2d+1$.
Thus $d=2$. There is just one entry target because the two
missing points have a unique midpoint in the odd group. The
slot in $J$ receives two inputs by equality in $\sum_X w\ge N$.
The alternating segment has its other two at $2b$ after choosing
the sign of $b$, so its excess edge is $\{2b,3b\}$.
Time $N-1$ there requires the two kernel edges to be consecutive
under rotation. As the argument applies to every entry, all use
this same pair of edges.

Finally (FC3) is tight for the excess edge. For every rotation
index $i<3m-N$, exactly one of its three preimages belongs to
$Sa^i$, and for $3m-N\le i<N$ exactly two do. The first of
the latter rotations followed by $f$ and an $(N-1)$-letter
merger costs exactly $3m$. This proves the bound and the equality
conditions. In particular the single supplier of $3b$ has to
occur for $E$ consecutive rotations, so $S\cap X$ contains a run
of at least $E$ points.
