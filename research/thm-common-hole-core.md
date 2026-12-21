---
id: T-COMMON-HOLE-CORE
status: proved
statement: "For strongly connected synchronizing P₇ consisting of a K₄ with a private leaf at each of three vertices plus arbitrary isolates and no other edges, every (n−4)-set compresses within 11."
requires: [R-COMMON-HOLE-CAPACITY, T-TWO-DELETIONS, T-STAR-DELETIONS, T-STAR-BOUNDARY, T-STAR-THREE-ROWS, T-PRIVATE-DELETION]
---

# The seven-layer core with a common hole

[Route](main-short-pairs.md) · Uses [R-COMMON-HOLE-CAPACITY](cor-common-hole-capacity.md), [T-TWO-DELETIONS](thm-two-deletions.md), [T-STAR-DELETIONS](thm-star-deletions.md), [T-STAR-BOUNDARY](thm-star-boundary.md), [T-STAR-THREE-ROWS](thm-star-three-rows.md), [T-PRIVATE-DELETION](thm-private-deletion.md)

<a id="problem4-common-hole-complete-core"></a>

**Theorem for the whole core.** Suppose a strongly connected synchronizing automaton satisfies

$$
 P_7=K_4[\{v,u_1,u_2,u_3\}]
       \cup\{w_1u_1,w_2u_2,w_3u_3\}\cup J,
$$

with any isolate set $J$ and no additional core edges. Every $(n-4)$-set $S$ satisfies

$$
 \boxed{c(S)\le11.}                                    \tag{CH-core}
$$

This proof uses neither the classification of 117 cores nor the list of fourteen named domains and assumes no prescribed shape of the $P_9$-safe family. Suppose $c(S)\ge12$ and let $F$ be the full family of $P_9$-independent $(n-4)$-sets. Since $R_2\subseteq F$, $|F|\ge3$. By (RD1) every letter has corank at most two. The only near-maximum rows of $G$ are single deletions of $M$ and the three $C$ rows. Write $d,e$ for the respective counts in $F$. The unique maximum satisfies $c(M)=8$, so it contains an edge of $P_9$. Every safe deletion removes an endpoint of this edge, giving $d\le2$.

The three $C$ rows together cover every pair of $A$. Two of them, $C_i,C_j$, cover all pairs of $A$ except $w_i w_j$. Every pair co-occurring in $F$ is a $P_9$-nonedge. This gives the following cases.

| $d$ | Structure of the later family | Exclusion |
|---|---|---|
| 0 | At least three rows force all three $C$ rows, so pair coverage gives $A\in F$, a contradiction. | Pair coverage |
| 2 | Both holes avoid $v$, or one hole is $v$. | [CHD](thm-two-deletions.md) or [CHZ and CHU](thm-star-deletions.md) with [CHT3](thm-star-boundary.md) |
| 1, $e=3$ | Pair coverage forces the sole deletion $A$, hence $F=D$. | [CH4](lem-common-hole-two-layers.md) with the derived corank bound of two |
| 1, $e=2$ | The only deletion is $A$, $B_i$ or $B_j$. | [The single-$A$ theorem](thm-star-three-rows.md) or [CHB](thm-private-deletion.md) |

The final case also requires no enumeration. If the sole deletion $B_y$ removes a point other than $v,w_i,w_j$, it contains both $w_i,w_j$, supplying the only pair of $A$ missed by the two $C$ rows. Then $A$ is also independent in $P_9$, giving a second deletion against $d=1$. The case $d=1,e\le1$ gives $|F|\le2$, already excluded by actual image growth. This exhausts the possibilities and proves (CH-core). Counts locate the previous computation and play no part in this classification.

**Complete finite coverage.** In the existing layer-seven classification of 117 cores, the common-hole core has mask 2069024 and fourteen full named $P_9$ domains. Using the local indices of `later_domains`, the analytic arguments cover these disjoint branches.

| Branch | Local indices | Count | Analytic reason |
|---|---|---:|---|
| Contains all of $D$ | 2, 6, 12 | 3 | (CH4) for 6. Domains 2 and 12 add a deletion of $M$, excluded directly by [SLC](lem-pair-capacity.md). |
| Both holes differ from $v$ | 7, 8, 13 | 3 | (CHD). Domain 13 has an isolate hole and fails at the row count. |
| $A,B_i$ and the corresponding $C_i$ safe | 0, 1 | 2 | (CHT3). Domain 1 also follows from the second exclusion when all $C$ rows are safe one layer earlier. |
| Matching $C_i$ unsafe in the later layer | 3, 4 | 2 | (CHU). Domain 4 also follows from [CHK](lem-star-kernel.md) and size-preserving closure of $N$. |
| Isolate deletion and $A$ safe | 10, 11 | 2 | (CHZ), regardless of earlier safety of the third $C$ row. |
| Full family consists of $A$ and two $C$ rows | 5 | 1 | Actual third-layer supply, two fast containers and at most five original letters |
| Full family consists of $B_i,C_i,C_j$ | 9 | 1 | The three actual first-layer choices and support closure in (CHB) |

Domain 1 has four later safe rows. If the third $C$ row fails safety in the preceding layer, the two full families coincide, contradicting synchronization. Otherwise apply the second exclusion under earlier safety of all $C$ rows. The disjoint branches exhaust the fourteen domains with arbitrary common isolates. The more general (CH-core) already excludes the whole core by the row classification above. Together with the fifteen cores and 196 domains for two exceptions and disjoint private holes, the total is sixteen whole cores and 210 named domains. The remaining codimension-four cores retain computational dependencies. The numbers only identify existing domains. The arguments for (SLC), (CHD), the three-point lemma and two general star exclusions, (CHK), (CHZ) and (CHU) allow general parameters. The bound (CHT3) explicitly assumes $k=3,h\ge7$. All these proofs, (CHB) and (CH-core) are independent of the fourteen-domain classification.

**Related checks.** [commonhole_exit.cpp](../scripts/problem4/commonhole_exit.cpp)
