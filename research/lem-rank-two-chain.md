---
id: L-RANK-TWO-CHAIN
status: proved
statement: "In a minimal alphabet let A have minimum rank two with dim W(A)=n−s and |Σ∖A|=s, where W spans minimum-image indicators. Colour the vertices by any minimum kernel of A. The graph of A-minimum images has s components including isolates. Starting at one such image E₀ there is an order a₁,…,a_s of the missing letters such that E_i=E_{i−1}a_i joins two current components with opposite colours for i<s, and E_s has equal colours. Each G_{a_i} consists of all opposite-colour pairs within components just before step i. Rootedness is unnecessary."
requires: [D-DELETION-KERNELS, L-DELETION-GRAPHS, L-ROOTED-CLIQUES]
---

# A chain from any sharp rank-two restriction

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-DELETION-GRAPHS](lem-deletion-graphs.md) and
[the two spaces of L-ROOTED-CLIQUES](lem-rooted-cliques.md)

Write $z$ for the column with signs $1,-1$ on the given
kernel classes. Take the graph on $Q$ with edge set the minimum
images of $A$. Every edge has opposite signs, since applying
a minimum word cannot collapse it. Its endpoint-count rows
span $P_0=W(A)$. A column annihilating these rows is a multiple
of $z$ on each component, with independent choices even at
isolates. Thus the number of components is $s$.

## Reaching equal signs

Take successive spans of $P_0 M_v$ for all words $v$ through a
given length over $\Sigma$. They strictly increase until the
first nonzero test on $z$, since a repeated space is invariant
and a reset gives a nonzero test. Starting at dimension $n-s$
one succeeds by length $s$. Thus for some initial minimum
image $E_0$, with indicator $p_0$, some $v$ through $s$ gives
$p_0 M_v z\ne0$. Every such word uses every missing letter.
Prepend an $A$-word with image $E_0$ and append the kernel
word defining $z$ to obtain a reset. Consequently $v$ consists
of exactly the $s$ missing letters, in some order $a_1,\ldots,a_s$.

Use the endpoint rows and kernel columns
$$
 p_j=p_0 M_{a_1\cdots a_j},\qquad
 z_j=M_{a_{j+1}\cdots a_s}z \qquad(0\le j\le s).
$$
We have $p_j z_j=\pm2$ and $p_i z_j=0$ for $i<j$, since a
letter is missing in the latter test. Also $P_0 z_j=0$ for
$j\ge1$ by the same argument with every initial image.
For $j<s$ the row $p_j$ counts two opposite-sign endpoints
$E_j$ since $p_j z=0$. At $s$ the signs coincide, and so
may the endpoints.

## The exact graph at every step

Adjoin $E_1,\ldots,E_j$ successively to the initial graph
for $j<s$. Its row span $P_j=P_0+\langle p_1,\ldots,p_j\rangle$
has dimension $n-s+j$ by the triangular tests. The component
count therefore decreases by one per edge, so each edge joins
distinct components. A pair of vertices has its endpoint row
in $P_j$ precisely when its signs are opposite and they lie in
the same component, by the annihilator description.

For each $1\le i\le s$ the deletion at $a_i$ has minimum rank
two by $A$ and minimality. Its minimum-image span contains
$P_{i-1}$ by the prefix images. Its kernel difference space
contains $z_i,\ldots,z_s$, by the suffixes preceding the
kernel word. The two spaces are orthogonal. Their dimension
lower bounds sum to $n$, again by the triangular tests.
Hence they equal $P_{i-1}$ and $P_{i-1}^\perp$ respectively.
A pair is separated by every minimum kernel precisely when
its endpoint row annihilates all these class differences.
This proves the description of $G_{a_i}$.

In particular every letter other than $a_i$ takes each current
component into one current component, by preservation of paths.
Every letter except $a_s$ permutes the two signs globally.
For $s\ge2$, $a_s$ preserves the completed bipartite graphs
just before the last join. On each of those two components
it either preserves or reverses signs. It must reverse signs
on precisely one since $E_{s-1}$ joins them and $E_s$ has
equal signs. The [single-edge case](lem-rank-two-tree.md)
and the [case with no isolates](lem-four-labels.md) use
different consequences of this chain.
