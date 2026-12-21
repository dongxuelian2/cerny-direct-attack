---
id: T-FOUR-THIRTEEN
status: computer-assisted
statement: "In strongly connected synchronizing DFAs with n≥8 every (n−4)-set compresses within 13, by the 45-core exclusion."
requires: [T-FOUR-COVER, L-ADJACENT-DEFECT, T-THREE-UPPER]
---

# Forty-five core exclusions and a thirteen-step bound at codimension four

[Route](main-four.md) · Uses [T-FOUR-COVER](thm-four-cover.md), [L-ADJACENT-DEFECT](lem-adjacent-defect.md), [T-THREE-UPPER](thm-three-upper.md)

**Later result.** The [exact codimension-four theorem](thm-four-exact.md) gives the final bound. The reduction below has its own hypotheses.

<a id="problem4-four-global-thirteen"></a>

**Computational auxiliary theorem: The total number of states and any finite alphabet.** When a strongly connected synchronizing automaton satisfies n≥8, every subset of (n−4)- can be compressed within thirteen steps. Consequently, all valid parameters for Problem 4 satisfy the condition.

$$
\boxed{F_{\rm bin}(n,n-4,r)\le F(n,n-4,r)\le\min\{n-r,13\}.}\tag{G13}
$$

**Reduce from any number of states to forty-five graphs.** Given (SCT2), it is only necessary to exclude c(S)=14.
The codimension three-nine step boundary and S independently determine τ(P₉)=4 within P₉.
For each Sw of |w|≤4, it is the largest independent set of P₉, and the union of these images results in Q:
Any state can be reached from the dense initial set S within at most four steps.

Let I be an independent set of maximum size of P₉, as well as C=Q\I and |C|=4.
For each c∈C, take the largest independent set that contains c; the part X⊆C of this set that is exchanged with I satisfies the conditions that X is independent and |N_I(X)|=|X| ... The union of these X forms C.
Taking the union successively, the neighborhood submodularity and |N_I(Y)|≥|Y| (independent of Y⊆X ) ensure this.
|N_I(C)|≤|C|=4. Therefore, the size of non-isolated support is N≤8.
Equivalently, this can also be derived from the fully covered case of the existing tight exchange lemma.
All isolated vertices J are contained in each maximum independent set; after removing them, the core independent set size becomes N−4.

The row rank of the orbit strictly increases within the safe range; therefore, the row rank of the maximum independent set is at least five.
Deleting the sequence of isolated vertices of identity does not change this corank, since the coordinates of the kernel rows are always N−4>0.
The short-pair graph cannot be a platform before the complete graph; hence |P₉|≥9. The short-pair peeling lemma is established using L=14 and h=9 to derive |P₉|≤10 and the maximum degree ≤4. Thus, the domain of the complete kernel is

$$
5\le N\le8,\quad9\le|E|\le10,\quad\Delta\le4,\quad
\alpha=N-4,\quad\operatorname{rank}\mathcal F\ge5,
\quad\bigcup\mathcal F=V,
$$

Here, ℱ represents all the maximum independent sets of the kernel; the kernel contains no isolated vertices.
`compression_fourteen_cores.cpp` This domain is completely generated in this way; another generator fixes a four-point vertex cover and independently traverses all the graphs in the complement set that have no edges. The isomorphism classes obtained in this process are identical for each case.

| Number of core points N | labeled graph with complete check within the degree bound | labeled graph that satisfies all conditions | isomorphism class | number of maximum independent sets |
|---:|---:|---:|---:|---|
| 5 | 11 | 1 | 1 | 5 |
| 6 | 5341 | 2790 | 11 | 5 or 6 |
| 7 | 456456 | 78120 | 23 | 5 or 6 |
| 8 | 15290786 | 203280 | 10 | 5 or 6 |

A total of 15752594 graphs within the degree bound were examined, resulting in 45 different categories. The sizes of the complete bit mask domains for the independent cover generators are 1024, 16384, 262144, and 4194304 respectively.
The rank is calculated with respect to the module 1009; the zero-one submatrices Hadamard of order at most eight have a dimension less than that of 1009, hence their ranks are equal to those of rational numbers, and this does not constitute a probability rank test.

**A finite representation of all actual letters.** The corank of each letter is at most two, and all these checks are included in P₁⊆P₉.
It must maintain at least one sub-family of rank four within ℱ∪J, because the actual image of depth three remains a safe image of depth four after passing through it. The rank of the image of the retained rows is at least 4−2=2, hence there are at least two different output maximum sets.
The input of an isolated vertex must not collide with any other input; the t outputs that enter the kernel of this isolated vertex are all contained within the intersection of the kernels of these two largest sets, hence t≤(N−4)−1=N−5≤3. All outputs from isolated vertices must be provided, so exactly t kernel blocks output to these isolated vertices.

