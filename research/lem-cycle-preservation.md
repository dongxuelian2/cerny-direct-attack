---
id: L-CYCLE-PRESERVATION
status: proved
statement: "Let F consist of maximum independent sets of C_{2k+1}, k≥1, extended by all isolates. Any singular transformation maps at most k+2 distinct F rows back to F."
requires: []
---

# Eliminating the maximal independent-set rank case

[Route](main-odd-cycles.md)

<a id="problem4-odd-cycle-span-refinement"></a>
<a id="problem4-odd-cycle-span-refinement--eliminating-the-maximal-independent-set-rank-case"></a>

Auxiliary uniform compression reduction for Problem 4, with the sharp
odd-cycle preservation threshold proved below. Arbitrary finite alphabets are allowed;
the initial subset need not be a reachable image.

<a id="problem4-odd-cycle-span-refinement--odd-cycle-transformation-lemma-self-contained"></a>
## Odd-cycle transformation lemma (self-contained, sharp threshold)

Let C be a cycle of length N=2k+1, k≥1, and J a disjoint set of isolated
vertices. Let F consist of J together with each maximum independent k-set
of C. **Any singular transformation of C∪J maps at most k+2 distinct members
of F back into F.** No assumption on its kernel graph is required. The
bound is attained by the unit 0→1 fixing every other vertex.

There are exactly N maximum independent sets: their cyclic selected-vertex
gaps consist of k−1 gaps of length two and one gap of length three. Index
them by the unique uncovered edge. If M is their vertex-incidence matrix
and E the vertex-edge incidence matrix, ME=J_N−I_N. This matrix is invertible,
so all N input rows are independent, as is any selected subfamily. Appending
the fixed isolated coordinates does not change that rank.

Suppose f preserves p>0 family members and has rank defect c≥1. Every
preserved image contains J, so all c omitted outputs lie on C. Also rank f
is at least the common family size |J|+k, giving c≤k+1. The transformation
matrix has nullity c; consequently the p independent input rows have image
rank at least p−c. These images are characteristic rows: membership in F
ensures their cardinality is unchanged.

For c distinct omitted cycle vertices, at most k+2−c members of F avoid all
of them. To see this, index maximum independent sets cyclically in step-two
order. The k sets containing each vertex form a cyclic interval of length k,
and distinct vertices give distinct intervals. A union of c such intervals
has at least min(N,k+c−1) points. If the union is proper, cut at an uncovered
point: components of lengths l_i contain at most Σ max(0,l_i−k+1) ≤ |union|−k+1
such intervals. If the union is full there are no avoiding sets. Thus the
image rank is at most k+2−c, and p−c≤k+2−c proves p≤k+2.

For sharpness, the unit 0→1 preserves all k+1 maximum sets avoiding 0, and
also the unique maximum set containing 0 but not 2, namely
{0,3,5,…,2k−1} (for k=1 use {0}). Every other maximum set containing 0 also
contains 2, so its image is not independent. Exactly k+2 members are preserved.

In particular, preserving k+3 distinct members forces a permutation whenever
k≥2. The earlier N−1 formulation follows for k≥3, but is weaker for k≥4.
C5 does admit singular maps preserving four members; preserving all five
forces a permutation. The former restriction on kernel pairs is unnecessary.
