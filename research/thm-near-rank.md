---
id: T-NEAR-RANK
status: proved
statement: "For cover number m≥4 and maximum independent row rank 2m−2, the nonisolated support has size 2m−2 or 2m−1 and belongs to the four classes below."
requires: [L-CRITICAL-CYCLE]
---

# Four core types at next-to-maximum independent-set rank

[Route](main-cover.md) · Uses [L-CRITICAL-CYCLE](lem-critical-cycle.md)

<a id="problem4-next-to-maximal-rank-cores"></a>

**Paper structure theorem.** Let the vertex cover number of the simple graph G be m≥4, and let the rank of all characteristic rows corresponding to the maximum independent sets be exactly 2m−2. After removing isolated vertices, the non-isolated core consists of either 2m−2 or 2m−1 vertices, and it belongs to one of the following four structures:

1. The kernel contains 2m−2 points and includes a generated K4 all-odd subdivision; here, “all-odd subdivision” means that each edge of K4 is replaced by a path of odd length. It is allowed to add edges, but the independent set m−2 and the row rank 2m−2 must be preserved.
2. The core consists of C_(2m−1) plus an additional chord connecting the three vertices at a distance of three cycle lengths.
3. The core consists of C_(2m−3) and an edge uv; in addition, u is connected to some set of points X within the cycle, while v is not connected to any point within the cycle. X must be able to avoid being included in some maximum independent set of the cycle; it is allowed that X be empty.
4. The core consists of C_(2m−3) and an edge uv, with u and v connected to two adjacent vertices on the cycle, respectively.

The first category, "allowing the addition of edges," is not replaced by a finite number of unspecified models; it represents a clear case of subgraph reduction. The other three categories indeed satisfy the required conditions with regard to the independent set size and row rank.
The structure of the classification diagram for this theorem does not exclude the possibility of any type of automaton operating on it.

**Existing graph theorems that have been applied.** For a connected graph α-critical without isolated vertices, δ=|V|−2α must be non-negative; when δ=0 holds, then only K2 is possible; when δ=1 holds, it represents an odd cycle; when δ=2 holds, it is a fully odd subdivision of K4; the last item is a theorem related to Andrásfai. The sources and attributions can be found in [Section 6 of the paper](https://gjoret.be/papers/facets-JMP.pdf) of Doignon–Fiorini–Joret.
It is not claimed here that these existing classifications constitute new results; instead, the consequences of these classifications for the rank of the maximum independent set are discussed below.

Fix a maximum independent set I and its complement cover C, and use U and B=N_I(U) from the aforementioned proof based on tight exchange.
Only the coordinates of U∪B will change, while those of |B|≤|U|≤m remain unchanged. If |U|=|B| is considered, the same argument based on sequential compactness shows that the row rank of ≤|U|+1≤m+1<2m−2 is determined. Therefore, only (|U|,|B|)=(m,m−2) or (m,m−1) can achieve the desired rank; all the other vertices remain isolated.
In the first case, the core consists of 2m−2 points, with an independent set size of m−2, and the row rank is equal to the number of vertices; in the second case, the core contains 2m−1 points, with an independent set size of m−1, and the row rank is one less than the number of vertices. Each coordinate of the core takes the value zero in some maximum rows and the value one in other maximum rows.

Delete non-critical edges one by one without changing the independent set size, thereby obtaining the subgraphs α-critical and H.
The maximum row of G remains the maximum row of H, so the row rank of H cannot be smaller. H does not contain any isolated vertices; otherwise, such a vertex would belong to all the maximum rows of H and thus would always take the value 1 in all the maximum rows of G, which is a contradiction.
If H has c components, and the sum of the numbers in each component is equal to its independent set size, this yields c−1 independent homogeneous relations, hence its row rank is ≤|V(H)|−c+1.

In the case of point 2m−2, full rank forces H to be strongly connected, resulting in a defect of two. A classification has already been established for the first type of such cases.
In the case of point 2m−1, H has at most two components. If they are connected, then it forms an odd-cycle. Among the strings in G that exceed this cycle in length, at least one of the largest rows must be removed; since all 2m−1 largest rows of the cycle are linearly independent and have rank 2m−2, it is necessary to remove exactly one of them. A pair of non-adjacent vertices in a cycle belong to the same independent set if and only if the distance between them in the cycle is three; each largest row also contains exactly such a pair of vertices. Therefore, only one additional string with distance three can be added, resulting in the second type.

If H has two components, the sum of their non-negative deficits must be equal to one; therefore, it can only be C_(2m−3) or K2.
Let the maximum row numbers of all cycles be M_i and K2, with endpoints u and v. If G adds any chord within a cycle, at least one of the two endpoint choices for M_i will become unavailable, causing the row rank to decrease at most to 2m−3. Therefore, this is not allowed.
We only need to consider the cross-border relationships, where X and Y are respectively the cycle neighborhoods of u and v.

To maintain the row rank of 2m−2, it is necessary that for each M_i, at least one of u and v can still be selected, and at least one M_i can select either of them. The necessity follows from the linear independence of the cycle rows; the sufficiency is ensured because all cycle rows still appear in the projection, and the selection of two endpoints belonging to the same M_i allows for the additional independent difference e_u−e_v.
The first condition is equivalent to X∩Y=∅ and that every pair of points between X and Y are cycle neighbors; that is, any two non-neighbor points can be used to form the maximum independent set of the cycle. The second condition requires that a certain maximum row avoids X∪Y.

If both X and Y are non-empty, in a odd-cycle, such a complete bipartite adjacency can only consist of one pair of adjacent vertices, or one vertex together with its two adjacent vertices. In the latter case, the three consecutive vertices cannot all be avoided by the largest independent set; therefore, only the fourth category remains. If one of them is empty, the other must satisfy the avoidance conditions of the third category.
This exhaustive search covers all possible cases, thus completing the proof.
