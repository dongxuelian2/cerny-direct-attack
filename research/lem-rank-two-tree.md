---
id: L-RANK-TWO-TREE
status: proved
statement: "In a minimal alphabet on n≥3 states suppose a word w of rank two omits k=n−1 letters. They admit an order a₁,…,aₖ for which the pairs E_i=(Qw)a₁⋯a_i, 0≤i<k, form a spanning tree across the kernel cut of w, and E_k lies on one side, allowing a repeated vertex. G_{a_i} consists of opposite-side pairs in the same component of the first i edges. The omitted letters alone are rooted. The n endpoint-count rows, including E_k, form a basis."
requires: [D-DELETION-KERNELS, L-DELETION-RANK-TIES, L-RANK-TWO-CHAIN]
---

# A tree forced by a sharp rank-two test

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-DELETION-RANK-TIES](lem-deletion-rank-ties.md)
and [L-RANK-TWO-CHAIN](lem-rank-two-chain.md)

Use $B=\operatorname{supp}(w)$ and $T=\Sigma\setminus B$.
The minimum rank of $B$ is two by minimality. Every omitted
deletion has this same minimum rank. The rank tie lemma with
$|T|=n-1$ forces $\dim W(B)=1$. Thus $E_0=Qw$ is the only
minimum image of $B$. Take the two signs from the kernel of $w$.

The rank-two chain starts with the single edge $E_0$ and
$n-2$ isolates. The next $k-1$ pairs each join distinct
components, so $E_0,\ldots,E_{k-1}$ form a spanning tree.
The final pair $E_k$ lies on one side. The rows $p_i$ counting
the two endpoints of $E_i$, including multiplicity at $k$,
form a basis by the triangular tests of the chain lemma.

Write $F_i$ for the forest with edges $E_0,\ldots,E_i$ on
all $n$ vertices, $H_i$ for all pairs of opposite signs in
the same component of $F_i$, and $P_i$ for the span through
$p_i$. For $0\le i<k$ we have $G_{a_{i+1}}=H_i$ by the chain.
In particular every letter other than $a_{i+1}$ preserves
$P_i$ and maps components of $F_i$ into components.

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
