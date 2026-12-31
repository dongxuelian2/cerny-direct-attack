---
id: E-DELETION-ONE-EXCEPTION
status: proved
statement: "For every n≥4 there is a strongly connected minimal alphabet of n−1 singular letters, all of rank n−1, with exactly n−2 complete multipartite deletion graphs and reset threshold 2n−4. The remaining deletion graph is a clique of size n−1 with a pendant vertex."
requires: [D-DELETION-KERNELS]
---

# One exceptional graph removes the rigidity

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)

On $Q=\{x,y,z_1,\ldots,z_{n-2}\}$ let $b$ send $y$ to $x$ and
fix everything else. For $1\le i\le n-2$ put

$$
 xa_i=z_i a_i=y,\qquad ya_i=z_i,\qquad z_j a_i=z_j\quad(j\ne i).
$$

Each letter has rank $n-1$. Every state reaches $y$ and is reachable
from $y$. The factor $ba_i$ sends $x,y,z_i$ to $y$ and fixes the
other states. Concatenate these factors for all indices to reset.

Deleting $a_i$ fixes $z_i$ and preserves its complement, which resets
by the other factors. So $G_{a_i}$ is complete bipartite. Deleting
$b$ leaves permutations on $Q\setminus\{x\}$. The pair $xy$ first
goes to $yz_i$ and remains distinct, while $xz_i$ merges by $a_i$.
Thus $G_b$ is exactly the stated clique with a pendant vertex.
Its two nonedges $xz_1,xz_2$ and edge $z_1z_2$ rule out a single
partition. All letters are necessary.

Every occurrence of an $a_i$ leaves $x$ unoccupied. A later $a_j$
can lower rank only if $b$ intervenes, since it must merge $x,z_j$.
Only an initial $b$ can lower rank among occurrences of $b$.
If a reset starts with $b$, at least $n-2$ rank-lowering occurrences
of the other letters are needed, each preceded by a separate $b$.
Otherwise at least $n-1$ such occurrences are needed, separated by
at least $n-2$ copies of $b$. The upper bound $2n-4$ is therefore
exact.

The [equality theorem](thm-deletion-rigidity.md) needs every deletion
to be complete multipartite. A single failure permits zero permutation
letters in a strongly connected example of the same size.