By removing the inputs and outputs related to the remaining isolated vertices, the complete coverage can be represented in a single step using point N+t:
The core kernel block is a clique in the graph, with a total corank of ≤2; t auxiliary inputs enter the core in a one-to-one manner.
All auxiliary outputs are supplied by the core kernel block; the actual maximum row rank of the subset family ≥4 that is maintained.
The input and output auxiliary tags can be normalized separately.**Not combining these individual steps to form an automaton**.
The retained signatures only record the single-step image of each maximum set, the kernel edge image, the mandatory conditions for the non-edge pre-image, as well as the actual output arrow of each kernel input (all outputs from isolated vertices are uniformly labeled as “outside the kernel”).

The main generator assigns outputs block by block for each kernel. The independent generators first select four linearly independent source maximal sets, traverse all their ordered target tuples, and then individually input the columns containing the matching four members.
Allow zero columns, duplicate targets, and all cases where t≤N−5 appears multiple times, and directly check the kernel and corank.
Any actual letter maintains such four lines, and therefore the resulting domain in the next step is also complete.
Both methods produce the same complete set of signatures and state arrows for all 45 tight cores.

**Common distance check.** For each maximum set I∪J, let d_I denote the word length of the shortest word that does not belong to this family of maximum sets.
For each core edge e, let its actual merging distance be denoted as b_e.
Synchronization ensures that 1≤d_I≤|ℱ| is satisfied, and certain conditions for d_I≥5 are also met; in addition, all non-empty distance layers appear consecutively.
The edge distances lie in the range 1, … ,9, and all nine layers are present because P₉ is a true non-complete graph.
Every letter must respect the one-step inequalities for subset and pair distances. Every distance must have a one-step descent witness from the same compatible letter pool. If a nonedge maps to a core edge, that edge must have distance nine.
If the rank of the row family of d_I>j is lower than that of 5−j, it is also unable to accommodate the corresponding actual short image of the initial slow set, therefore it is excluded.

The program traverses all subsets in a complete manner before exiting the layer. Subsequently, it checks the edge distances by propagating according to two different sequences and under various constraints.
The complete running result without deleting the tight core set in advance is as follows:

| N | vectors that are compatible with both distances simultaneously | A vector in a compatible letter pool does not have a non-empty closed set of kernels. |
|---:|---:|---:|
| 5 | 0 | 0 |
| 6 | 6 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |

The six surviving vectors originate from three six-point tight cores, two vectors from each core. The state arrows that indicate compatibility with the respective letter pools all leave behind non-empty closed sets of cores. In the original case n≥8, since the six-point cores are proper subsets, the property of strongly connectedness excludes all six vectors.
**When N=8 or the original n=8, it is not possible to completely enclose and exclude strongly connected components using the entire tight core.** In this domain, there are no distance vectors before applying the closed set condition; therefore, the above conclusion still holds for n=8. Letter alphabets of any size are included in the common pool of letters, and no assumptions regarding binary alphabets or a fixed number of letters are made. Thus, c(S)=14 is excluded, completing the proof of the thirteen-step compression bound.
In the case of the original problem n=6,7, (G13) is completed by using the avoidance boundary of q≤6.

The time taken for a single run without the distance layer, where complete distance checking is performed without premature pruning, is 421.417 seconds. After adding the necessary pruning rule that “remaining edges are sufficient to supply the missing distance layers”, the time taken for a complete run with all independent controls enabled is 144.232 seconds. In both cases, the same six vectors are obtained, and all of them are excluded.
An eight-state sharp example, used as a positive control, retains 2554 common distance vectors in the same rank-four domain checker at h=2, among which 1112 vectors satisfy the necessary conditions for kernel-based exit; the program does not mechanically exclude all inputs. For independent positive and negative controls of the subset BFS within /, see the previous section.

```sh
python3 run.py script scripts/problem4/compression_fourteen_cores.cpp 4 --actions --control
python3 run.py script scripts/problem4/check_short_pair_core_bounds.py
```

**A direct consequence of the codimension being five.** For n≥10 and (G13), the pure compression conclusion leads to C₄≤13, thus τ(P₁₃)≥5. Substituting [Theorem on Complete Coverage with Codimension Five](thm-five-cover.md#problem4-five-cover-late-layers) yields C₅≤13+7=20, and this holds true for all valid parameters m=5.

$$
\boxed{F_{\rm bin}(n,n-5,r)\le F(n,n-5,r)\le\min\{n-r,20\}.}\tag{G20}
$$

The valid parameters of n<10 are completed by using the original avoid-boundary set of q≤8. This inference also inherits the computational auxiliary property.
In this step, the interval m=4,q≥14 is reduced to [11,13]; subsequently, [complete thirteen-step elimination](thm-four-twelve.md#problem4-four-global-twelve) is further reduced to [11,12]. m=5,q=15 remains unchanged as [14,15], while the general upper bound for q≥21 is decreased from twenty-one to twenty. It is not claimed that thirteen or twenty can be achieved, nor is the lower bound for full-parameter matching or the complete set Problem 4 resolved.

## Verification sources

- [compression_fourteen_cores.cpp](../scripts/problem4/compression_fourteen_cores.cpp)
- [check_short_pair_core_bounds.py](../scripts/problem4/check_short_pair_core_bounds.py)
