---
id: C-C9
status: computer-assisted
statement: "For synchronizing n≥9 and |S|=n−5, c(S)≥15 precludes P₈=C₉ plus isolates."
requires: [L-CYCLE-PRESERVATION]
---

# Excluding the layer-eight nine-cycle at codimension five

[Route](main-odd-cycles.md) · Uses [L-CYCLE-PRESERVATION](lem-cycle-preservation.md)

<a id="problem4-c9-eighth-layer"></a>

**Computational auxiliary proof; for any finite alphabet and any number of isolated vertices.** Let n≥9. When the automaton is in synchronization,
|S|=n−5. If c(S)≥15, then it is impossible for P8 to be obtained by adding n−9 isolated vertices to C9.
There is no requirement for strongly connectedness, initial image reachability, or a specified protected set. This conclusion only rules out the case where the short-pair graph has a codimension five; it has not been proven that all instances of m=5 and q=15 satisfy ac≤14.

**Complete reduction to a single letter.** Assume for contradiction that P8=C9∪J holds. Then, any word with a length of at most six that maps S to F={J∪T:T, which is the largest independent set of four points in C9 }, would imply that any composite word consisting of this word followed by at most eight more merging operations would compress S within fourteen steps. However, F has exactly nine members. Since synchronization rules out the possibility of non-compressing sets, the actual image family at depth five must contain at least six different members; moreover, each letter must be able to map these members back into F.

