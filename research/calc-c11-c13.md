---
id: C-C11-C13
status: computer-assisted
statement: "For k=3,…,6 the finite odd-cycle checks establish the h+k+2 bound independently of the all-length proof."
requires: [L-EXIT-RIGIDITY, L-CYCLE-COLUMNS]
---

# Finite controls on C₁₁ and C₁₃

[Route](main-odd-cycles.md) · Uses [L-EXIT-RIGIDITY](lem-exit-rigidity.md), [L-CYCLE-COLUMNS](lem-cycle-columns.md)

<a id="problem4-c11-c13-uniform-cycle-bound"></a>

**Computational auxiliary proof; for any finite alphabet and any number of isolated vertices.** In a synchronizing automaton, if P_h=C_(2k+1) is augmented by an isolated vertex and then k∈{3,4,5,6} is applied, then any set S of size n−k−1 will satisfy the condition.

$$
 \boxed{c(S)\le h+k+2.}\tag{OC5}
$$

k=3,4 has been completed by (OC4); here k=5,6 is added, namely h+7 of C11 and h+8 of C13.
There are no additional assumptions regarding letter rank, strongly connectedness, or initial image reachability.

Assume for the contrary that c(S)≥h+k+3 holds; then the aforementioned reduction procedure will yield all letters that retain at least k+2 members of type F.
The strict growth of the short-pair graph forces 1≤h≤2k+1. For each h, using the same complete letter signature domain, the subset exit distance and the cycle edge merging distance are calculated separately, taking into account all the inequalities of (OC4) as well as the common supply requirements. The subset distance pool is independent of h, and it is possible to construct the structure once and then check it against h subsequently; each subset distance vector retains its own compatible letter pool, and letters are not shared across different vectors.

| cycle | all signatures | Subset distance candidate | candidate that satisfies (OC-D) | complete h domain | joint candidate |
|---|---:|---:|---:|---|---:|
| C11 | 16478 | 58 | 16 | 1,…,11 | each layer being zero |
| C13 | 52078 | 124 | 14 | 1,…,13 | each layer being zero |

All the subset relaxation pools that do not satisfy (OC-D) contain only permutations; this necessary condition has not been incorrectly applied to all candidate subset relaxations. They are also rejected due to the common merging distance criterion.

The complete forward search uses neither of the two additional pruning tests below. At the largest layers h=11 for C11 and h=13 for C13, it visits 9,824,081 and 850,723,517 edge-distance nodes respectively, with no survivors in either complete run.
The entire thirteen-layer execution of C13 was successfully completed in 388.633 seconds; zero values that would result in more stringent checks were not used as evidence of the completion of this execution.

Perform reverse checks, first calculating the subset distance from top to bottom, and then the merging distance from the end to the beginning. Additionally, two other necessary conditions that have been proven separately can be utilized:

* In the graph where edges of circles in the current compatible letter pool act, each edge must allow one to reach a certain immediate merging position along that edge. Otherwise, no smaller actual alphabet would be able to ensure a finite distance between edges of circles.
  `--pair-closure` This condition is checked using the reverse reachable closure, without iterating through auxiliary state transformations.
* P_h is a true non-complete graph; therefore, its actual edge distances must include each layer from 1, to ,h.
  `--pair-levels` prunes only when the unassigned edges are too few to fill all missing layers. At h=N this requires distinct distances for every edge. It follows from the absence of short-pair plateaus without guessing the order of the distances.

The reverse addition closure check for C11 still yields the same set of 58 subset candidates. For h=11, 6130831 edge-distance nodes are visited and their values are set to zero. The reverse addition closure and layer count checks for C13 also result in the same 124 candidates. For h=13, 9883465 edge-distance nodes are visited and their values are reset to zero, and all thirteen layers are successfully processed.
Both order checks of cycle edges allow the use of common alphabets of any size.

Python independently recomputes all subset images, kernel pairs, core edge images, exterior preimage flags and contiguity of missing outputs from one actual transition representative per signature. It checks 16,478 and 52,078 signatures respectively. This validates each representative. Completeness follows from the column-generation proof above. The representative test is not a second enumeration of all transformations. The nonzero C5 joint candidates and the actual Černý counterexample still pass with the additional closure, distance-layer and reverse checks.

The value (OC5) is obtained from all zero values of h. In the language of m=k+1, the P_h=C_(2m−1) branches of m=4,5,6,7 uniformly satisfy c(S)≤h+m+1; in particular, for the target c(S)≥3m, such a shape cannot appear in h≤2m−2. This does not rule out other figures at the same layer, nor does it determine the complete extreme values for codimension six, seven, or in general for Problem 4.

**A unified conclusion will be drawn subsequently.** For all (OC5) of k≥3, the task is now completed by [A unified strengthened bound for short-pair graphs of odd cycles](thm-all-odd-cycles.md#problem4-odd-cycle-all-lengths-bound):
All k≥3 have already been proven analytically; the original finite checks are retained as independent corroborative evidence.
The counterexample of k=2 shows that it is not possible to unconditionally cover all odd cycles.

```sh
python3 run.py script scripts/problem4/upper_bound/odd_cycle_joint_distances.cpp --cycle 11 --threads 4 --full-kernel --columns --canonical-isolates --all-layers
python3 run.py script scripts/problem4/upper_bound/odd_cycle_joint_distances.cpp --cycle 13 --threads 4 --full-kernel --columns --canonical-isolates --all-layers --reverse-search --pair-closure --pair-levels
python3 run.py script scripts/problem4/upper_bound/check_odd_cycle_joint.py --cycle 11 --threads 4 --full-kernel --signatures-only
python3 run.py script scripts/problem4/upper_bound/check_odd_cycle_joint.py --cycle 13 --threads 4 --full-kernel --signatures-only
```

By removing the last three options from the C++ command, it is possible to recalculate the complete comparison results in positive order without any additional pruning.
`--signatures-only` Only verifies the signature representative by name, without performing an exhaustive search for distances or performing all transfers.

## Verification sources

- [odd_cycle_joint_distances.cpp](../scripts/problem4/upper_bound/odd_cycle_joint_distances.cpp)
- [check_odd_cycle_joint.py](../scripts/problem4/upper_bound/check_odd_cycle_joint.py)
