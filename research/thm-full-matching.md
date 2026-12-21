---
id: T-FULL-MATCHING
status: proved
statement: "A graph without isolates on 2m vertices with α=m, every vertex in a maximum independent set and maximum-row rank m+1 has a unique perfect matching and ≤m(m+1)/2 edges."
requires: [L-PENULTIMATE]
---

# Unique matching and counting on full-rank cores at half density

[Route](main-transversals.md) · Uses [L-PENULTIMATE](lem-penultimate.md)

<a id="problem4-full-rank-matching-cores"></a>

**Analytic proof of the structure and counting lemma; for any m, not limited to the current computation domain.** Assume that the simple graph G has no isolated vertices.
For |V|=2m, α(G)=m, each vertex belongs to some maximum independent set. Let the set of all families of maximum independent sets be denoted as
ℱ, whose characteristic row rank is m+1. Therefore:

1. The perfect matching of G with M is unique;
2. At most one intersecting edge exists between every two matching edges, hence |E(G)|≤m(m+1)/2;
3. It is possible to repeatedly remove a leaf node along with its matching partner node until the graph becomes empty;
4. Let B represent the graph formed by the m matching edges; two points are adjacent if and only if there is an intersecting edge between their corresponding matching edges. Then |ℱ|≤i(B), where i(B) denotes the set of all independent sets of B (including the empty set).

