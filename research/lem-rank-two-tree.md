---
id: L-RANK-TWO-TREE
status: proved
statement: "In a minimal alphabet on n≥3 states suppose a word w of rank two omits k=n−1 letters. They admit an order a₁,…,aₖ for which the pairs E_i=(Qw)a₁⋯a_i, 0≤i<k, form a spanning tree across the kernel cut of w, and E_k lies on one side, allowing a repeated vertex. G_{a_i} consists of opposite-side pairs in the same component of the first i edges. The omitted letters alone are rooted. The n endpoint-count rows, including E_k, form a basis."
requires: [D-DELETION-KERNELS, L-DELETION-GRAPHS, L-ROOTED-CLIQUES, T-RANK-TWO-ANCHOR]
---

# A tree forced by a sharp rank-two test

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-DELETION-GRAPHS](lem-deletion-graphs.md),
[the image and kernel spaces of L-ROOTED-CLIQUES](lem-rooted-cliques.md)
and [T-RANK-TWO-ANCHOR](thm-rank-two-anchor.md)

Use $B=\operatorname{supp}(w)$ and $T=\Sigma\setminus B$.
Let $p_0$ be the indicator row of $Qw$ and $z$ the column with
values $1,-1$ on the two kernel classes of $w$. Call these the
two signs. The anchor test gives a word $v$ through length $k$
with $p_0M_vz\ne0$. Every such word makes $wvw$ a reset, so
must contain all of $T$. Thus $v=a_1\cdots a_k$ in some order
of $T$.

## Two opposite sequences of vectors

For $0\le j\le k$ put
$$
 p_j=p_0M_{a_1\cdots a_j},\qquad
 z_j=M_{a_{j+1}\cdots a_k}z .
$$
Then $p_i z_j=0$ for $i<j$ since a letter is missing, while
$p_jz_j=p_0M_vz=\pm2$. Both sequences are bases. For $i<k$
the row $p_i$ counts two vertices of opposite signs since
$p_i z=0$. At $k$ they have the same sign and may coincide.
Use $E_i$ for each pair with multiplicities retained.

The first $k$ pairs form a spanning tree. Any cycle would be
even by the signs and give a vanishing alternating sum of its
edge rows. Repeated edges also violate independence. A forest
with $n-1$ edges is a spanning tree.

## Identifying every omitted deletion graph

Write $F_i$ for the forest with edges $E_0,\ldots,E_i$, on
all $n$ vertices. Write $H_i$ for the graph of **all** pairs
of opposite signs in the same component of $F_i$. The pair
row of such a pair lies in the real span $P_i$ of $p_0,\ldots,p_i$
by an alternating sum along its path. Conversely the vertex
sums weighted by $z$ in each component vanish on $P_i$.
Thus a two-endpoint row belongs to $P_i$ exactly on $H_i$.

For $1\le i\le k$ the deletion at $a_i$ has minimum rank
two, by $w$ and minimality of the alphabet. Its minimum-image
span contains $P_{i-1}$ by the prefixes following $w$. Its
kernel difference space contains $z_i,\ldots,z_k$, from the
suffixes preceding $w$. The two spaces are orthogonal and these
lower bounds on their dimensions sum to $n$. Therefore the two
spaces are precisely
$$
 P_{i-1},\qquad P_{i-1}^\perp .
$$
A pair is separated by every minimum kernel with two classes
exactly when its row annihilates every such difference.
Consequently $G_{a_i}=H_{i-1}$. In particular each letter other
than $a_i$ preserves $H_{i-1}$. This implies preservation of
the component equivalence of $F_{i-1}$, by following paths.
In the last case every letter other than $a_k$ preserves the
two signs globally or interchanges them.

## Rootedness of the omitted letters

For $A=k^{-1}\sum_{i=1}^k M_{a_i}$, the row $p_j A$ lies in
$P_{j+1}$ with coefficient $1/k$ at $p_{j+1}$ for every $j<k$.
Indeed only $a_{j+1}$ can leave $P_j$ and it gives exactly
$p_{j+1}$. Thus $p_0 A^j$ for $0\le j\le k$ form a basis.
The eigenspace at one on columns has dimension one, since
evaluation at $p_0$ is injective there. Equivalently the left
eigenspace at one has dimension one by equality of ranks.
Every sink component of $T$ supports a stationary row for $A$,
for example by taking a limit point of Cesàro averages starting
there. Disjoint supports give independent rows. This proves
rootedness of $T$, without any connectivity assumption on $B$.

The [cut argument](lem-rank-two-switches.md) uses the same
successive growth on proper invariant column spaces.
