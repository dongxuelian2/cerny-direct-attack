---
id: L-KERNEL-PARTITIONS
status: proved
statement: "All eventual collision pairs of a finite transformation f lie in a given graph G iff there is a partition into G-cliques mapped blockwise by f with induced block permutation."
requires: []
---

# Stable kernels as clique partitions and pruning during assignment

[Route](main-entrances.md)

<a id="problem4-stable-kernel-partitions"></a>

**Analytic proof of the paper-equivalence of general finite transformations.** Let G be any simple graph on Q, and let its non-isolated support be K. For any transformation f:Q→Q, the following conditions are equivalent:

1. All the final merge pairs of f belong to G.
2. There exists a partitioning π of Q such that each block within G forms a clique (including single points), and f maps each block onto another block in such a way that the resulting block mapping is a permutation.

Proof of 1⇒2: Take π=ker(f^n). The kernel remains stable after step n, therefore f induces a well-defined block mapping.
If the images of the two pieces are the same, f^(n+1) has already merged them, and the stability of the kernel indicates that they were originally the same piece.
A bijection on a finite set of blocks is a permutation. Each non-trivial kernel block forms a clique of G.

Proof of 2⇒1: If the power combination of f combines two points, then the corresponding power of the induced block permutation also combines the two blocks in which these points are located. Since the permutation is reversible, the original blocks remain the same, and the connection between these two points constitutes an edge of G.

This characterization also directly establishes the property of anonymous output invariance: When the output permutation of K is fixed point by point, it preserves each tight core block and permutations the single-point blocks outside the cores. When combined with the induced block permutations, the result is still a permutation; the inverse permutation yields the reverse inclusion relationship. By first taking π as the stable kernel of f, we can obtain H_(fσ)⊆H_f, and then by swapping f and fσ, we can establish the equality holds. Thus, not only is the approach feasible, but also the stable kernel relationship is preserved.

`--stable-partitions` When explicitly outputting the assignments, use this equivalent condition and include the complete result of the screening in `--stable-kernel` as a cross-check. This process enumerates all the blockings of the core groups, with all elements outside the core being isolated vertices; it is essential to avoid mistakenly identifying stable core defects as binary letter defects.
Each actual step kernel block must be contained within some candidate block. When assigning an output to it, record the image of the corresponding block and ensure that the function is both surjective and injective; if no candidate sub-block can be extended to accommodate it, reject it immediately.
After all explicit assignments have been made, the remaining outputs consist of distinct single points outside the core. The final kernel block must belong to distinct groups that have not yet been assigned an image; this is sufficient, as the establishment of a bijection necessarily implies a permutation on the set of these blocks. The original condition regarding unit capacity ensures that these outputs can be assigned point by point.

This filtering precisely satisfies the same condition of a stable kernel. It does not introduce any additional assumptions about automata, nor does it use output arrows to replace the actual iterative process of transformation.

**Perform verification.** The seven newly added complete small domains cover three-point clusters, graphs with two-sided star structures, two non-intersecting edges, triangles with a tail, and three non-intersecting edges. These include additional explicit outputs as well as non-trivial anonymous output grids.
In both modes of retaining or removing the final stable kernel filter, the native cluster partitioning screening procedure is completely consistent with the distance signature and arrows obtained through iterative transformation of n step by step. It also checks the cases where forced distance signature is not allowed.
In total, 265329 transformations and 4380 actual preimage patterns are controlled through projection.
A separate exhaustive test on two five-state graphs takes all transformations and both permutations of the exterior outputs. Of 12,500 tests, 1,020 satisfy the stable-kernel condition and 11,480 do not. Kernel relations, cyclic sets and cover bounds agree throughout. For three disjoint edges the positive control f=(1,2,0,0,3,4) has one-step corank one and stable corank three, guarding against truncation of stable clique partitions by the one-step rank bound.

The two actual three-layer domains have also completed the native / final inspection comparison: for the core 12, the number of flags remains 8, the number of distance vectors remains 48, and the number of projections remains 745; for the core 106, its prefix (64,128,256) remains 1, 6, and 84.
The native executions took 141.424 and 70.038 seconds respectively; the former is slower than the 97.602 seconds required when the check is performed only after the mapping is completed. Therefore, no claims were made regarding acceleration or repeated initiation of the native eleven-layer search for the same domain based on these results.
This implementation maintains independent verification under the same conditions; the already completed kernel 12 has had its final inspection version made available for widespread use.

```sh
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --all-late-splits --depth 11 --terminal-reachable --literal-prefix --canonical-prefix --canonical-isolates --stable-partitions --controls-only
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --all-late-splits --depth 3 --stable-kernel --core 12 --threads 1
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --all-late-splits --depth 3 --stable-partitions --core 12 --threads 1
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --all-late-splits --depth 3 --stable-partitions --initial-flag 64,128,256 --core 106 --threads 1
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --all-late-splits --depth 11 --terminal-reachable --literal-prefix --canonical-prefix --canonical-isolates --stable-kernel --terminal-example --core 12 --threads 1
```


This figure also provides a more refined general bound than the vertex cover number. Let κ(G) denote the maximum value of Σ(B∈π)(|B|−1) obtained for all partitionings of G into clusters; equivalently, κ(G)=|K|−θ(G[K]), where θ represents the minimum number of cluster partitions. The stable kernel itself is such a partitioning, and therefore under the assumption of (PI5) ...

$$
 n-|C(f)|\le\min\{m-1,\kappa(P_{m-1})\}
 \le\min\{m-1,\tau(P_{m-1})\}.\tag{PI6}
$$

For the latter inequality, since any independent set intersects at most one point with each clique, it follows that θ≥α.
In particular, when G contains no triangles, all non-trivial clusters consist solely of non-intersecting edges, and in this case κ(G) is equal to the maximum matching number ν(G). For example, in a pentacycle with τ=3 but not κ=2, the non-periodic number of each letter is at most two. This inference holds for any parameters that satisfy the aforementioned assumptions; it remains a necessary condition, although the exact values of all parameters for Problem 4 have not been individually determined.

## Verification sources

- [slack_one_initial_flags.cpp](../scripts/problem4/upper_bound/slack_one_initial_flags.cpp)
