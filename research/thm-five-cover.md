---
id: T-FIVE-COVER
status: computer-assisted
statement: "In strongly connected synchronizing n≥10 every (n−5)-set satisfies c(S)≤h+7 whenever h≥1 and τ(P_h)≥5."
requires: [L-PEELING, L-SHORT-SPAN]
---

# A four-cover at codimension five after excluding twenty-seven cores

[Route](main-cover.md) · Uses [L-PEELING](lem-peeling.md), [L-SHORT-SPAN](lem-short-span.md)

<a id="problem4-five-cover-late-layers"></a>

**Computational auxiliary theorem; for any finite alphabet and any number of isolated vertices.** Let n≥10; the automaton is strongly connected and synchronizing. Let |S|=n−5. For each 9≤L≤21, it holds that

$$
 \boxed{c(S)\ge L\quad\Longrightarrow\quad
       \tau(P_{L-8})\le4.}\tag{FC5}
$$

Equivalently, for all h≥1, τ(P_h)≥5, they both force c(S)≤h+7; in the case of h≥14, it is directly obtained from Frankl–Pin. In particular, the target c(S)≥15 forces τ(P7)≤4. This does not rule out graphs that are covered by three or four elements; the vertex cover number constraint alone in this section is not sufficient to determine extreme values. Subsequently, it was determined that the value of [Complete exclusion for codimension five](thm-five-exact.md#problem4-five-exact-fourteen) is fourteen, but the complete value of Problem 4 remains unresolved.
S It is not necessary for the image to be reachable. This proof still utilizes the concept of strong connectivity to establish upper limits on the maximum degree and the number of edges in such graphs.
The fact that half-density reset row separation indicates that an increase in the row rank no longer requires its use does not justify removing the strongly connected assumption made in this section.

**From the domain of infinite states to the kernel of the graph.** Let h=L−8∈{1, … ,13}, S be independent within P_h; therefore, the vertex cover number is at most five. If it equals five, then the rank of the characteristic row space of the maximum independent set is D≤9.
When D≤7, the boundary of the short-pair row space has already been established c(S)≤h+7<L; when D=9, the maximal rank classification leads to P_h, which can be obtained by adding an isolated vertex to C9. The new analytic proof provides a stronger boundary for c(S)≤h+6.
Therefore, only D=8 is required.

According to the short-pair peeling lemma, the maximum degree ≤5 is... and moreover
|P_h|≤binom(7,2)+h−L=13; here, b=13=3m−2 indeed falls within the scope of application of this lemma.
The four types of core theorems discussed in the previous section thus provide a complete, finite graph domain that is independent of n: such a core contains either eight or nine points, has a row rank of eight, a maximum degree of five, and at most thirteen edges.

`near_max_rank_cores.cpp` generates all four structural classes directly, giving eighteen types on eight vertices and nine on nine vertices, twenty-seven in total. For the first class replace the six tetrahedral edges by paths of odd lengths, adding two vertex pairs in total. There are twenty-one labeled base choices. Adding edges up to the limit gives 20,748 combinations of base and extra edges to test. Exactly 543 pass, including repetitions across bases, and isomorphism reduction leaves eighteen types. The program generates the other three classes from the theorem without a stored graph inventory.

The maximum independent set of the graph is calculated one by one; the row rank is reduced modulo 1009, and this provides an exact determination.
For the core ≤9 and the row weight ≤4, the absolute value of each relevant integer subexpression is bounded by Hadamard and at most 4^(9/2)=512<1009. Therefore, non-zero integer subexpressions will not vanish when taken modulo 1009.
Normalized traversal degrees and all intra-class permutations allowed by the subdivision of adjacent colors do not involve any probabilistic isomorphism determination.
As an independent control for the smaller parameter, when the same structure generation method is applied to all 32768 six-point labeled graphs and 2097152 seven-point labeled graphs with edge number ≤9 and structure parameter m=4, exactly 540 and 12852 qualified labeled graphs are obtained respectively, and the complete set of orbits remains the same in both cases. This control does not replace the general structure theorem.

**Complete binary domain.** Let the size of the kernel be N∈{8,9}, and its family of maximum independent sets be F0.
The complete set family F consists of each member F0 together with all isolated vertices J. All actual images of length ≤7 must belong to F. Strongly connected synchronization ensures that the space of track rows increases significantly, resulting in images of length ≤6 that span at least seven dimensions. Each letter corresponds to a subfamily F that maintains at least one row rank ≥7.

The new lemma regarding the preservation of rank (PRD2) directly establishes that each letter has a corank ≤2, without any further requirements h≥6.
Each non-trivial kernel block must also be a clique of P1⊆P_h. Isolated vertex inputs must not collide with each other, nor with the core inputs. Therefore, the complete kernel domain consists of all the clique partitions of the kernel, resulting in a corank of c≤2.
All isolated vertex kernel blocks consist of a single point. When the corank is two, (PRD3) also requires that the induced graph on the image be C5 with the isolated vertex added; the main generator does not use it to perform deletion operations, but instead verifies each element one by one after the complete assignment has been made.

If a letter has t isolated vertices entering the kernel, and if all inputs and outputs from J to J are removed, then a one-step representation results with N kernel inputs, t auxiliary inputs, and corresponding N+t outputs.
Every auxiliary output must appear, so only core outputs may be missing. Auxiliary inputs and outputs can be renamed independently. This preserves the one-step images of sets and core edges and the nonedge-preimage flags. It does not justify iterating the projected transformation or testing powers of a letter.

To define t, take a subset of the preserved rank ≥7 subfamilies; assume that there are b such kernel blocks in which the corresponding value is always one.
The dimension loss of the kernel projection is at most c, hence the projection rank is ≥7−c. On the other hand, among the N−c core kernel block columns, b of them are identical, so the projection rank is ≤N−c−b+1. Therefore, b≤N−6.
Each auxiliary output must be supplied by a core block with identity function; therefore

$$
 t\le b\le N-6\in\{2,3\}.\tag{FC5a}
$$

`near_max_rank_actions.cpp` Comprehensively enumerate all these partitioning of the clusters and the output sets resulting from their entry into the kernel.
Name auxiliary inputs in increasing order of their core images and auxiliary outputs in order of first use. Assign distinct unused outputs to the remaining kernel blocks. Early pruning asks only whether the current membership-column matching could still preserve an input subfamily of rank ≥7. On completion recompute all actual set images from the transition array and assert exact agreement with the candidate columns. Partitioning tasks by kernel partition and the set of outputs entered in the core leaves no overlaps or omissions.

A total of 16901 canonical transition representatives and 12187 related signatures from the twenty-seven kernels are retained.
Extending the kernel domain through corank four leaves all signatures and core output arrow unions unchanged entry by entry. This is an independent finite control for (PRD2), whose general proof is analytic. A separate direct generator enumerates all admissible kernel partitions and distinct output assignments on the core plus one isolate, without membership-column pruning. On every core its full signature set agrees with the generator allowing two or three auxiliary points.
This indicates that these additional auxiliary points on the graphs do not introduce any new relevant signatures; the mathematical basis for integrity remains (FC5a) and the traversal of all tasks, rather than the unproven assumption that only one isolated vertex is allowed.

**Common distance domain and comprehensive verification.** Each member of F has a finite exit distance d_i, and each core edge has a merging distance e_j∈{1, … ,h}. If c(S)≥h+8, then some d_i≥8.
The rank of the set row space is eight, which is less than n; the increase in the rank of the strict orbit further indicates d_i≤8. By examining the letter prefixes along the rows with the maximum distance, the necessary conditions for each layer can be determined.

$$
 \operatorname{rank}\{\chi_T:d(T)\ge j\}\ge9-j,
 \qquad 1\le j\le8.\tag{FC5b}
$$

The program traverses all non-empty exit layers in ascending order. It allows the maximum distance to exceed eight by at most one safe relaxation, and uses (FC5b) to eliminate any remaining layers that are impossible. For each complete distance vector, all signatures that satisfy d_i≤1+d_(f(i)) are retained, ensuring that each row contains at least one actual decrease in supply.
There is no pre-defined limit on the size of the alphabet, and letters are not mixed from different vectors when being used.

For core edges, the immediate merging requirement e_j=1 must be satisfied; the edge arrow j→l must meet requirement e_j≤1+e_l; any output edge resulting from non-edge input of the pre-image must satisfy e_l=h. Each core edge must either be immediately merged by some compatible letter or reduced to a core edge with one less distance. Since P_h cannot be a plateau in a complete graph, it is also required that distances 1, … ,h each appear exactly once. In the case of integer domain propagation, only values without such a supply are deleted; for the remaining domains, exhaustive enumeration is performed using branching recursion. Another check involves assigning values in the reverse order of edges, without using domain propagation, and verifying each combined candidate value on the distance vectors of each complete set.

The complete results for each h=1, … ,13 are the same: a total of 13167 exit recursive nodes and 479 set distance candidates in the twenty-seven kernels; each candidate is rejected at the root node of the merge distance domain, hence there are a total of 479 nodes in the merge distance domain.**zero joint candidates** The checks for independent edge assignments in the reverse order consistently yield zero values for all thirteen h elements. The verification procedure must take into account the non-zero distance constraints of C5; it cannot consider "all test results being zero" as the sole criterion for verifying the correctness of the checker.

Any actual automaton would supply common signatures and distances in the complete domain above. The zero count therefore excludes τ(P_h)=5 and proves (FC5). This is a computer-assisted proof. No Lean formalization is claimed. The four-class graph structure theorem alone does not give the automaton exclusion.

```sh
python3 run.py script scripts/problem4/near_max_rank_cores.cpp 4 9 4 --literal
python3 run.py script scripts/problem4/near_max_rank_cores.cpp 5 13 4
python3 run.py script scripts/problem4/near_max_rank_actions.cpp -1 4 --all-caps
python3 run.py script scripts/problem4/near_max_rank_actions.cpp -1 4 --literal 1
python3 run.py script scripts/problem4/near_max_rank_actions.cpp -1 4 --compare-defects
```

## Verification sources

- [near_max_rank_cores.cpp](../scripts/problem4/near_max_rank_cores.cpp)
- [near_max_rank_actions.cpp](../scripts/problem4/near_max_rank_actions.cpp)
