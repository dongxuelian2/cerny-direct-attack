---
id: L-UNIFORM-BLOCK
status: proved
statement: "In a synchronizing DFA suppose P_h[X] on N vertices admits a weighted cover by r-cliques with unit vertex loads, incidence rank ρ, r≥2 and n−N+N/r>1. By layer h+N−ρ+1 an edge touches Q∖X or a clique of size r+1 appears in X."
requires: [L-TWO-SIDED, L-COVER-RANK]
---

# Using a distribution of actual prefixes

[Route](main-arrivals.md) · Uses [L-TWO-SIDED](lem-two-sided.md), [L-COVER-RANK](lem-cover-rank.md)

One way to find the prefix points is to average actual rows
by time $t$, obtaining $p$. Any nonnegative $x$ supported on
$U_t$ with $x(C)\le1$ whenever $p(C)\le1$ belongs to $\mathcal K_t$.
The next proposition uses rounding on a uniform block.
In particular the cover can pay for a mass **larger** than
$|S|$, and (BR2) still applies when $S$ lies below the maximum
independent set size of $P_h$.

**A bound by a weighted clique cover.** Let $X\subseteq Q$ have
$N$ points, $J=Q\setminus X$, and $r\ge2$.
Suppose $P_h[X]$ admits a family of $r$-cliques with positive
weights summing to one at each vertex of $X$. Write $\rho$ for
the real rank of their incidence rows. Suppose
$|J|+N/r>1$. In a synchronizing automaton,
by layer $h+N-\rho+1$ there must be either an edge touching
$J$ or a clique of size $r+1$ in $X$.

Indeed the cover and singleton constraints give the upper bound
$|J|+N/r$ on $\beta_h$. Until one of those two events the vector
equal to one on $J$ and $1/r$ on $X$ is feasible and attains
the bound. Every optimum is tight on every cover row and at every
point of $J$, so $d_h\le N-\rho$. Apply strict decrease.
The event is already present if the proposed vector is infeasible
at $h$.

Now take any probability distribution on actual words of lengths
at most $a$. Suppose their images of $S$ always contain $J$ and
every point in $X$ has inclusion probability **strictly greater**
than $1/(r+1)$. The two events give
$$
                        c(S)\le a+h+N-\rho+1.                       \tag{FC2}
$$
A pair touching $J$ occurs in some such image, and the expected
occupancy of the larger clique exceeds one. In either case some
prefix together with a merger suffices. This is an all-defect
criterion for $3m-1$ when $a+h+N-\rho\le3m-2$. It permits any
alphabet, any $S$, and any mixture of prefix lengths.

For $r=2$ the term $N-\rho$ counts the bipartite components of
the positive-weight edge graph. Its null equations read
$x_i=-x_j$ on every edge, leaving one parameter per bipartite
component and zero on each odd component. For example, a spanning
union of odd cycles with weight $1/2$ on each edge allows a single
additional layer. This gives a way to use odd cycles even for
nonmaximum independent starting sets. The threshold $1/3$ here
comes from the next clique size, independently of $m$.

**Using the times of individual edges.** For a distribution on
safe words with inclusion probabilities $p_x$, put
$\eta_i=\Pr(|u|>i)$. Suppose $c(S)\ge L$ and all these words
satisfy $|u|+|w|<L$. For any clique $C$ in $P_h$,
$$
 \sum_{x\in w^{-1}C}p_x
       \le 1+(|C|-1)\eta_{L-1-|w|-h}.                            \tag{FC3}
$$
In fact the left side is the expected size of $Suw\cap C$ by
injectivity. On the shorter prefixes this size is at most one,
and on the rest it is at most $|C|$. This inequality uses even
the part of the distribution that extends beyond the uniform
deadline in (FC2). Equality with a positive tail requires full
occupancy on the tail and exactly one point everywhere else.