**Unique match and intersecting edges.** [Proof of the equality holds for tightly commuting matches](lem-short-span.md#problem4-short-pair-span--2-rank-of-maximum-independent-sets) Provides a perfect match M: Fix the maximum set I, and the size of the complement cover C is m; all tight exchange covers C have no isolated vertices such that their neighborhoods consist entirely of I; in the case of equality holds Hall, the matching can be obtained through induction.
Each member of ℱ selects exactly one endpoint on each edge of M. Let

$$
 U_M=\{x:x_u+x_v\text{ for all }uv\in M\text{ take the same value }\}.
$$

Its dimension is m+1; the full-rank assumption implies span(ℱ)=U_M. If there exists a second perfect matching, then some edge uv must connect two different pairs of elements in M. Additionally, all rows containing ℱ must satisfy the condition that x_u+x_v equals the endpoints of any pair in M. However, this equation does not hold universally for all values of U_M, which constitutes a contradiction.

If there are two intersecting edges between two matching pairs: if they share the same endpoint x, then no maximum set containing x can select this endpoint from the other matching pair, violating the vertex cover property; if they do not share the same endpoint, replacing the two edges of the original match with these two intersecting edges results in another perfect match. Therefore, at most one such edge exists between each pair of matching pairs, establishing a bound on the number of edges.

**Leaf recursion.** Let $\bar x$ denote the matching partner of x. For each unmatched edge xy, χ(x)≤χ(\bar y) is assigned at the matching coordinates, and the directed arc x→\bar y is accordingly established. In the case of a directed cycle, all its coordinates must be equal within each maximum row. This constitutes a non-trivial linear relationship on U_M, unless the cycle consists of only a single vertex; however, unmatched edges cannot form self-loops. If a cycle contains a pair of matching partners, it would force both of their zero-one coordinates to be 1/2, which is also impossible. Therefore, directed graphs do not contain cycles, and it is possible for there to exist x with an outdegree of zero.
In G, it has only the matching neighbor $\bar x$; therefore, it is a leaf node.

After removing x and $\bar x$, the independent set size of the remaining graph is m−1: any independent set of the remaining graph can be extended by adding the leaf node x, and removing the selected points from the original maximum set that form this matching pair results in an independent set of size m−1.
The entire maximum set is precisely the projection of the original ℱ onto the remaining matching coordinates. The affine dimension of the original matching coordinate family is m, and after projection, it becomes m−1; therefore, the maximum row rank of the residual graph is m. Each point is still covered by the maximum set, and the remaining matches ensure that it has no isolated vertex. The induction process can continue; for m=1, simply remove the last pair.

**Scatter counting.** For each matching pair, arbitrarily select zero or one of the endpoints, and encode ℱ as $\mathcal A\subseteq\{0,1\}^m$. Since each edge in B prohibits at least one possible combination of its two coordinates, the set of coordinates scattered by $\mathcal A$ must necessarily be an independent set of B.
Using the classical inductive method based on the Sauer–Shelah scattering counting technique (see [Sauer 1972](https://doi.org/10.1016/0097-3165(72)90019-2) ), it can be shown that $|\mathcal A|\le|\operatorname{Sh}(\mathcal A)|$ holds. The required form can be directly proved as follows:
Divide into A₀ and A₁ according to the last coordinate, and let U=A₀∪A₁ and I=A₀∩A₁ be
In Sh(U), each set is still scattered by the original family, and in Sh(I), each set, after adding the final coordinate, is also scattered by the original family; these two sets do not intersect. This result follows by induction.
|Sh(𝒜)|≥|U|+|I|=|A₀|+|A₁|=|𝒜|. The empty set and zero dimension constitute direct basic examples.
Therefore, |ℱ|≤|Sh(𝒜)|≤i(B). In this context, the classical scattered counting method is not regarded as a new graph theory theorem.

**Inference based on the current ten-point branch.** When m=5 and |E(G)|≥11, B has at least six edges, while its complement graph has at most four edges. A graph with five vertices and four edges can have at most one triangle and no four-point clique; therefore, the total number of cliques in its complement graph is at most 1+5+4+1=11. Hence

$$
 \boxed{|V(G)|=10,\ \alpha(G)=5,\ \operatorname{rank}\mathcal F=6,
 \ |E(G)|\ge11\quad\Longrightarrow\quad|\mathcal F|\le11.}\tag{FM11}
$$

The structural conditions still require the assumptions of this section on absence of isolates and coverage of vertices by maximum sets. The general counting bound applies to arbitrary m. The numerical bound eleven in (FM11) concerns only this ten-point domain.

**Converse proposition: The unique matching property characterizes full rank.** Under the assumptions that this section makes, namely the absence of isolated vertices, the existence of points 2m and α=m, and the fact that the maximum set covers each point, the row rank m+1 is in fact uniquely equivalent to the existence of a perfect match. It remains only to prove the converse direction.
Fix a unique match M; if the above implication holds for a directed graph with cycles, and the coordinates on these cycles are equal for each maximum set, then it is impossible for these cycles to contain matching partner vertices simultaneously. Take the simple directed cycles x₁, … ,x_k, where the vertices of each cycle come from different matching pairs; the edge x_i→x_{i+1} corresponds to the edge G and the edge x_i\bar x_{i+1}.
By replacing the original edges of these matching pairs with x_i\bar x_{i+1}, another perfect matching is obtained, which leads to a contradiction.
Therefore, a directed graph without cycles necessarily contains a leaf node x. After removing x and its matching partner, the remaining graph still has a unique matching, with an independent set size of m−1, and each vertex is covered by some maximum set. By induction, it can be shown that the affine dimension of the cross-section of the residual graph is m−1. All these maximum sets can be augmented by the leaf node x, resulting in a face with a dimension of m−1.
There is also another maximum set that contains \bar x (under the vertex cover assumption), and this set does not lie within the hyperplane in which that face is located.
Therefore, the affine dimension of the entire cross-section family is m, that is, the row rank is m+1. This reverse proof does not rely on graph enumeration.

**Finite control.**`rank_core_graph6.cpp --matching-control` Thoroughly examine the 32834 labeled graphs at points two, four, and six; 2339 of them satisfy the assumptions of semi-density and vertex cover property, among which 1411 have a row rank of m+1. The existence of matches, uniqueness when the rank is full, restrictions on intersecting edges, enumeration of set families, and recursive deletion of leaf nodes have all been successfully verified. This check does not replace any of the aforementioned m proofs.

## Verification sources

- [rank_core_graph6.cpp](../scripts/problem4/rank_core_graph6.cpp)
