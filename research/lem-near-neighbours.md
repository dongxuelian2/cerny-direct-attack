---
id: L-NEAR-NEIGHBOURS
status: proved
statement: "In any graph where every vertex lies in an independent set of size ≥α−d, d≥0, each independent I avoiding isolates satisfies |I|≤(d+1)|N(I)|."
requires: [L-LOW-COVER]
---

# Naming support via neighbours of absent vertices

[Route](main-transversals.md) · Uses [L-LOW-COVER](lem-low-cover.md)

<a id="problem4-common-neighbor-named-support"></a>
Let A₀=Q\⋃D, |A₀|=a, I₀=⋂D. Since each row of D is independent within G, and for any non-isolated vertex in I₀, every neighbor of G must also belong to A₀; otherwise, some row of D would contain both the vertex and its neighbors. Therefore

$$
 V(G)\cap I_0\subseteq N_G(A_0),\qquad
 |W|=|Q\setminus I_0|+|V(G)\cap I_0|
 \le2m-a+a\Delta(G).                              \tag{MH3}
$$

The earlier-layer assumption h≤L−m−1 ensures that the actual S instances at depth ≤m are all independent within G and do not overlap with each other; consequently, they form a set Q.
An independent set in graph (n−m)- that contains any given point implies that its degree is at most m. Therefore, it can be further concluded that

$$
 \boxed{|W|\le 2m+a(m-1),\qquad
 a\le\max\{0,m-(L-H-1)\}.}                       \tag{MH4}
$$

It is possible to take the smaller value between (MH2) and this option; it does not require the assumption of the maximum number of sets or the full rank of G.
When a=0, all common vertices are already isolated vertices in G, so |W|≤2m.
It should be noted that the degree bound cannot be arbitrarily applied to graphs in any later layer; in this section, G that satisfies the above conditions for earlier layers will still be used.
The neighbors of a common maximum vertex can only belong to relations that do not involve any vertices that have never appeared before; this is a classic property of the core of a maximum set. For more details, refer to Gitler–Valencia and the aforementioned paper Proposition 3.4(ii). In this section, this property is used to support the finite naming of nested short-pair layers, but the novelty of this adjacency property itself is not claimed.

<a id="problem4-near-maximum-common-neighbor-bound"></a>
**Ratio of independent neighborhoods in nearly maximum vertex cover.** Suppose that each vertex in graph G belongs to an independent set d≥0 of size at least α(G)−d. For any independent set I that does not contain the isolated vertex G, it holds that

$$
 \boxed{|I|\le(d+1)|N_G(I)|.}                       \tag{INR}
$$

We prove the local neighborhood form used here. Hall's matching principle and the d=0 background on quasi-regularization are standard. See the cited paper by Gitler and Valencia for the whole-graph support bound. Priority of the stronger local form remains unassessed.

Assume for the sake of contradiction that |I|>(d+1)|A| and A=N(I) exist. If the bipartite graph A—I does not contain a matching that saturates A, then by applying Theorem Hall, we can obtain Y⊆A and |N_I(Y)|<|Y|. Replace I with I\N_I(Y) and re-evaluate its actual neighborhood A'⊆A\Y. The inequality still holds strictly, as the difference between the left-hand side and the right-hand side increases by at least (d+1)|Y|−|N_I(Y)|>0. After repeated deletions, we obtain non-empty sets I and A, which still violate the target condition, and there exists a matching that saturates A. Throughout this process, I does not contain any isolated vertices from the original graph; therefore, non-empty sets I or the empty set A cannot be generated.

At this point, some maximum independent set R of G contains I. Take any maximum set T and replace T∩(I∪A) with I. Since the matching points of each T∩A are all within I\T, this replacement does not reduce the cardinality.
I has no neighbors outside of I∪A, so it remains independent after the replacement. Thus, R⊇I can be chosen, and C=Q\R can be set to be A⊆C. For each a∈A, take the nearly largest independent set T_a that contains a, and write
X_a=T_a∩C, Y_a=X_a∩A, Z_a=X_a\A.
Maximality is ensured by |N_R(X_a)|≤|X_a|+d and |N_R(Z_a)|≥|Z_a|.
Z_a has no neighbor I, therefore

$$
 |N_I(Y_a)|+|Z_a|\le |N_R(X_a)|\le |Y_a|+|Z_a|+d,
 \qquad |N_I(Y_a)|\le |Y_a|+d.
$$

These Y_a cover A. Matches that saturate A also ensure that any Y⊆A is satisfied.
|N_I(Y)|≥|Y|. Since the inductive argument for neighborhood submodules is the same as that for (LCS1), the result follows accordingly.
|I|=|N_I(A)|≤|A|(d+1), contradiction; thus, (INR) is proved. Take all elements of the star K_(1,d+1).
Since the leaf node satisfies the equality hold with I, the coefficient d+1 cannot be decreased for any d.

**Unified enhancement of naming support.** Using the assumption of the short-pair layer in this section, d=m−t.
All non-isolated vertices of I₀ form an independent set, and their neighborhoods are contained within A₀. Given (INR),

$$
 \boxed{|V(G)\cap I_0|\le a(d+1),\qquad
 |W|\le2m+ad=2m+a(m-t).}                           \tag{MH5}
$$

This bound holds for all combinations of a≥0 and d≥0. It does not require that the missing set A₀ be independent, nor does it require that I₀ be the maximum independent set of G. In particular, when t≥m−1, the number of named states is at most 2m+a; when t=m, it is at most 2m. This bound does not automatically take into account the dynamics of common letters among these finite states.

**Matching examples under the conditions of static graphs.** For any a,d≥1 and b,j≥0, let G be the disjoint union of a isolated vertices of type K_(1,d+1), b isolated vertices of type K₂, 2d isolated vertices, and another j isolated vertex. H adds d disjoint edges to the specified 2d isolated vertices. As a result, t=a+b and m=a+b+d; each vertex G belongs to an independent set of size at least α(G)−d. The largest family of H exactly omits a star centers, and the remaining non-isolated vertices form a(d+1) leaf nodes; the changes are due to the b+d edges added. Therefore
For |W|=2m+ad, any choice of j will not change it. For m=5, (a,d,b)=(1,1,3) can be selected.
or (2,1,2), which respectively reach the naming boundaries of eleven and twelve.
These are sharp examples of nested graphs; they do not claim to represent adjacent short-pair layers of a synchronizing automaton, nor do they constitute a matching lower bound for Problem 4.

**Two direct improvements for cases with codimension five.** For the sixteen-step candidate set h=10, H=11, C₃≤9, it is ensured that t≥4 holds; therefore, d≤1 is also true, and similarly for a≤1. Thus**|W|≤11**.
For the fifteen-step candidates, h=9 and H=11 are selected, similarly d≤1, but not a≤2. Thus**|W|≤12**.
In avoid-or-compress, the aspects q≥16 and q≥15 that require further study respectively ensure the conditions n≥17 and n≥16; consequently, the set of isolated vertices is non-empty. This conclusion covers both types of earlier-layer vertex cover numbers and does not overlook any cases with lower cover numbers.
For the complete six-point graph, directly check all independent sets (INR); among the nested graphs with one to five points, there are 51907 pairs that satisfy the nearly maximum cover hypothesis; check all of them (MH5), including non-independent missing sets.
The general theorem is established by the aforementioned analytic proof.
