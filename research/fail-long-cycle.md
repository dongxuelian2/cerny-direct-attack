---
id: F-LONG-CYCLE
status: refuted
statement: "The direct 2k-cycle enlargement of the nine-step family admits the merger a b^(2k−2) a b a b a of length 2k+4 for k≥3, giving only 12 at k=4."
requires: [T-SINGLE-EXIT]
---

# Testing long cycles with a unique exit

[Route](main-transversals.md) · Uses [T-SINGLE-EXIT](thm-single-exit.md)

<a id="problem4-proper-transversal-lower-search"></a>

First, let us rule out a natural but too weak generalization. Consider the four-point cycle of the row family with codimension three; expand it to x₀, … ,x_(2k−1), while still swapping the end points z and x₁ of the long cycle in a, swapping x_k with the external point v, and moving x_(k+1) to z, keeping all other points unchanged. For b, perform a rotation across the two cycles and fix v.
Let S represent the entire long cycle, and {x₀,x_(k+1), … ,x_(2k−1)} represent the remaining elements. When (z,x_(k+2)) in k≥3 or S is

$$
 a b^{2k-2} a b a b a
$$

Compression, with a length of 2k+4. The trajectory of its points is as follows:
(z,x_(k+2))→(x₁,x_(k+2))→(x_(2k−1),x_k)→(x_(2k−1),v)
→(x₀,v)→(x₀,x_k)→(x₁,x_(k+1))→(z,z). This argument holds for all lengths of long cycles; in particular, the twelve-step upper bound given in k=4 makes it impossible to improve the codimension fifty-four-step lower bound.
What is proved here is that the obstacle to this extended approach lies not in the general impossibility of construction.

**A larger restricted finite family.** Fix the common L-cycle J, the 2k-cycle x₀,…,x_(2k−1) and the exterior point v. Partition U=Q\{v} into k pairs {x_i,x_(i+k)} and the singleton blocks of J.
b Rotate twice in a circular motion and fix v. a Fix J\{z} and enforce x_k a=v; for the remaining sources, enumerate all k pair blocks and all (k+1)! output block permutations of {z}, allowing each source state to freely select a point from these output blocks. x₀ is a safe option for its corresponding block, while x_k is the only state that should be disabled.
va can be any point in Q. Initially, S traverses J, adding each pair of points together.
This domain allows multiple collisions, which exceeds the limitation of previously allowing only one binary kernel in such sharp example of odd-core families.
It still preserves the cycle structure of b and the effect of a on their common point, thus not covering all automata that satisfy the theorem about the unique exit.

`scripts/problem4/proper_transversal_constructions.cpp` Use the inverse points of the actual states to check the synchronization and compression lengths of BFS; use the state diagram to verify strongly connectedness. For S that meets the requirements, further use the actual subset BFS to ensure that all safe single-point protections are effective and that it is reachable from Q. The complete results are as follows:

| k | L | n | complete transfer logarithm | strongly connected synchronization number | the maximum value of pure compression in this domain | check target |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 5 | 10 | 400 | 208 | 9 | 9 |
| 3 | 7 | 14 | 8064 | 4944 | 11 | 12 |
| 4 | 7 | 16 | 172032 | 114816 | 13 | 15 |
| 4 | 9 | 18 | 193536 | 130176 | 13 | 15 |
| 5 | 7 | 18 | 4423680 | 3129600 | 16 | 18 |
| 5 | 9 | 20 | 4915200 | 3498240 | 16 | 18 |

The pure compression maximum is computed over all strongly connected synchronizing transfer pairs in the domain and on the declared S, without any additional requirement for S reachability; therefore, negative results naturally also cover cases where reachability to S is satisfied. The first row contains exactly one safe nine-step instance that satisfies reachability requirements; the remaining rows do not achieve the specified compression goals.
For avoid-or-compress in the same row as n=18 and k=5, since its value originally exceeds q≤17, only pure compression control is applied; it is only when considering the conditions in the same row as n=20 that the first unsolved thresholds of m=6 and q≥18 come into play.
These limited negative results did not improve the general lower bound or numerical upper bound.

The independent Python small-domain control directly traverses a fixed set of 7⁵=16807 functions after each outward transition, and uses the actual intersection images to filter out 280 mappings. These mappings are then compared one by one with the C++ block-generated domains. Subsequently, all these mappings are checked for synchronization, compression, support, and reachability using the ordinary subset BFS. No point-to-point algorithm is reused in this process.
The targets 3, 5, 7, and 9 each retain 324, 21, 0, and 0 reachable safe states S; the outputs of both the one-thread and three-thread versions are identical, with a total of 345 positive and 1831 negative threshold controls. General parameters cannot be inferred from this information.

**Release complete control over core permutations.**`--all-pair-permutations` Extend the role of b in the kernel to maintain all 2⁴·4!=384 signed permutations of the four matching pairs; the interaction between common cycles and v remains as defined above. The complete domains of k=4, L=7, and L=9 contain 66060288 and 74317824 transition pairs respectively, with strongly connected synchronization numbers of 21689952 and 24550944; the maximum value of pure compression for both domains remains thirteen, and none of them reaches S. The respective execution times are 15.125 and 27.738 seconds.
This rules out the possibility that the aforementioned negative results are caused by a fixed-core single cycle, but it still does not represent a domain that includes all possible letters.
The independent seven-state control directly enumerates all 24 permutations of the core, and filters out eight permutations that maintain the matching relationship;
The obtained 2240 transition pairs match item by item with the C++ extended domain. The reachable safe numbers S for the target sets 3, 5, 7, and 9 are 992, 54, 0, and 0 respectively. Together with the original fixed b control, the actual subset BFS provides a total of 1391 positive and 8529 negative threshold controls, ensuring consistency for both one-thread and three-thread scenarios.

