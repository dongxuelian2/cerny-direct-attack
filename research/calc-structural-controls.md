---
id: C-STRUCTURAL-CONTROLS
status: computer-assisted
statement: "Among all maps on six and seven states, the two-deletion-per-side K₃,₃ controls admit 144 and 360 respectively, and the local tight K₄⊔K₂ controls admit 576 and 1728 respectively."
requires: [L-THREE-DOMAIN-RANKS, L-TIGHT-CLIQUES]
---

# Independent controls and remaining computational dependencies

[Route](main-short-pairs.md) · Uses [L-THREE-DOMAIN-RANKS](lem-three-domain-ranks.md), [L-TIGHT-CLIQUES](lem-tight-cliques.md)

`check_paper_rank_reductions.py` Reconstruct each actual image from the holes, and use rational elimination to verify the relationship between row rank, zero sum, the five cycles, and the direction of the triangular kernel; additionally, use actual transitions to check the exit words of closed-T.
It simultaneously checks the strongly connected synchronization and reachability of n=5, as well as the boundary examples of c(S)=10.
These finite controls support copying and boundary checking; the general parameter conclusions are derived and proven from the preceding text.
`check_paper_family_reductions.cpp` In addition, completely traverse all 46656, 823543 mappings in n=6 and 7, and directly check the safety conditions for the two deleted rows on each side of K₃,₃, as well as the local conditions for the tight layer K₄⊔K₂.
There are 144 and 360 mappings that satisfy the former condition, and 576 and 1728 mappings that satisfy the latter condition; all of these conclusions are valid.
These constitute a complete set of controls for local transformation lemmas; however, it is not claimed that every local mapping can be used to construct a short-pair layer.
It was also confirmed that the control using the actual subset BFS of `check_rank_descent.py` could run through successfully again.

`check_single_edge_obstruction.cpp` Use all 33867 labeled simple graphs with at most six vertices to verify (SE0) as well as the two equivalent structural criteria; 989 cases meet the requirements, and the count of strictly preserved rows in 24532 general s cases passes the verification. Additionally, check 49 multi-part, deletion matching cases, as well as b=2 negative control parameters.</x1>
For 30 explicitly strongly connected synchronizing automata, the required P₁ graphs (including their smaller subsets and common isolated vertices) need to be verified. 1199 independent subsets should be checked against the ordinary subset BFS and (SE1). In addition, for a non-strongly connected synchronizing ternary automaton with positive control, six binary sets need to be examined further to confirm that strong connectivity is indeed not required.
None of the 66,281 binary inputs on two through four states realizes a P_h satisfying the graph hypotheses. These inputs supply zero nonvacuous tests of the compression bound.
None of these checks can replace the analytic proof of any parameter in (SE1), (SE2), and (MPN).

`check_two_exception_closure.cpp` On all 33867 graphs with at most six vertices, the classification of unilateral image cases that are exceptions was verified; in addition, 5998081 local mappings were thoroughly examined on twelve representative graphs. Among these, 33824 four-row safe families included 10432 cases involving the deletion of isolated vertices.
The non-intersecting hole control ensures that all the central edge graphs of k=3, along with the isolated vertices of zero and one, are completely arranged on the forced maximum set image. Then, the central output is completed to form 1183488 legal four-row safe mappings. Among them, 89344 mappings do not include Z, and at least two rows in each mapping exit. 721920 mappings that represent third-type exceptions and are considered unsafe are retained, confirming that there is no mistake in assuming all five rows are safe. These are still local controls, and it is not claimed that the specified P_h condition is actually achieved.

`check_three_exception_closure.cpp` Additionally, verify the classification of the three exceptions for all 33867 graphs with at most six vertices, the 4436 five-row safe local mappings represented by the four difficult cases, as well as the actual two-step and three-step combination processes. Under any β control conditions, the 1680 exceptional Johnson triangles all possess a common intersection structure; for the eight graph templates containing isolated vertices, 1068 of them force the existence of legal local mappings that maintain the image relationship M, and the kernel relationships for these mappings have been verified. In the independent `--coverage` mode, only the static graph domain and existing filters are reconstructed to reproduce the intersection counts of the 521 kernel, 7960 original domain, and 7519 dynamic domain, without performing any dynamic solution processes again.
The analytic proofs for finite control and any parameters of (ECC), (THC), and (ECK) are presented separately.

