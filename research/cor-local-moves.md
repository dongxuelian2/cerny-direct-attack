---
id: C-LOCAL-MOVES
status: proved
statement: "In a synchronizing DFA take a forest F on Q with c components. For each edge e choose a directed closed walk of original state transitions through both endpoints and let s_e count states moved by at least one label of that walk. Then rt≤3(n−1)(n(c−1)+∑_e s_e). In particular o(n) components and mean s_e=o(n) give subcubic reset, with no constraint on unused letters."
requires: [D-DELETION-KERNELS, T-PAIR-STABILIZERS]
---

# Local moves in the state digraph

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and [T-PAIR-STABILIZERS](thm-pair-stabilizers.md)

For a state $p$ keep all letters fixing $p$. For an edge $e$ of the
forest let $S_e$ be the union of the moved sets of the labels in its
walk. Each vertex of this walk lies in $S_e$, since the walk visits
two distinct points and must eventually leave each vertex.
If $p\notin S_e$, the entire walk uses letters fixing $p$ and avoids
$p$. Both endpoints then belong to one strong component on
$Q\setminus\{p\}$.

The retained forest on those $n-1$ vertices has
$|F|-|\{e:p\in S_e\}|$ edges. Its components refine the strong
components counted at $p$. Hence

$$
 c_p\le n-1-|F|+|\{e:p\in S_e\}|
      =c-1+|\{e:p\in S_e\}|.
$$

Sum over $p$ and apply the stabilizer theorem. The walks certify
connectivity. The bound charges actual paths within the resulting
components in the original letters, so it needs no bound on the
lengths of the certifying walks.

For example, join states lying on the same functional cycle of some
letter moving at most $s$ states, and take a spanning forest of this
undirected graph. The letters may also have trees outside their cycles.
If the graph is connected the estimate is $3s(n-1)^2$. Another
sufficient hypothesis is a connected graph of arcs available in both
directions, with the two labels for each edge moving at most $s$
states in total. The labels can act arbitrarily on their moved sets.

Conversely if $\operatorname{rt}\ge\varepsilon n^3$, every such forest
satisfies $c-1+n^{-1}\sum_e s_e\ge\varepsilon n^2/(3(n-1))$.
In particular for any $s=o(n)$ the single-letter cycle graph above
must have at least $(\varepsilon/3-o(1))n$ components.
