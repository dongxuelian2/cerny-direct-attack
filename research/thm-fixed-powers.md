---
id: T-FIXED-POWERS
status: proved
statement: "Under Theorem XI, for each fixed j≥2 any two Ω(n^j) subsets of A^j communicate coordinatewise by one word of length o(n²). At each regular time the limiting simultaneous merger density is 0 or m^j. Normalized merge time converges in probability to κ_j uniformly for a prescribed coordinate."
requires: [T-PAIR-COMMUNICATION, L-TUPLE-GAPS, P-FIBRE-SEPARATORS]
---

# Relations on fixed powers of the stable image

[Route](main-incidence.md) · Uses [T-PAIR-COMMUNICATION](thm-pair-communication.md), [L-TUPLE-GAPS](lem-tuple-gaps.md), [P-FIBRE-SEPARATORS](prop-fibre-separators.md)

<a id="global-finite-powers"></a>

**Theorem XIV.** Assume the hypotheses of [Theorem XI](thm-pair-communication.md) and fix
$j\ge2$. If $U,V\subseteq A^j$ each contain $\Omega(n^j)$ tuples,
then for some word of length $o(n^2)$ a tuple of $U$ is sent
coordinatewise into $V$. At every regular $t$ the simultaneous
merger family $\mathcal M_j(t)$ from [(T1)](lem-tuple-gaps.md) has limiting density
either zero or $m^j$ with divisor $n^j$. In particular the merge
time of a uniformly chosen distinct tuple, divided by $n^2$,
converges in probability to $\kappa_j$. This convergence is uniform
when one coordinate is specified in advance.

*Proof.* If the first assertion fails, take the relation $B_t$
of tuples reached from $U$ in $\lfloor tn^2\rfloor$ or fewer
letters for $t$ in an open interval with $B_t\cap V=\varnothing$
along a subsequence. For each coordinate, extract the monotone
profile of the largest slice with that coordinate fixed, divided
by $n^{j-1}$. Fix a common continuity point $t$ in the interval.
As in [Theorem XI](thm-pair-communication.md) all parallel slices have sizes differing by
$o(n^{j-1})$, since one can route an earlier maximizing root to
any chosen one and lose only $o(n^{j-1})$ tuples. For each coordinate
the normalized Hamming distance between slices at $x,y$ therefore
changes by $o(1)$ under a return, uniformly in $x,y$. Indeed
discard $o(n)$ points to make the map injective while retaining a
prescribed root. The earlier slice maps forward, and all three
sizes at the shifted and unshifted times agree up to $o(n^{j-1})$.
For the merger family the same conclusions hold by lifting the
earlier slices backward, using the uniform rooted counts in [(T1)](lem-tuple-gaps.md).

Whenever the density relative to $|A|^j$ stays bounded away from
zero and one, at least one coordinate has mean normalized slice
distance bounded below along a subsequence. To see this, take two
independent uniform tuples and change one coordinate at a time.
The probability that the relation changes between the two endpoints
is twice its density times one minus its density. It is at most the
sum of the $j$ individual change probabilities, which are the mean
slice distances using divisor $|A|^{j-1}$. Use such a coordinate
in [Theorem IV](thm-single-jump.md). The ball argument is unchanged, and the random
tests now sample the other $j-1$ coordinates independently and
uniformly. Edges of [Proposition III](prop-fibre-separators.md) have slice distance $o(1)$
since after a short merger followed by the stable word their roots
coincide. This again contradicts the separator bound.

For the final assertion use regular times on either side of
$\kappa_j$ and the uniform single-coordinate counts. A zero
threshold requires just the upper comparison. $\square$

The distance conclusion for individual pairs in [Theorem XI](thm-pair-communication.md) uses
the order $n^2$ of the pair graph in [Lemma X](lem-short-communication.md). The fixed-power
conclusion above concerns transfers between sets of positive
density. The graph on $j$-tuples has order $n^j$.
