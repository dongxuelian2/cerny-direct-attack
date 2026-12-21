---
id: L-TIGHT-CLIQUES
status: proved
statement: "For strongly connected synchronizing |E(P_h)|=h≥2, the nonisolated core cannot be K_t⊔K₂ for t≥4 or K_t for t≥4 with nonempty isolates."
requires: [L-SUPPORT]
---

# Excluding clique components in tight layers

[Route](main-short-pairs.md) · Uses [L-SUPPORT](lem-support.md)

<a id="problem4-tight-clique-paper-exclusion"></a>

**Theorem (Strongly Connected Synchronization).** If the non-isolated kernels of |E(P_h)|=h≥2 and P_h are not K_t ⊔ K₂ ( t≥4 ), they cannot be either a single K_t ( t≥4 ) that contains a non-empty isolated vertex.

The number of elements in the short-pair layer increases strictly before that in the complete graph; therefore, each layer adds exactly one edge. In P₁, there is only one pair of such edges, and for any letter, the corank is ≤1. If a non-edge in G becomes an edge in G after passing through a certain letter, the target edge can only be the unique edge in the h layer; otherwise, the source pair would already belong to G.
If the isolated vertex j is mapped to a vertex within the cluster v, then at least t−2≥2 of the cluster neighbors of v have an output that corresponds to their original image.
The corresponding source pairs are all G non-edges, yet at least two different edges at the last layer are obtained, which is contradictory.
Therefore, no isolated vertex can join a clique. If a graph consists of only one clique and contains isolated vertices, then it violates the property of being strongly connected.

For the clusters C=K_t and L=K₂, let U=Lf∩C, V=Cf∩C.
If U and V are disjoint, then the cross-components will be merged immediately; however, the source pair is not in P₁⊆G.
All edges of U—V have cross-component non-edge pre-images, hence |U||V|≤1.
However, at most one output letter can be missing, and an isolated vertex cannot enter C or |U|+|V|≥t−1≥3.
If U is non-empty, then V is also non-empty ( |U|≤2 ), which means that U and V can each have only one element, leading to a contradiction.
Therefore, L cannot enter C either; a clique having no external entrance violates the concept of strongly connectedness.
In particular, the entire tight core of P₇=K₄⊔K₂⊔J is excluded, and there is no restriction on which component the edge in the later layer belongs to.
Among the four candidates with codimension four, P₇=K₅⊔J can be ruled out by another argument based on the concept of full rank: Suppose n≥11 ,...
|S|=n−4, c(S)≥12. As mentioned above, RD1 excludes all letters with corank ≥3; therefore, each letter has corank ≤2.
The images of depth ≤4 are all the maximum independent sets of P₇, that is, J with an additional clique vertex. Therefore, for dim V₃≥4, the dimension of the space after the action of any letter is at least 2. If J enters a certain clique vertex, then all these output images can only be the same J with an additional single-point row, which is a contradiction. J is non-empty and has no entrance to any clique, which violates the property of strongly connectedness.
Here, the assumption |E(P₇)|=7 is not made; since K₅ has 10 edges, the assumptions of the tight layer clique theorem cannot be applied interchangeably.
