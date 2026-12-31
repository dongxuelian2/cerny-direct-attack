---
id: T-PAIR-RETURN-COVER
status: proved
statement: "For a synchronizing DFA put X=binom(Q,2), μ(e)=shortest merging length, D=max μ. If nonempty subsets U of X have nonnegative weights w_U with ∑_{U∋e}w_U≥1 for every e and each e∈U reaches every f∈U within d_U original letters, then D≤∑_U w_U(d_U+1) and rt≤(n−1)D. For A>0 at most 3|X|/A distance levels i have more than A(2t+1) pairs f with |μ(f)−i|≤t for some integer t≥0. Thus at least D/2 levels satisfy the reverse weak inequality at every radius for A=6|X|/D."
requires: [D-DELETION-KERNELS]
---

# Distance layers and short returns of pairs

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)

Here $X$ consists of unordered distinct pairs. An arc carries a pair
to its image by an original letter. A collision reaches a terminal
vertex. For $e,f\in X$ write $\rho(e,f)$ for directed distance,
possibly infinite, in the pair digraph. A route ending in $X$ keeps
two distinct points throughout. In particular $\rho$ counts actual
words, including any cost of reversing an action.

## Covering the distances

A shortest merger from a maximizer visits pairs $e_D,\ldots,e_1$
with $\mu(e_i)=i$. Every suffix is shortest. For a nonempty $U$ as
in the statement,

$$
 \max_{e\in U}\mu(e)-\min_{f\in U}\mu(f)\le d_U,
$$

by routing to a minimizer. Thus $U$ contains at most $d_U+1$ of
the displayed pairs. Summing with the given weights proves the bound.
Uncovered pairs can always be included separately at cost one each.
Merging any two surviving states at each step gives
$\operatorname{rt}\le(n-1)D$.

This proof also covers any partition into classes of mutual
reachability with upper bounds on their directed diameters. The
[intersection theorem](thm-pair-incidence.md) obtains a gain by using
two such partitions together.

## Simultaneous control at every radius

Let $N=|X|$ and give each integer $i$ weight
$m_i=|\{e:\mu(e)=i\}|$, using zero outside $[1,D]$. For $A>0$,
at most $3N/A$ integers $i\in[1,D]$ have some radius $t\ge0$ with

$$
 \sum_{j=i-t}^{i+t}m_j>A(2t+1).                         \tag{1}
$$

Indeed choose one witnessing integer interval per such centre. Select
a longest interval, discard all intersecting it and repeat. Each
discarded interval lies in the concentric interval of triple radius
of its selected neighbour. This enlargement multiplies the number of
integers by at most three. The selected intervals are disjoint, of
total length in integers at most $N/A$ by (1).

Take $A=6N/D$ and retain $e_i$ for every remaining centre. This proves
the assertion. In particular for every one of the retained pairs
and every $t$,

$$
 |\{f\in X:\rho(e_i,f)\le t,\ \rho(f,e_i)\le t\}|
 \ \le\ A(2t+1).
$$

Every such $f$ has merging length in the indicated interval. The
same pairs work for **every** choice of subalphabets restricting the
outward and return routes, even if the choices depend on the two
endpoints and the radius.

More quantitatively, let $Z_A$ be the pairs whose two-way balls have
at most $A(2t+1)$ elements for all $t$. Applying (1) with the given
$A$ yields

$$
 D\le |Z_A|+3N/A.
$$

Thus $|Z_{A_n}|=o(n^2)$ for some $A_n\to\infty$ gives subcubic reset.
Conversely, if $\operatorname{rt}\ge\varepsilon n^3$, then
$D\ge\varepsilon n^3/(n-1)$, and the retained pairs number at least
$\varepsilon n^2/2$ with $A\le3/\varepsilon$. The hypothesis concerns
reset time. Long individual mergers can occur with quadratic reset
time, as the [cycle example](fail-deletion-partitions.md) illustrates.