**Random exploration based on filtering by precise compression values.** Fix a strongly connected synchronizing automaton such that M_m=max_{|S|=n−m} c(S); for the time being, it is not required that S be reachable. The reverse point pair BFS provides the shortest merging length for all point pairs.

$$
 M_m\ge L\quad\Longleftrightarrow\quad
 \alpha(P_{L-1})\ge n-m\quad\Longleftrightarrow\quad
 \tau(P_{L-1})\le m.
$$

Therefore, M_m can be accurately computed on a fixed automaton without having to enumerate all subsets: Branch at the two endpoints of an uncovered edge, remove one point at each step and reduce the cover budget; if the degree of a certain point currently exceeds the budget, it must be included in the cover set. Combine this with the upper bound of Frankl–Pin to perform integer binary search.
`mutate_compression.cpp` Using this value and the truncation point, distance and guiding variations are applied; only candidate automata that achieve the goal are subjected to the original reachability check and avoidance checks. The latter process selects at most forty reachable automata S, so it is still possible to miss some lower bound witnesses. The pure compression scoring method is accurate for each visited automaton.
**Random trajectories do not provide an exhaustive search for the automaton space.** Failure cannot provide an upper bound.

With the initial value of unifying the two row families, each working thread uses an independently specified seed; the binary initial value is set to (p,t)=(n−2m+1,m−1). For the three-letter initial values, the identity element, the original a, and the original b are added in sequence.
All runs in the table finished normally. The counts refer to random proposals, including duplicates and candidates failing strong connectivity or synchronization. They do not count distinct automata. The initial configuration is resampled every 2,048 proposals.

| n,m,r | number of letters | number of proposals per thread | seed (including endpoints) | total number of proposals | The maximum M_m value accessed |
|---|---:|---:|---|---:|---:|
| 16,5,1 | 2 | 100000 | 728–731 | 400000 | 14 |
| 17,5,1 | 2 | 100000 | 732–735 | 400000 | 14 |
| 17,5,2 | 2 | 100000 | 736–737 | 200000 | 14 |
| 16,5,1 | 2 | 5000000 | 738–745 | 40000000 | 14 |
| 17,5,1 | 2 | 5000000 | 746–753 | 40000000 | 14 |
| 16,5,1 | 3 | 2000000 | 754–757 | 8000000 | 14 |
| 20,5,1 | 2 | 2500000 | 760–767 | 20000000 | 14 |
| 19,6,1 | 2 | 2500000 | 768–775 | 20000000 | 17 |
| 20,6,1 | 2 | 2500000 | 776–783 | 20000000 | 17 |

For dimensions five and six, a total of 109000000 and 40000000 proposals did not meet the required thresholds of fifteen and eighteen respectively. None of the above nine rows triggered any avoidance checks; the output `maximum_audited_ac=0` indicates that these proposals were not examined.**does not imply that the extreme value is zero** Additionally, use proposals n=17,m=5,r=2, 758, and 1000, along with objective fourteen, as positive controls to trigger eight checks and retain the existing fourteen-step evidence.
This candidate was further verified through explicit state reachability, the ordinary set BFS (with a length of eighteen to reach S and accessing 533 sets in total), and the common subset BFS of C++. The resulting value was found to be avoid-or-compress with a length of fourteen and the shortest reset length being ninety-three. It merely confirmed existing known values and did not yield any new lower bounds.

Prior to this, the original approach avoided using the scoring procedure to perform the binary and binary-letter search for n=16,m=5,r=1.
Each of the four seeds 716–719 and 720–723 generated 250000 proposals each, with the total number not exceeding fourteen.
For the two-letter search of n=17,m=5, seeds 724–725 from r=1 and 726–727 from r=2 were used; each seed generated 50000 proposals in total, resulting in a total of fourteen proposals. Once again, these proposals do not represent an exhaustive list.

For the 66281 binary automata with two to four states and all valid m combinations that allow precise scoring and independent control for complete traversal, there are a total of 198082 parameter groups. Among them, 56430 groups are strongly connected and synchronized. By performing pairwise forward BFS checks and exhaustive literal enumeration of all possible S combinations, and then comparing them with the reverse BFS results and the corresponding covered branches, it has been confirmed that all results are consistent.
For the remaining 6 to 20 states of the Černý automaton and the 6 fixed-seed local variation checks on the six binary row families 399, in 319 of these larger instances, the results were still consistent with those obtained through the exhaustive enumeration of word subsets.
The larger control set includes small-state instances with a pure compression value of 21, without confusing the five codimension regions of n≥11.
The algorithmic improvement stems from coverage parameterization; it is not claimed that the running times for different search objectives can be used as comparable benchmarks.

## Verification sources

- [proper_transversal_constructions.cpp](../scripts/problem4/proper_transversal_constructions.cpp)
- [mutate_compression.cpp](../scripts/problem4/mutate_compression.cpp)
