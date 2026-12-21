---
id: L-LOW-COVER
status: proved
statement: "In a graph of cover number t and independence number α, if every vertex belongs to an independent set of size ≥α−d for integral d≥0, at most t(d+2) vertices are nonisolated."
requires: []
---

# Support and equality graphs at low cover number

[Route](main-short-pairs.md)

<a id="problem4-low-cover-support-bound"></a>

**There is existing literature on analytic proofs and graph theory inequalities.** Let the vertex cover number of graph G be t, the independent set size be α, and each vertex belong to an independent set of size at least α−d. Moreover, the integer d≥0 satisfies certain conditions regarding non-isolated supports of size N.

$$
\boxed{N\le t(d+2).}\tag{LCS1}
$$

This is Gitler–Valencia,.
[*On bounds for some graph invariants*, Theorem 3.1](https://arxiv.org/pdf/math/0510387)
Direct form: After removing the isolated vertex, apply α≤τ(1+δ), where δ is the difference between the independent number and the capacity of the minimum independent set of vertices. The classification of positive defects based on equality holds can also be found in Corollary 3.2.
We cite the graph-theoretic result and give a self-contained proof of the version used here. The inequality and its graph-theoretic equality classification are prior results. The short-pair application is proved separately.

Fix the maximum independent set I, and let C=V\I, |C|=t. For each c∈C, select an independent set T_c that contains c and has a size of at least α−d; then write down X_c=T_c∩C. Thus, X_c is independent and
|N_I(X_c)|≤|X_c|+d. For any independent Y⊆C, the maximum value of I is thus established.
|N_I(Y)|≥|Y|; otherwise, replacing N_I(Y) with Y will increase the value of I.

Take at most k≤t X_c covers of C. If U is the union of several sets already containing X_c, then the neighborhood submodularity and the independence of U∩X_c can be established independently.

$$
 |N_I(U\cup X_c)|\le |N_I(U)|+|N_I(X_c)|-|N_I(U\cap X_c)|
 \le |N_I(U)|+|X_c|+d-|U\cap X_c|.
$$

It can be concluded by induction that |N_I(C)|≤t+kd≤t+td holds. C does not contain any isolated vertices, and the non-isolated vertices in I are exactly those in N_I(C), hence N=t+|N_I(C)|≤t(d+2) also holds. When t=0 is considered, both sides become zero.

If t≥1, d>0 are both equal, then for any independent set X⊆C that satisfies |N_I(X)|≤|X|+d, it must necessarily contain |X|≤1. Otherwise, first use X, and then select one element X_c for each of the remaining points; in total, at most t−1 sets will be needed to cover C, and in this case, the value of the above expression will be strictly less than t(d+2). Therefore, each set X_c consists of only a single point; each collection N_I(c) contains exactly d+1 points, and no two sets intersect. After removing any isolated points, the graph will be composed exactly of t such sets K_(1,d+1), and it is also allowed to add edges arbitrarily between these t centers.
Conversely, all these graphs satisfy the assumption and equality holds: all leaves constitute the largest independent set; an independent set containing a specified center can include that center together with all leaves of the surrounding stars, resulting in a size of α−d or d=0. When the size is t, (LCS1) disjoint edges are also present, but it cannot be claimed that these graphs exhaust all graphs that satisfy the zero-defect equality condition.
