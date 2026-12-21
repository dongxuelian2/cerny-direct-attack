---
id: L-THREE-DOMAIN-RANKS
status: proved
statement: "Under the nine-type reduction (strongly connected synchronizing, n≥6, |S|=n−3), the eight listed rank-deficient and four five-cycle domains exclude c(S)=10. Even without strong connectivity, type 4 gives c(S)≤8 and type 8 gives c(S)≤7."
requires: [L-TRAJECTORY-RANK, L-INTERSECTION-CAPACITY, L-TIGHT-TYPES]
---

# Codimension three with low rank, a five-cycle or a matching

[Route](main-low-defect.md) · Uses [L-TRAJECTORY-RANK](lem-trajectory-rank.md), [L-INTERSECTION-CAPACITY](lem-intersection-capacity.md), [L-TIGHT-TYPES](lem-tight-types.md)

<a id="problem4-paper-three-domain-ranks"></a>

Assume as in the [nine-type reduction](thm-three-upper.md#problem4-codimension-three-upper-proof) that $c(S)=10$ and $n\ge6$. Every letter is a permutation or has corank one with kernel pair $01$. The images through depth six are $P_3$-independent. The table gives the **actual images in the core**. Every row also contains the same set $J$. The domains and required depths follow from the individual letter and test arguments of that reduction, independently of any enumeration of projected actions.

| Branch | Actual core images | Required trajectory |
|---|---|---|
| Triangle C and type 4 closed | 24,23,14,13,04,03 | $R_5$ |
| Type 4 mixing, outside point 5 | 145,135,045,035,124,123 | $R_5$ |
| type 7 D6closed | 14,04,13,03,12,02 | R₅ |
| Type 7 D6Tmix, outside point 5 | 135,035,125,025,134,034 | $R_5$ |
| Type 7 D6Amix, outside point 5 | 145,045,125,025,134,034 | $R_5$ |
| type 7 C_A | 34,13,03,12,02 | R₄ |
| type 7 C_V | 14,13,03,12,02 | R₄ |
| Type 7 $D_w$, outside point 5 | 135,035,125,025,134 | $R_4$ |

Write $r_i$ for the row vectors of a domain in the displayed order. In each of the first five domains, $r_1-r_2=r_3-r_4=r_5-r_6$. These are two independent relations, so the rank is at most four. The domains $C_A,C_V$ have $r_2-r_3=r_4-r_5$, and $D_w$ has $r_1-r_2=r_3-r_4$, again giving rank at most four. The coefficients of each relation sum to zero, so adjoining any common $J$ preserves it. Yet the trajectory $R_4$ already has rank at least five. This contradiction handles both uses of $C_V$ in type 7.

**Stronger type 4 bound.** Even under $c(S)\ge9$, the images through depth five are $P_3$-independent. The one-step test for the required letter $d$ missing output 1 gives one of the same two six-row domains containing $R_4$. Thus $P_1=\{01\},P_2=\{01,02\},P_3=\{01,02,34\}$ imply $c(S)\le8$. Strong connectivity is dispensable. In every domain row, total mass is $s$ times the mass on $\{3,4\}$. No reset row $s e_q$ satisfies this homogeneous relation for $s\ge2$.

The remaining four five-row domains have the following core images.

| Branch | Five core edges |
|---|---|
| type 2 mixing B / closed T | 14,04,23,12,03 |
| type 3 mixing T | 24,04,13,03,12 |
| type 6 closed II | 34,14,12,03,02 |
| type 7 C_T | 34,14,03,12,02 |

Each line is a five-cycle. The original test domain contains $R_4$, and $\dim V_3\ge4$. Each core vertex occurs on only two edges, while $\dim(V_3D_f)\ge3$. The common-entry argument therefore prevents any point of $J$ from entering the core. Here $n\ge6$ makes $J$ nonempty, so invariance under all letters contradicts strong connectivity. This explains the boundary at $n=5$.

**Type 8.** Every safe image takes one point from each block $01,23,45$ and contains all remaining states. The three block sums agree and each external coordinate equals this common sum, so the row rank is at most four. If $c(S)\ge8$, all images through depth four are $P_3$-independent and $V_4$ lies in this space. It excludes every $s e_q$. A core reset violates equality of the three block sums, and an external reset violates equality of the external coordinate with the block sum. This includes $n=6$ with $J$ empty. Rank growth under synchronization gives a contradiction. Thus $P_3=3K_2$ plus isolates implies $c(S)\le7$ without strong connectivity.
