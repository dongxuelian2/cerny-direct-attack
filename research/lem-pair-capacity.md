---
id: L-PAIR-CAPACITY
status: proved
statement: "For a nonempty family of rows of size ≥2 independent in P_{h+t} of a synchronizing DFA, h≥0,t≥1, at least t nonedges of P_h occur together in no row."
requires: [D-AVOID-COMPRESS]
---

# Co-occurrence in safe rows and short-pair layer capacity

[Route](main-short-pairs.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-safe-family-layer-capacity"></a>

**Lemma under synchronization.** Let $h\ge0,t\ge1$ and let $\mathcal F$ be a nonempty family of rows of size at least two, all independent in $P_{h+t}$. Define

$$
 U_G(\mathcal F)=\{xy\notin E(G):\text{ no }F\in\mathcal F                       \text{ contains both }x,y\},\qquad G=P_h.
$$

Then

$$
 \boxed{t\le |U_G(\mathcal F)|.}                         \tag{SLC}
$$

Indeed, no new edge in $P_{h+t}$ can occur together in a row of $\mathcal F$, so every such edge belongs to $U_G(\mathcal F)$. Since the family is nonempty with rows of size at least two, $P_{h+t}$ is incomplete. Synchronizing short-pair layers grow strictly before completion, giving at least $t$ distinct new edges. Membership in $U_G(\mathcal F)$ is only a necessary condition for a new edge.
