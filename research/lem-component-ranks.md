---
id: L-COMPONENT-RANKS
status: proved
statement: "For maximum independent rows on a nonempty graph with component linear and quadratic ranks d_i,ρ_i over ℚ, the global ranks are 1+∑(d_i−1) and 1+∑(ρ_i−1)+∑_{i<j}(d_i−1)(d_j−1)."
requires: [T-QUADRATIC-EXIT]
---

# Component ranks of maximum independent sets and matching saturation

[Route](main-transversals.md) · Uses [T-QUADRATIC-EXIT](thm-quadratic-exit.md)

<a id="problem4-component-ranks-and-matching"></a>

**Theorem of Paper-based Conditions; applicable to any codimension.** We refine the quadratic rank and protected-cover bounds by graph component and derive a compression bound when the matching and cover numbers coincide. Equality of graph ranks alone does not give a delay lower bound for strongly connected synchronizing automata or determine new all-parameter extrema.

Let the connected components of the non-empty finite graph G be G₁,, …, ,G_c. D_i denotes all the maximum independent sets of G_i, while d_i and ρ_i represent the rational ranks of its characteristic row and the quadratic elevation row, respectively. D is all the maximum independent sets of G, and their corresponding ranks are denoted as d and ρ. When an isolated vertex is considered as a separate component, its rank is denoted as d_i=ρ_i=1. In this case, there exists a precise formula…

$$
 d=1+\sum_i(d_i-1),\qquad
 \rho=1+\sum_i(\rho_i-1)+\sum_{i<j}(d_i-1)(d_j-1). \tag{CM1}
$$

**Proof.** D is the Cartesian product of all D_i. If we regard these coordinates as functions defined on D, then the row rank of the matrix is equal to the dimension of the space spanned by these coordinate functions. On D_i, the space of linear coordinate functions L_i includes constants, because each row of coordinates consists solely of positive integers α(G_i). Taking the direct sum of L_i=⟨1⟩⊕U_i and dim U_i=d_i−1, we see that the spaces of non-constant functions defined on different individual components are independent of each other, which leads to the formula for d.

The local quadratic space Q_i contains L_i, because the zero-one coordinates satisfy x_v²=x_v. Global quadratic functions are either derived from Q_i on the same component or from the product of linear functions on different components. After selecting the complement space Q_i=⟨1⟩⊕U_i⊕B_i, the global space can be expressed precisely as the direct sum of the constant space, each U_i, each B_i, and each U_i⊗U_j ( i<j ). The direct sum property follows from the tensor integral representation of function spaces on the Cartesian product; alternatively, a benchmark maximum set can be fixed for each component, and differences can be calculated sequentially for one or two components at a time for verification. Thus, the formula for ρ is obtained. It is essential to traverse the entire Cartesian product here; arbitrary subsets of the actually reachable images cannot be substituted into the equation.

**Static bound with matching saturation.** Let t=τ(G) and ν(G) denote the maximum matching numbers. If ν(G)=t, then

$$
 d\le t+1,\qquad \rho\le 1+t+\binom t2. \tag{CM2}
$$

Select a match with a size of t. Any minimum vertex cover C must contain exactly t vertices and also cover these t mutually disjoint edges. Therefore, it selects exactly one endpoint from each matched edge and does not include any unmatched vertices.
Therefore, each maximum independent set selects one endpoint from each matched edge, thereby including all unmatched vertices.
These choices are represented by t binary variables y_j; all state coordinates must be one of 1, y_j, or 1−y_j. Linear functions are included in span{1,y_j}, quadratic functions in span{1,y_j,y_j y_k:j<k}, and (CM2) is provided accordingly. Additional graph edges can only remove certain assignments without increasing the dimensionality of the function space. When t=0, the family of sets is unique, and both ranks are equal to one.