The rank of each letter is at least n−3. When the rank is less than |S|, compression is performed immediately; when it is equal to |S|, compression is carried out using method [word rank transfer](lem-peeling.md#problem4-problem4-short-pair-peeling--3-a-word-rank-bound-and-its-letter-consequence) within seven steps; when the rank is |S|+1, compression is achieved through a secondary migration within the same section within thirteen steps.
Therefore, the corank of c≤3 is... Every non-trivial kernel block is a clique of P1⊆C9; thus, the kernel consists exactly of a cycle edge matching with size c, while the remaining elements are isolated vertices. All isolated vertex inputs are distinct from each other and do not collide with any core input.

The sharp example of the odd-cycle property shows that the exceptional letter exactly retains six F members. Starting from [Equality holds intersection boundary (OC-E)](lem-cycle-crossing.md#problem4-odd-cycle-equality-crossing), the number of isolated vertices entering the tight core is t≤c−1; the permuted letters still satisfy J, hence t=0. Since at least one F member is retained, all J outputs have pre-images, meaning that all c omitted outputs fall within C9.

For an actual letter, remove all those inputs and their corresponding outputs that are mapped from J to J. The remaining nine core inputs and t isolated vertex inputs correspond to nine core outputs and t isolated vertex outputs. Label these two groups of isolated vertices as 9, … ,8+t, respectively, to obtain a complete single-step representation with size 9+t, where:

* The kernel consists of a cycle edge matching with size c≤3;
* For t≤max(0,c−1), each isolated vertex is injectively mapped into the kernel;
* For each isolated vertex, its output appears; all omissions in the output occur within the kernel.
* At least six largest independent sets, together with all isolated vertices, are preserved.

Input and output labels of isolates are chosen independently. This representation need not conjugate an actual letter. Its representatives cannot be iterated or raised to powers. The subsequent tests use only the one-step action on subsets and core edges and whether an input pair outside the cycle edges maps to a core cycle edge. The representation preserves exactly this information.
The deleted input is projected onto J, and no additional pre-images of kernel edges are generated. If the actual |J| is smaller than some enumerated t, the additional cases represent merely relaxations of the necessary domain, and no actual letters will be omitted.

**Two complete methods of generation are available.** For N=9, the matching size is c, and the number of matches is M(N,c)=N/(N−c)·binom(N−c,c). The number of normative transformations fixing c,t is

$$
 M(N,c)\,(N)_t\binom{N-t}{c}(N-c)!.
$$

Here, (N)_t represents the descending factorials for selecting different kernel outputs for t isolated vertices; subsequently, c omitted kernel outputs are selected, and the remaining N−c outputs are bilaterally assigned to the kernel blocks. By summing 0≤c≤3 and 0≤t≤max(0,c−1), 109952640 canonical transformations are obtained.
The number of retained representations is 22698, and the number of unique relevant function signatures after deduplication is 3906. Representations with different isolated vertex labels can have the same signature; these numbers are not interpreted as representing different original automata.

The main generator recursively assigns unused outputs to each kernel block, ensuring in advance that the outputs of all isolated vertices will eventually be generated.
For independent traversal, first select and output the omitted items, and then enumerate all possible permutations of the remaining items. The 22698 actual transition arrays retained by the two complete traversals are identical in each item. For Python, recalculate the set image from these arrays, verify the kernel edge image and the labels of all non-cycle edge pre-images, without reading the signature fields claimed by the original program.

**Common distance condition.** Let d_i denote the shortest distance for the i -th member of the F set to leave F, and let e_j denote the shortest length required to merge the j -th cycle edge. Synchronization ensures that all such distances are finite.
The subset exit paths can remove duplicate vertices; therefore, 1≤d_i≤9, 1, … ,max d_i all appear in each layer. When S is rotated to position zero, then d_0≥7 follows. The edges of the cycles satisfy 1≤e_j≤8, and the length of each merge operation outside the cycles is at least nine.

For each single-letter signature, let the set of its effects be denoted as a(i), where the distance between EXIT is zero;
Denote the edge operation on a cycle as b(j), which may involve immediate merging, pairing with another edge or a point outside the cycle. This signature is compatible with the distance vector if and only if all the following necessary inequalities are satisfied:

1. d_i≤1+d_(a(i)).
2. If edge j is merged immediately, then e_j=1; if it is mapped to edge l, then e_j≤1+e_l.
3. If some non-cycle edge input is mapped to the cycle edge l, then e_l=8.

Each d_i must also result from a step-down operation using a compatible letter; each e_j must either be immediately merged with a compatible letter or mapped to the edge of another cycle that is at a certain distance from e_j−1. In the latter case, the shortest path cannot first leave the edge region of the cycle, otherwise there would be at least nine additional steps, which would violate the condition of e_j≤8. For fixed vectors, all compatible signatures are used as the letter pool, so there is no restriction on the actual size of the alphabet, and letters used to represent vectors of different distances are not mixed together.

The program first enumerates all non-empty distance layers from low to high, applying the assigned inequalities and necessary downward supply pruning, and then proceeds to enumerate the cycle edge distances one by one. The complete results are as follows: 1520 recursive nodes for the subset layers, 28 distance vectors that satisfy the downward supply condition for all subsets, and 85044 recursive nodes for the cycle edge distances.
**zero joint distance candidates** This represents an exhaustive search over integer recursions, and it does not depend on the SAT/SMT state.

The independent check proceeds by enumerating from the highest subset distance downwards. For each unspecified distance, only the possible integer intervals are used for necessary pruning, and the exact exit distance of the retained vector is re-verified in the reverse direction using BFS.
Subsequently, the distances between cycle edges are enumerated in the reverse order of the vertices. The results include 7699 subsets of recursive nodes, 28 vectors, 186748 recursive nodes for cycle edges, and zero joint candidates. Both the main and independent checks successfully pass the positive verification using chains of length seven determined manually; these manual chains are only used for verification purposes and are not claimed to represent actual automata.

The same program is rechecked on C7, a domain with a corank of at most two, and an old complete domain that contains an isolated vertex: 252000 normative transformations selected through forced output filtering result in the original 1484 retained transformations and 896 signatures. The 14 subset distance vectors, 4946 cycle-edge recursive nodes, and zero joint candidates are also obtained. The old 604800 count also includes output assignments that did not retain any required members, and therefore cannot be directly combined with the total number of newly generated domains; the counts of retained transformations and signatures are consistent.

The above zero values are in contradiction with the necessary common distance of any actual automaton, thus eliminating the possibility of P8=C9.
Together with (OC1), this excludes the shape P_h=C9 plus isolates through h=8 for target fifteen at codimension five.
Other shapes of short-pair graphs still require separate treatment.

```sh
python3 run.py script scripts/problem4/upper_bound/odd_cycle_joint_distances.cpp --cycle 9 --threads 4
python3 run.py script scripts/problem4/upper_bound/check_odd_cycle_joint.py --cycle 9 --threads 4
python3 run.py script scripts/problem4/upper_bound/check_odd_cycle_joint.py --cycle 7 --threads 4
```

## Verification sources

- [odd_cycle_joint_distances.cpp](../scripts/problem4/upper_bound/odd_cycle_joint_distances.cpp)
- [check_odd_cycle_joint.py](../scripts/problem4/upper_bound/check_odd_cycle_joint.py)
