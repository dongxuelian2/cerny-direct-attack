---
id: L-MATCHING-GAIN
status: proved
statement: "For defect m≥1 and c(S)>m+1, if m disjoint pairs are absent through depth m then some such pair appears by depth m+1 in the strongly connected synchronizing setting."
requires: [L-TWO-SIDED, L-TRAJECTORY-RANK]
---

# From fractional gain to larger compatible sets by majority

[Route](main-arrivals.md) · Uses [L-TWO-SIDED](lem-two-sided.md), [L-TRAJECTORY-RANK](lem-trajectory-rank.md)

<a id="problem4-matching-majority"></a>

Call a set compatible at depth $t$ if all its points have appeared
and each of its pairs has appeared by that depth. Its indicator
lies in $\mathcal K_t$. Its pairs may have different witness words.

Suppose $c(S)>m+1$ and $m\ge1$. Assume there is a matching
$\mathcal M$ of $m$ disjoint pairs absent from the simultaneous
appearances through depth $m$. Treat the remaining vertices as
singleton blocks. Every row through depth $m$ is a transversal
of all blocks. Thus each singleton is present throughout, and
the $m$ binary choices have full affine dimension $m$ by trajectory
growth. More explicitly, before dimension $m$ a plateau gives
an invariant affine hull of mass $s$ inside the equations
of one unit per block, which a reset violates.
In particular all $2m$ endpoints occur.

Let $A\subseteq\mathcal M$ be the pairs appearing by depth $m+1$.
Then $A$ is nonempty. Otherwise all letter images of the spanning
rows still satisfy the block equations, again giving invariance.
For $e\in A$ let $F_e$ consist of the other pair blocks $f$ such
that all four cross pairs between $e$ and $f$ occurred by depth
$m$. Put $F=\bigcup_{e\in A}F_e$. There are compatible sets of
size $s+1$ at depth $m+1$, and their indicators span affine
dimension at least
$$
                            |A|-1+|F|.                            \tag{MA1}
$$

**Proof.** Fix $e$. Take a strictly positive mixture of the
depth-at-most-$m$ rows giving the two endpoints of $e$ probability
$1/2$ each. The vector of probabilities of one chosen endpoint
per block ranges over an open set in this slice. Indeed the
original row hull has full dimension and strictly positive
mixtures map into its interior. Keeping the $e$ coordinate fixed
still allows small arbitrary changes of the other coordinates.
We may therefore avoid ties in every other block.
Choose both endpoints of $e$, all singletons, and the strict
majority endpoint in every other pair block. Any two chosen
points outside $e$, or one inside and one outside, have sum of
probabilities greater than one, so they have already co-occurred.
The pair $e$ itself has its new witness.

For $f\in F_e$ one can start with strictly positive coefficients
and ties at **both** $e,f$: assign total weight $1/4$ to each
of the four observed joint choices. Keep the two ties and
perturb to avoid all other ties, then vary just $f$ across its
tie. The resulting compatible sets supply the difference of
the two coordinate vectors of $f$. These directions for all
$f\in F$ are independent and have zero block sums. Projection to
block sums supplies $|A|-1$ more dimensions, since the one extra
unit can lie in any block of $A$. This proves (MA1).

Suppose also that $P_h$ has a positive weighted clique cover
of cost $s+1$ and rank $\rho$. Apply (BR2) at $t=m+1$ to obtain
$$
 c(S)\le m+1+h+\max(0,n-\rho-|A|+2-|F|).                          \tag{MA2}
$$
In particular take $h=m-1$ and a partition into $s+1$ cliques
(for example a matching of size $m-1$ and singletons).
Then $c(S)\le3m$, and $c(S)\le3m-1$ whenever $|A|+|F|\ge2$
for $m\ge1$. The same conclusion holds for $\beta_{m-1}=s+1$
by taking a basic optimum cover. With no integral optimum
the rank saving in (RG2) already suffices.

For equality $c(S)=3m$ with these two matching hypotheses there
is a unique newly appearing matched pair $e$. For each other
block exactly one of its four cross pairs with $e$ is still
absent at depth $m$. Indeed none absent would put that block
in $F$, and two absent would contradict full dimension of the
two-coordinate projection. The compatible $(s+1)$-set at
$m+1$ is unique by (BR2). Also
$$
       \gamma_{m+1+i}=s+1,\qquad b_{m+1+i}=i\qquad(0\le i<m).
$$
These prefix polytopes remain inside $\mathcal P_{m-1}$ through
time $2m$, with optimal dimension at most $m-1$. Strict dimension
growth forces every equality. The matching on the prefix side
is a genuine restriction. In the two-block example the $2m-1$
cycle contains all missing pairs at time $m$.
