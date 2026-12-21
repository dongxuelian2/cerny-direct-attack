---
id: R-COMMON-HOLE-CAPACITY
status: proved
statement: "Under the same common-hole graph, corank and CHH assumptions, independence of D rowwise in P_{h+2} forces completeness there and c(S)≤h+4 for every (|M|−1)-set S."
requires: [L-PAIR-CAPACITY, L-COMMON-HOLE-TWO-LAYERS]
---

# When common-hole independence forces completeness

[Route](main-short-pairs.md) · Uses [L-PAIR-CAPACITY](lem-pair-capacity.md), [L-COMMON-HOLE-TWO-LAYERS](lem-common-hole-two-layers.md)

In the [common-hole graph](thm-common-hole.md), $D$ covers all nonedges of $G$ except pairs between $v$ and $A$. For any $x\in A$ add the row $B_x=M\setminus\{x\}$. Only the $G$-nonedge $vx$ still fails to co-occur, so

$$
 U_G(D\cup\{B_x\})=\{vx\}.                              \tag{SLC-CH}
$$

Thus $D$ and any additional deletion of $M$ cannot be simultaneously independent in $P_{h+2}$. The completeness hypothesis of [CH4](lem-common-hole-two-layers.md) reduces to the following.
**It suffices for each row of $D$ to be independent in $P_{h+2}$.** All near-maximum rows of $G$ belong to $D$ or are among the $B_x$. By (SLC) every additional row is excluded, so the full safe family equals $D$ and (CH4) applies. This corollary retains $k\ge2$, (CHH) and letter corank at most $k-1$. The general lemma (SLC) has none of these restrictions. In particular, strict layer growth excludes the five-row named domain of $D$ plus one deletion of $M$, without enumerating letters or common distances.
