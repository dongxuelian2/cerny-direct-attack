---
id: C-C7-C9
status: computer-assisted
statement: "At k=3,4 the finite common-distance test for synchronizing P_h=C_{2k+1} plus isolates gives c(S)≤h+k+2 for every (n−k−1)-set."
requires: [L-EXIT-RIGIDITY]
---

# C₇ and C₉ at every layer without a letter rank hypothesis

[Route](main-odd-cycles.md) · Uses [L-EXIT-RIGIDITY](lem-exit-rigidity.md)

<a id="problem4-c7-c9-uniform-cycle-bound"></a>

**Computational auxiliary proof; for all n, h, and any finite alphabet.** In a synchronizing automaton, if P_h=C_(2k+1) is augmented by any isolated vertex k∈{3,4}, then every set S of size n−k−1 satisfies

$$
 \boxed{c(S)\le h+k+2.}\tag{OC4}
$$

That is, c(S)≤h+5 when C7, and c(S)≤h+6 when C9. In this case, there is no need for strongly connectedness, initial image reachability, protected states, or a lower bound on the rank of letters. Compared with (OC1), the lengths of these two cycles are further reduced by the same amount.

**The number field of layers is complete.** For a synchronizing automaton, a short-pair graph cannot become a complete graph before certain conditions are met:
If P_i=P_(i+1), the recursive application of the short-pair preimage transformation would result in all subsequent layers being identical, which contradicts the possibility of ultimately merging all point pairs. Therefore, when P_h contains only N=2k+1 edges, 1≤h≤N must necessarily exist. In the case of N≥5, this cycle constitutes a true non-complete graph, thus eliminating any possibility of omitting an instance of h>N.

Assume for contradiction that c(S)≥h+k+3 holds. If all images with a depth of at most k+2 are contained within F, then a merge operation involving at most h steps would result in a compression within h+k+2 steps. Since there are at least k+2 distinct images at depth k+1, each letter must maintain at least k+2 members of F. Therefore, in this case, only the kernel of a single step would belong to P1⊆C_N:
The nuclei must be matched along the edge; the range of coranks is now the complete set 0≤c≤k, and it is no longer truncated to c≤k−1.
From (OC-E), the number of isolated vertices that cross into the tight core remains at most c−1; permutations do not cross into it.
In the previous section, the independent input / results in an output label reduction that covers all actual letters; therefore, all possible maximum matching scenarios must also be exhaustively listed.

The common distance check is the same as in the previous section; only the upper bound of the cycle edge distance and the external pre-image distance that must be achieved are changed to the current h. Then, h=1, … ,N are traversed respectively. The total number of standard generators is still calculated using the formula from the previous section, but the upper bound for c is changed to k. The complete domain is as follows:

| cycle | total number of normative transformations | preserving transformation | signature | Subset distance candidate | joint candidates for all layers |
|---|---:|---:|---:|---:|---:|
| C7 | 351960 | 4424 | 1190 | 14 | h=1, … ,7 are all zero |
| C9 | 121655520 | 84906 | 4554 | 28 | h=1, … ,9 are all zero |

The main and independent output processes yield exactly the same retained transition array; the independent program then reconstructs all signatures from this array.
The main test assigns subset distances in increasing order and cycle edge distances in forward order. The independent test assigns subset distances in decreasing order and cycle edge distances in reverse order, confirming exit vectors by reverse BFS. Each test separately reaches zero survivors for every h.
The independent subset recursions visit 628 nodes for C7 and 8,271 for C9. At the largest layer h=N, the main and independent cycle-edge recursions visit 8,596 and 16,226 nodes for C7 and 149,743 and 331,687 for C9.
The subset-distance relaxation can also retain pools consisting solely of permutations. (OC-D) uses the presence of a singular letter in the actual synchronizing alphabet, so it need not hold for every relaxed vector. Independent checks confirm that the relaxed pools violating this layer shape contain no singular letter. The full merger-distance test still excludes them.
The number of these nodes is merely used for verification purposes;
The coverage of all h and all actual letters arises from the aforementioned mathematical reduction.

**The counter-control and true boundary of C5.** When the exact same method is applied to k=2, the 1920 specification transformations retain 310 arrays, 210 signatures, and 12 subset distance vectors. For h=1, there are no joint candidates; for h=2,3,4,5, two of each are retained; the main program and the independent program are consistent. Therefore, the checker will not mechanically reject all cycle lengths. Furthermore, the five-state Černý automata a=(1,2,3,4,0) and b=(0,1,2,3,0) satisfy P5=C5, while the compressed length of S={0,2} is ten.
For the independent set BFS, check the distances of all ten pairs of points; for a⁴ba⁴b, these distances should indeed equal the specified length.
Therefore, expanding (OC4) to k=2 will incorrectly result in c(S)≤5+4=9.
The two numbers in h=2,3,4 are merely the necessary conditions for survival; it is not claimed that they can all be implemented by an automaton.

This proves (OC4) and serves as a more general alternative proof to the exclusion in layer eight C9 of the previous section.
The entire paper-based reinforcement of k≥3 is now being completed by [proof of full cycle length](thm-all-odd-cycles.md#problem4-odd-cycle-all-lengths-bound); however, the completion of the complete Problem 4 and other short-pair graph structures cannot yet be declared.

```sh
python3 run.py script scripts/problem4/upper_bound/odd_cycle_joint_distances.cpp --cycle 9 --threads 4 --full-kernel --all-layers
python3 run.py script scripts/problem4/upper_bound/check_odd_cycle_joint.py --cycle 9 --threads 4 --full-kernel --all-layers
python3 run.py script scripts/problem4/upper_bound/check_odd_cycle_joint.py --cycle 7 --threads 4 --full-kernel --all-layers
python3 run.py script scripts/problem4/upper_bound/check_odd_cycle_joint.py --cycle 5 --threads 4 --full-kernel --all-layers
```

## Verification sources

- [odd_cycle_joint_distances.cpp](../scripts/problem4/upper_bound/odd_cycle_joint_distances.cpp)
- [check_odd_cycle_joint.py](../scripts/problem4/upper_bound/check_odd_cycle_joint.py)
