---
id: L-LEAF-ANCHOR
status: proved
statement: "For k leaves w_i of P_h with incident pairs p_i, if all letters send w_i into the selected leaves or isolates whenever p_i∉P₁, each p_i merges within k in a synchronizing DFA."
requires: [L-PAIR-GEODESIC]
---

# The leaf anchor

[Route](main-short-pairs.md) · Uses [L-PAIR-GEODESIC](lem-pair-geodesic.md)

<a id="problem4-private-leaf-anchor-closure"></a>
**Leaf anchors.** Under the synchronization and actual $G=P_h$ hypotheses of (PGC), choose $k$ distinct leaves $w_1,\ldots,w_k$ with respective unique neighbours $u_1,\ldots,u_k$. Put $p_t=w_tu_t$ and let $A$ consist of the leaves and any isolates of $G$. If $w_tf\in A$ for every $p_t\notin P_1$ and all original letters $f$, then

$$
                    d(p_t)\le k\quad(1\le t\le k).     \tag{PGC-leaf}
$$

Indeed, if $p_tf$ is a pair in $G$, then $w_tf$ cannot be an isolate and must be a leaf $w_s$. The other endpoint must be its unique neighbour $u_s$. Thus the family of private pairs satisfies (PGC) and has size at most $k$. Edges already in $P_1$ need no leaf-image condition. No strong connectivity or corank assumption has been added.
