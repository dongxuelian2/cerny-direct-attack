---
id: C-FOUR-DOMAINS
status: computer-assisted
statement: "The low-cover twelve-step candidate reduction at n≥11 has 117 graph types and 10,142 named domains."
requires: [T-SEVENTH-LAYER, L-SHORT-HOLES, L-LOW-COVER]
---

# Actual short words leave 10,142 named domains

[Route](main-four.md) · Uses [T-SEVENTH-LAYER](thm-seventh-layer.md), [L-SHORT-HOLES](lem-short-holes.md), [L-LOW-COVER](lem-low-cover.md)

**Later result.** The [exact codimension-four theorem](thm-four-exact.md) gives the final bound. The reduction below has its own hypotheses.

<a id="problem4-twelve-finite-domains"></a>

**Paper-based reduction combined with a classification of complete families of finite sets.** The classification in this section is consistent with that in [dynamically global exclusion](thm-four-exact.md#problem4-four-exact-eleven) later on. Assume n≥11 and c(S)≥12.
Let G=P₇ and J denote their sets of isolated vertices, and let D represent all the independent sets of P₉ in graph (n−4)-.
(LCS9) Given h=7 and H=9, we obtain |D|≤|ℬ|+2|ℳ|; (T12b) demonstrates that D represents all the maximal independent set families of P₉. The actual image of depth ≤2 belongs to D; therefore, rank(D)≥3 holds, and the union of D misses at most two states.

This reduction only utilizes c(S)≥12 and does not rely on any previous computational auxiliary theorems involving c(S)≤12; therefore, excluding these domains directly eliminates all candidates with a length of at least twelve.

**The general tag boundary for isolated vertices.** Let M=|ℳ| and Z denote all the isolated vertices of G that are omitted by a certain member D.
The bound of 2M can be strengthened merely by utilizing the properties of the maximum set with respect to P₉.

$$
 \boxed{|Z|\le\max\{2,M\}.}\tag{T12c}
$$

If a maximum set R of some G contains two rows, R\{z} and R\{z'}, that belong to D, then the only possible edge in P₉[R] is zz', and this edge must exist; otherwise, R would still be independent within P₉. Therefore, each row of D omits exactly one element from z,z'; it is impossible to omit a third isolated vertex. If no such R exists, then each maximum core corresponds at most to one omitted isolated vertex, hence |Z|≤M. This also implies that in the case of M=1, if rank(D)≥3 holds, then in fact |Z|≤1 must hold as well, because the corank of the two missing rows can at most be two.
It is proven that the isolated vertex is not renamed before the composition is performed.

(LCS2) provides support for G and ≤9; the short-pair separation results in 7≤|E(G)|≤10, Δ≤4, and α(G\J)=N−3, and each core vertex belongs to the independent set of at least N−4 points.
The complete fixed-three-point cover is generated as follows:

| N | complete bit mask domain | qualified label graph | isomorphism class |
|---:|---:|---:|---:|
| 5 | 512 | 43 | 6 |
| 6 | 4096 | 1045 | 37 |
| 7 | 32768 | 4608 | 54 |
| 8 | 262144 | 3180 | 17 |
| 9 | 2097152 | 630 | 3 |

All class diagrams in 117 satisfy M≤3 and |ℬ|+2M≤7. M=3 appears only in the case of N≤7; when N=8 holds, M≤2 also holds; when N=9 holds, M=1 holds as well. These three cases precisely represent the combination of three private leaf pairs and a non-empty central graph.
Thus, (T12c) and rank(D)≥3 ensure the validity of N+|Z|≤10; when n≥11 holds, the common isolated vertex set J₀=J\Z must be non-empty. Therefore, this reduction covers n≥11, in particular including the parameter domain of q≥14 that remains to be determined.
It is not claimed that the state count threshold for this pure compression reduction is optimal.

Among them, [Two-Exception Closure Theorem](thm-two-exceptions.md#problem4-two-exception-closure) has now excluded, through analytic proof, all twelve kernels (the 167 named domains), which include the unique maximal set and exactly two exceptional cases, and thus no longer relies on their dynamic computation.
[Private Exchange Hole Theorem](thm-disjoint-holes.md#problem4-disjoint-exchange-holes) Additionally, three types of private star kernels at position nine are excluded ( 29 named domains). The two mutually exclusive subfamilies together comprise fifteen kernels in the 196 domain.
In addition, [Theorem on Two-layer Safe Family for Common Holes](lem-common-hole-two-layers.md#problem4-common-hole-two-layer-bound), [layer capacity](lem-pair-capacity.md#problem4-safe-family-layer-capacity), [double-deletion hole closure](thm-two-deletions.md#problem4-common-hole-two-deletion-bound), [star shortest path](lem-star-geodesics.md#problem4-common-hole-star-geodesics), [kernel forcing for later-layer exceptions](lem-star-kernel.md#problem4-common-hole-late-kernel), [Proof by single-deletion row](thm-star-three-rows.md#problem4-common-hole-one-deletion-A), and [Analytic classification of the whole core](thm-common-hole-core.md#problem4-common-hole-complete-core) replace all fourteen domains of the common hole kernel, resulting in a total of sixteen complete kernels and 210 named domains.
[whole-core theorem for the doubleton case](thm-double-core.md#problem4-doubleton-complete-core) Replace another core with an eleven-member domain; currently, there are a total of seventeen complete cores and 221 named domains in these parts.
[Theorem on the Deletion of Isolated Vertices in Triangular Exchange Ports](thm-triangle-star.md#problem4-triangle-exchange-isolated-hole) Additionally, two label domains containing isolated vertices that cause omission are used to replace another core, thereby explicitly replacing the 223 domain; the remaining domains of this core remain open.
The original complete classification is retained below to illustrate the coverage of the remaining domains.

To generate the naming domain, select three to seven rows, and for each maximum kernel, delete at most two rows; record the identity of each isolated vertex based on which maximum kernels omit it. Then check rank≥3 to ensure it lacks at most two elements and satisfies the same two-point compatibility closure condition as in the previous section. Initially, there are 56845 candidate sets; after closure, the number becomes 18896. After merging them based on kernel automorphism and isolated vertex permutation, the final number of domains is 10142. The independent generation method directly enumerates all possible three-to-seven-row subfamilies for zero to three separately named isolated vertices, resulting in the same complete set of orbits. Both methods share the same closure criterion and are not described as two separate closure algorithms.
The rank matrix has at most seven rows, and the upper bound ≤7^(7/2)<1009 for the zero-one submatrix Hadamard ensures that this remains an exact rational rank determination. The fixed cover graph domain can also be independently compared with all graphs containing five or six vertices.

**The scope of application of this single common representation here.** In the case of a single gap, only targets of type I∪(J\{z}) may omit the common isolated vertex. Here, I is the tight core of G, and |I|=N−3≥2 as well.
If, after removing the unique common representative, the finite set in question remains independent within H_D, then every point in it must have appeared in some row of D; otherwise, a point that never appears would form an H_D edge with any other point in the set. Consequently, all these points co-appear with every other common isolated vertex within D, and adding more common isolated vertices does not alter this independence. Therefore, a single common representative is sufficient to check for any arbitrary positive number of common isolated vertices; this is not a general rule that applies to any number of gaps. The program also explicitly retains one, two, or three common isolated vertices on a point-by-point basis to verify all preliminary candidate closures; the structures of the seventh-layer 10142 domain and the eighth-layer 1988 domain remain identical. For more information on different categories of multi-gap structures, please refer to the explanations following (MH2).

```sh
python3 run.py script scripts/problem4/low_cover_core_domains.cpp --layer 7 --domains --control
python3 run.py script scripts/problem4/low_cover_actions.cpp 0 10142 4 --layer 7 --control --actions
```

The single-letter generator allows all D images to enter the corresponding independent set families of P₇; the exit distance requirement is changed to three, and the number of layers in each pair of points is changed to seven. This temporarily relaxes the actual two-step condition: in reality, a word of length ≤2 must map D into the independent set families in graph P₇, rather than just ensuring that each letter satisfies the safety requirement individually at least once.
Such relaxed negative results can still be used to rule out candidates, while positive results only indicate the need to add dynamic constraints and cannot be used as a basis for constructing the automaton or determining a lower bound.

In domain 1414 the one-step relaxation initially leaves eight vectors satisfying the original core-exit test. The bidirectional quotient condition below excludes all eight. Domain 1673 then leaves one quotient-compatible vector, excluded by the two-step test for the same letter. Such surviving vectors supply neither automata nor lower bounds.
`--stop-on-survivor` Clearly print `PARTIAL` when stopping in advance; do not include any unchecked suffixes in the exclusion list. All suffixes have been checked, and the complete coverage is shown in [final theorem](thm-four-exact.md#problem4-four-exact-eleven).

## Verification sources

- [low_cover_core_domains.cpp](../scripts/problem4/low_cover_core_domains.cpp)
- [low_cover_actions.cpp](../scripts/problem4/low_cover_actions.cpp)
