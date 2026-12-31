---
id: L-FOUR-STAGE
status: proved
statement: "In a minimal n-state alphabet, every tight rooted B (dim W(B)+|Σ∖B|=n) of minimum rank ≥4 admits a tight strongly connected extension C of rank four and a letter a outside C with A=C∪{a} tight of rank two and W(C)M_a outside W(C). One can take C=B when B has rank four and already has these properties. The minimum-image graph of A has s=|Σ∖A|≥2 components, without isolates."
requires: [D-DELETION-KERNELS, L-ROOTED-CLIQUES, T-MINIMAL-ALPHABET, L-ROOTED-FLAG, L-RANK-TWO-CHAIN]
---

# Passing through four points at equality

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-ROOTED-CLIQUES](lem-rooted-cliques.md),
[T-MINIMAL-ALPHABET](thm-minimal-alphabet.md),
[L-ROOTED-FLAG](lem-rooted-flag.md)
and [L-RANK-TWO-CHAIN](lem-rank-two-chain.md)

Let $W$ denote the minimum-image span. As in the flag lemma,
tightness means equality in the bound with the full state count.
In particular the full alphabet is strongly connected. Grow a
flag from $B$ by choosing letters taking the current span outside
itself.

At a step from $E$ to $F$ take a minimum image $I$ of $E$
and an $E$-word $u$ retracting onto $I$. The space $W(E)M_u$
is a line. The projection $W(F)M_u$ therefore has dimension
at most two. It contains the orbit of a minimum image of $F$
inside $I$ under the transitive local group of $E$. Indeed
postcompose any minimum word of $F$ by $u$ and then use local
permutations. The supports of a basis selected from this orbit
must cover $I$. Consequently $r(E)\le2r(F)$. The integer
ratio in the rooted clique lemma is either one or two.
Thus the flag passes through rank four.

## Choose the last rank-four stage

Among tight rank-four extensions containing $B$ choose $C$
of largest size. Each letter $a$ taking $W(C)$ outside itself
gives another tight extension $A$ by the flag argument. The
rank must fall to two, since a further rank-four step is
excluded by the choice of $C$. There is at least one such
letter by the strict growth argument.

Fix a retraction $u$ onto a minimum image $I$ of $C$. Then
$W(A)M_u$ has dimension exactly two, by the covering argument.
It is a subspace of $W(A)$ supported on $I$, and its intersection
with $W(C)$ is the line of $[I]$, where brackets denote indicator
rows. Therefore
$$
 W(A)=W(C)+W(A)M_u .
$$
This holds separately for every choice of a letter increasing
the span.

Let $S$ be the union of the minimum images of $C$. Every row
of $W(C)$ is supported on $S$. A letter preserving $W(C)$
takes $S$ into $S$ by applying it to each minimum-image
indicator. For any other letter the same conclusion follows
from the displayed sum, since $I\subseteq S$. Thus $S$ is
closed under $\Sigma$ and equals $Q$. All minimum images of
the rooted $C$ are contained in its sink. This proves strong
connectivity of $C$.

## Two pairs on the four points

The two-dimensional projection $W(A)M_u$ is spanned by
indicators of pairs on $I$. A basis of two such pairs must
cover $I$ and hence partitions it. The only pair indicators
in the space are those two. In particular each minimum image
of $A$ is sent by $u$ to one of them.

The graph of minimum images of $A$ has no isolates since
$W(C)\subseteq W(A)$ and $S=Q$. By the rank-two chain its
number of components is $s=n-\dim W(A)=|\Sigma\setminus A|$.
Since a projection of $W(A)$ onto $I$ has dimension two
and $\dim\mathbb R^I=4$, its codimension $s$ is at least two.
The [four labels](lem-four-labels.md) below come from the pair
index and the endpoint inside it.