`commonhole_exit.cpp` independently exhausts 528 and 1,446 local maps with zero and one isolate respectively, checking the entrance normal form, protected pairs and successors of private edges inside the graph. A second generation method checks the complete local domains for k=2,…,5. Ordinary pair BFS in actual Černý automata checks (PGC), with a negative control where the size bound fails without closure. Five-row safety tests check high multiplicity when Af=B and the single-exit condition after Af∈D. Another 126 templates for variable k check the unique possible new pair in (SLC-CH), and 97 nonempty actual Černý safe-family and layer-gap inputs check (SLC). For k=3,…,5 and zero or one isolate, the common-hole controls exhaust maps from Z=M∪{u₁,u₂} to Q by first permuting each possible image of M with at most one edge, then assigning the two centers. Of 42,942 maps safe on four rows, 9,896 take Z outside itself and all cause at least two rows to exit. The other centers lie outside the input Z and are neither assigned nor counted. These are partial maps. A separate negative control checks a single exit after removing the common point. The star controls test 292,434 local maps with k=2,…,5 and zero or one isolate for the three-point image and private-edge closure after removing the container of the current index. At the three-row boundary, of the 1,680
local maps, 91 pass the necessary distance tests. All of them satisfy successor closure inside the graph for the final two pairs. For one or two noncorresponding late exceptions a complete test of partial maps on M and those centers checks private kernels when Af changes, high multiplicity in both dangerous orientations and equal-size closure of N. The negative control in which the corresponding index does not force an immediate kernel also passes.
Unspecified central outputs are not included in the count of mappings; local mappings are not considered as actual P_h implementations.
`--coverage` reconstructs only the 14 earlier named domains of the common-hole core. It recognizes D, the two deletion holes, the corresponding triple, noncorresponding exceptions, the isolate star and both three-row families with one deletion row. It checks their union without repeating the dynamic exclusion.
`--one-deletion-controls` Another exhaustive search reveals that / one isolated vertex, four types of deletion holes, two types of later layer families, and two types of initial rows combine to form 28 local domains, resulting in a total of 7075 valid mappings. These need to be checked against the required letter forms. The 24 input values retained under the weak layer budget all fall within the types of images that will be further processed in the main text.</x2>
They are neither complete implementations of short-pair graphs nor domains that have been excluded by the program. The 452 mappings directly verify the in-graph successors closure of the single-point-to-set family {p_r}. The full parameter argumentation regarding the original image and the non-decreasing property is presented in the single-deletion row theorem; these finite controls are not used to replace the proof itself.
`--final-support-controls` Further, on the isolated vertex / and at k=3, … ,5, thoroughly check the 24 local domains and the 8408 local mappings defined at Z=M∪{u_i,u_j}. Input: 4776 row families that maintain the actual first layer, and 3632 sets that preserve the true state set Z; the outputs from the remaining centers have not been specified or counted.
Complete row families with zero to two isolated vertices require additional verification according to the classifications in d and e. A total of 150 label families satisfy the condition of two-point closure, while M label families do not meet the safety criteria. The aforementioned control mechanism does not utilize a dynamic distance solver.
The proofs for (CHB) and (CH-core) adopt the same three paper-based classification methods as those for R₁, d, and e described in the main text.


The main theorems for codimension four and five remain computational in nature, requiring auxiliary proofs. In this section, it has not been possible to provide analytic proofs for all 91 four-covering kernels, 10142 named domains, 2294 five-covering kernels, and 3206988 dynamic domains.
All action-projection dependencies at codimension three have been replaced. Replacements for the balanced bipartite case, the specified unique-maximum families, the twelve unique-maximum cores with two exceptions, the three private star cores, the full common-hole core, the 521 cores of the small-exception branch at codimension five and the tight-layer clique components apply only to the portions listed for each.
In general, the exact extremals of m≥6 and q≥3m, as well as the conjecture regarding Černý, remain unsolved.

## Verification sources

- [check_paper_rank_reductions.py](../scripts/problem4/check_paper_rank_reductions.py)
- [check_paper_family_reductions.cpp](../scripts/problem4/check_paper_family_reductions.cpp)
- [check_rank_descent.py](../scripts/problem4/check_rank_descent.py)
- [check_single_edge_obstruction.cpp](../scripts/problem4/check_single_edge_obstruction.cpp)
- [check_two_exception_closure.cpp](../scripts/problem4/check_two_exception_closure.cpp)
- [check_three_exception_closure.cpp](../scripts/problem4/check_three_exception_closure.cpp)
- [commonhole_exit.cpp](../scripts/problem4/commonhole_exit.cpp)
