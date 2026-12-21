---
id: L-EIGHTEEN-CORES
status: computer-assisted
statement: "In a strongly connected synchronizing DFA with n≥11, an (n−5)-set with delay ≥18 forces τ(P₁₁)=5 and 7 to 9 nonisolated vertices."
requires: [T-FOUR-EXACT, L-TRAJECTORY-RANK, L-LOW-COVER]
---

# Seven to nine core vertices in an eighteen-step candidate at codimension five

[Route](main-five.md) · Uses [T-FOUR-EXACT](thm-four-exact.md), [L-TRAJECTORY-RANK](lem-trajectory-rank.md), [L-LOW-COVER](lem-low-cover.md)

**Later result.** See [the exact codimension-five theorem](thm-five-exact.md) for the final bound. The domain below is an intermediate step.

<a id="problem4-five-eighteen-candidate-cores"></a>

**Paper-based reduction and classification of complete graph domains; dynamic conclusions can be found in (G17) below.** Assume n≥11, strongly connected and synchronizing.
|S|=n−5, c(S)≥18. The codimension being forty-one ensures τ(P₁₁)≥5, while the independence of S directly implies equality holds.
The actual images at depth ≤6 are all the maximum independent set of P₁₁, hence the rank of the maximum row family is at least seven; the actual images at depth ≤5 already cover Q. The tight exchange argument proves the existence of a non-isolated support for N≤10; if N=10, there exists a perfect match between the two five-point subsets. If we take one end of each matching edge from all the maximum rows, the rank of the row family would be at most six, which is a contradiction. Therefore…

$$
 7\le N\le9,\quad\alpha=N-5,\quad\operatorname{rank}\mathcal F\ge7,
 \quad\Delta\le5,\quad\bigcup\mathcal F=V.
$$

Synchronization causes the non-complete short-pair layers to increase strictly, hence |P₁₁|≥11. In this case, the short-pair peeling theorem cannot be directly applied to conclude that the number of edges is ≤14: the required value b=21+11−18=14 exceeds the scope specified by the theorem b≤3m−2=13. The following verification is conducted in a complete graph domain where the number of edges is not predetermined in advance.

Use [geng of nauty/Traces 2.9.3](https://users.cecs.anu.edu.au/~bdm/nauty/) to generate all non-isomorphic graphs with a minimum degree of one and a maximum degree of five. Then, use `rank_core_graph6.cpp` to recalculate the independent set size, all maximal sets, vertex cover number, and row rank for each graph. The algorithm is derived from McKay–Piperno.
[Practical Graph Isomorphism, II](https://doi.org/10.1016/j.jsc.2013.09.003).
The graph flows directly from the generator into the C++ program, without any graph storage being performed.

| N | completely generated non-isomorphic graphs | meet all conditions |
|---:|---:|---:|
| 7 | 732 | 15 |
| 8 | 6571 | 136 |
| 9 | 76786 | 106 |
| total amount | 84089 | 257 |

All classes 257 have at most fourteen edges and at most eleven maximum independent sets. This upper bound is a result of the classification of complete graphs, and it is not an extrapolation beyond the scope of the stripping lemma. The tight core ≤9, row weight ≤4, and Hadamard bounds still ensure the accuracy of the row rank determination modulo 1009. In addition, the six or seven degree bounds in the four domains of geng are used for independent verification: the input for class 476 results in exactly nine remaining classes, which match one by one with the nine classes obtained by checking the existing analytic proof-based structure generators and their complete labeled graphs.

**A necessary condition for a complete dynamic domain.** Each letter must maintain at least one maximum row subfamily of rank six;
(RD1) rules out letters of corank at least four. The complete one-letter domain thus permits coranks zero through three and at most N−5≤4 isolate inputs crossing into the core. We pass these parameters to the original kernel-block output generator. The earlier corank-two/C5 output assertion for preserved rank seven at codimension five requires preserved rank at least seven and does not apply to this rank-six domain.

Among the exit distances of each row, the maximum value lies within the range 1, … ,|ℱ|, and it is at least seven; for the distances of kernel edges, the range is 1, … ,11, and all eleven layers are non-empty. Therefore, any given layer can contain at most |E|−10 edges. Regarding individual letters, all the kernel edges resulting from their direct merging are located in the first layer, while all the target edges that are not edges themselves are situated in the eleventh layer. If the size of any set exceeds |E|−10, or if two sets intersect, such letters can be excluded before performing the exhaustive enumeration of set distances.
This is a necessary condition in the analytic proof, aimed at preventing the introduction of letters that are simply impossible into branches with large row distances.

The comparison of the common distances and independent letters for all 257 classes has been completed; the detailed counts and conclusions can be found in [Seventeen-Step Theorem](thm-five-seventeen.md#problem4-five-global-seventeen). Checking the prefixes for individual cores still cannot replace this comprehensive coverage.

## Verification sources

- [rank_core_graph6.cpp](../scripts/problem4/rank_core_graph6.cpp)