These static bounds hold for each t: by taking t disjoint edges and adding an isolated vertex, all 2^t possible assignments become valid, and the different square-free monomials on the Boolean cube are linearly independent. Therefore, d=t+1 and ρ=1+t+binom(t,2) also satisfy these bounds. This proves that the rank bound for this class of graphs is indeed optimal.
The graph of ν=τ is usually referred to as the König–Egerváry graph; the correspondence between matching and the minimum cover mentioned above is a well-known fact in graph theory and does not require any claim of novelty; for details, see [Characterization of the maximum matching for Levit–Mandrescu](https://arxiv.org/abs/0911.4626).
This derivation directly yields the required conclusion regarding the rank, without depending on whether the graph is binary or not.

**Inferences regarding the actual short-pair layer.** In a strongly connected synchronizing automaton, if s=n−m≥2 and τ(P_h)=ν(P_h)=m, then each set s- containing S (reachability is not required) satisfies

$$
 c(S)\le h+m+1. \tag{CM3}
$$

In fact, the independent set in graph s- is precisely the maximum independent set; (CM2) provides a way to construct D_h≤m+1<n, and applying [short-pair graph space boundary](lem-short-span.md#problem4-short-pair-span--1-span-bound) will accomplish the task.
Therefore, the candidates for target c(S)≥L in the layer of h≤L−m−2 cannot simultaneously satisfy condition τ=ν=m.
These are necessary structural constraints on general parameter candidates; the possibility of branches involving τ<m or ν<τ is not excluded.
Strong connectivity is used in the theorem of the original row space here, and therefore cannot be removed without conditions.

Under the notation of [protected cover saturation](thm-protected-cover.md#problem4-protected-cover-saturation), if τ_A(P_h)=m, μ=m−|N(A)|, and the matching number of the remaining graph P_h[R] is equal to μ, then synchronization alone is sufficient.

$$
 \operatorname{ac}(S,A)\le h+\mu+1. \tag{CM4}
$$

Since the safe family containing A corresponds one-to-one with the families of maximum independent sets of the remaining graph and has the same row rank, the original proof using (PC2) actually leads to ac≤h+d_A, and then using (CM2) and μ=0 still results in h+1.
The quadratic rank of the same family is unchanged. Quadratic terms involving fixed protected coordinates reduce to constants or linear terms in the remaining coordinates. Positive fixed cardinality places the constant in the linear span of the remaining family. Thus the exit-letter theorem also gives
For |Γ|≤1+μ+binom(μ,2), the precise exit distances for all starting points within this entire family are retained.

More generally, by substituting each component of the remaining graph into (CM1), μ+1 in (CM4) can be replaced by 1+Σ_i(d_i−1), and the binary letter boundary is replaced by the exact ρ of (CM1). Even if some components do not satisfy ν=τ, this formula for those components still holds; however, the case where the set of remaining components is empty is not applicable, because A⊊S is required in this context.

**Complete small graph control, rather than exhaustive enumeration of automaton extremals.**`check_component_ranks.py` Using geng of nauty 2.9.3, a total of 1252 classes of unlabeled simple graphs from 1 to 7 are completely generated. These graphs are checked one by one using rational elimination to verify (CM1), and (CM2) is also verified on 471 of these ν=τ graphs. In addition, the families of graphs that satisfy the equality holds with isolated vertices for t=1, … ,6 are also checked.
In the default mode, no third-party tools are required. The labeled graph that has been thoroughly verified up to 5 o'clock is used as the basis for independent control generation.
These checks only verify that the implementation of small graphs conforms to the formulas; they do not assert that all such graphs are necessarily implementable as short-pair graphs.
All 1099 graph domains in the default mode passed the verification. For the existing 1001 automaton domains in `check_protected_cover_saturation.py`, their original vertex cover numbers were maintained; for 9746 of them, additional checks were performed to strengthen the row rank requirements. For the 10630 starting points, the independent set BFS was used to verify against (CM4), and all of them also passed the verification.
Here, μ only covers 0, 1, and 2; generally, the conclusion regarding μ is derived from an analytic proof and cannot be replaced by these cases.

## Verification sources

- [check_component_ranks.py](../scripts/problem4/check_component_ranks.py)
- [check_protected_cover_saturation.py](../scripts/problem4/check_protected_cover_saturation.py)
