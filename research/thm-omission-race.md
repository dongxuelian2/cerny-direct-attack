---
id: T-OMISSION-RACE
status: proved
statement: "For D<n and a safe cut t+i with compatible D-sets, the earlier of compression and first compatibility of size D+1 is ≤max(max_{y≠x}p(x,y),t+i+dist(R_i,x)) for each state x."
requires: [L-UNCOVERED]
---

# Racing an omission against the last pair appearance

[Route](main-budgets.md) · Uses [L-UNCOVERED](lem-uncovered.md)

For a state $x$ put $r_x=\max_{y\ne x}p(x,y)$ with uncapped
actual pair times, allowing infinity. Let $T_D$ denote the
first time of a compatible set of size $D$, and set
$E_D=\min(c(S),T_D)$. Fix a safe cut $t+i$ as above with
$D<n$. The two clocks need run only in parallel. For each $x$,
$$
 \boxed{E_{D+1}\le
       \max\{r_x,\ t+i+\operatorname{dist}(R_i,x)\}.}            \tag{UP9}
$$
Take a shortest word $w$ from $R_i$ to $x$. Its preimage
of $x$ cannot meet every member of $\mathcal A_i$ once,
since the preimage contains an uncovered point. Two hits
give compression by $t+i+|w|$. With zero hits, $Yw$ misses
$x$ for some $Y\in\mathcal A_i$. Unless there is compression
by that time, $Yw$ is compatible there and can be enlarged
by $x$ as soon as $r_x$ has elapsed. In particular the
last pair witnesses need not use this word. The two terms
are compared by maximum, even when $r_x>t+i$.

There is an exact test for the omission part, also when
$R_i$ is empty. Let $o_i(x)$ be the least length of a word
$w$ such that $w^{-1}(x)\cap U_i^D$ misses some row or
meets some row at least twice.
One may replace the distance in (UP9) by $o_i(x)$. If
$U_i^D=Q$, this is a shortest path computation starting
at $\{x\}$, taking inverse images under letters and stopping
when a set leaves the collection of transversals. On a
proper union take the full preimages before restricting for
each test. A reset gives a finite exit because $D\ge2$.
To bound this time by linear algebra, use the shifted columns
$\chi_{w^{-1}(x)}^{\,T}-\mathbf1^{\,T}/D$. They are propagated
linearly because letters preserve the constant column, and
before exit they annihilate the entire row span of dimension
$a_i+1$. A plateau of this shifted span contradicts the reset
test. In particular $o_i(x)\le n-a_i-1$.

For a proposed delay through an absolute time $b\ge t+i$
with $b<E_{D+1}$ let $J_b=\{x:r_x\le b\}$. Then (UP4)
also works with the restriction
$$
            E_i=\{y\in U_i^D:
                    \operatorname{dist}(y,J_b)>b-t-i\}.        \tag{UP10}
$$
Indeed every singleton in $J_b$ must be hit once on every
row in $\mathcal A_{b-t}$, or that row can be enlarged.
If $J_b$ is nonempty and $a_i-d_i=e>0$, every $B$ must
have at least $e+1$ points outside the backwards ball in
(UP10). Strong connectivity grows the ball by at least one
per step until it covers all states. Using the actual directed
ball can give a substantially earlier deadline.

For a version across several defects take any $D'\le D$
and any compatible $D'$-set $Y$ at $t'$. If $t'+|w|\le b$
and $b<E_{D+1}$ then
$$
                         |J_b\setminus Yw|\le D-D'.             \tag{UP11}
$$
All the missing points can be added at time $b$. In
particular at each cut the same backwards tests have a
joint vacancy allowance for earlier, smaller rows, even if
their pair witnesses have different times.

## When the inverse search reduces to the state graph on blocks

Suppose $U_i^D=Q$, $R_i=\varnothing$, $a_i=k$, and $n>2k$.
Take the partition forced above. These blocks are the **only**
transversals. Indeed the space annihilating $V_i$ has
dimension $D$, so every transversal indicator is a linear
combination of the block indicators. It must be a union of
blocks, and exactly one is possible. Every singleton block
$\{x\}$ has $r_x\le t+i$ since the union is full.

Form a directed graph of blocks with an arrow whenever some
letter sends some member of the first block into the second.
Let $\mathcal B$ be the blocks for which some letter preimage
differs from every block, and $\mathcal J$ the singleton
blocks. Write $b_0$ for the number of nonsingleton blocks.
Then
$$
 \boxed{E_{D+1}\le t+i+1+
         \operatorname{dist}(\mathcal B,\mathcal J).}            \tag{UP12}
$$
In fact $\min_{\{x\}\in\mathcal J}o_i(x)$ equals one plus
this distance. On a shortest block path from $\mathcal B$
to $\mathcal J$, every target after the first vertex lies
outside $\mathcal B$. Its preimage under the letter realizing
that arrow is exactly the preceding block. Run the tests
backwards and finish with the offending preimage. Conversely
the tests preceding any first failure give such a path.
This explains why the block path need not lift to an ordinary
path from a specified input point.

There are at least two blocks in $\mathcal B$. Otherwise
every letter would preserve all transversal counts, since
a single remaining count is forced by the total. This
contradicts synchronization. If $\mathcal B$ meets $\mathcal J$
the bound costs one step. Otherwise the block graph is
strongly connected and the distance is at most
$b_0-|\mathcal B|+1$, by counting the internal vertices
of a shortest path. In particular at most $b_0$ further
steps suffice when $b_0>0$. The partition here was deduced
at the current cut, without knowing any pair merging times.
