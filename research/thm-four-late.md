---
id: T-FOUR-LATE
status: computer-assisted
statement: "In a strongly connected synchronizing DFA with n≥8, h≥6 and τ(P_h)≥4, every (n−4)-set compresses within h+5."
requires: [T-SIXTH-LAYER]
---

# Strengthening the late four-cover bound at codimension four

[Route](main-four.md) · Uses [T-SIXTH-LAYER](thm-sixth-layer.md)

**Later result.** The [exact codimension-four theorem](thm-four-exact.md) gives the final bound. The reduction below has its own hypotheses.

<a id="problem4-four-cover-late-layers"></a>

**Computational auxiliary proof; n≥8, strongly connected synchronization, any finite alphabet.** If |S|=n−4, h≥6 and τ(P_h)≥4, then

$$
 \boxed{c(S)\le h+5.}\tag{TC-h}
$$

This will result in a uniform shortening of the general bound h+6 by one step in all these layers. Equivalently, for
L∈{12,13,14,15},

$$
 c(S)\ge L\quad\Longrightarrow\quad\tau(P_{L-6})=3.
$$

The lower bound three in the above formula comes from Frankl–Pin with codimension two. The upper bound six: If h≥6 and τ(P_h)≤2, then there exists an independent set in graph (n−2)- that does not compress for at least seven steps, which is a contradiction. Here, the initial image or protected state conditions of Problem 4 are not altered, nor is it claimed that the exact extreme values of some new parameter can be determined based on this.

**Why is it still a complete nine-tight core domain?** When h≥10, the general compression upper bound of fifteen for codimension four no longer exceeds h+5. It is sufficient to consider only h=6,7,8,9; assume for the contrary that c(S)≥h+6 holds.
When τ(P_h)>4 is not independent of S, compression can be performed directly in step h; therefore, only τ(P_h)=4 is required.
All images through depth five are maximum independent (n−4)-sets. Their orbit rows have rank at least six. Strong connectivity makes the images through depth four cover all states. The tight exchange and matching equality argument therefore still gives a nonisolated core on exactly six or seven vertices, independence number equal to its order minus four, rank at least six for its maximum independent set rows, and coverage of every core vertex by some maximum independent set.

From S to each state, at most four steps are required, hence the maximum degree remains at most four. Taking L0=h+6, according to the short-pair edge number theorem, we also have b=15+h−L0=9, as well as h≤L0−4−1 and 9≤3·4−2; therefore, the total number of edges still remains at most nine.
These are precisely all the conditions used in the classification of complete graphs in the previous section. Therefore, only the nine tight cores from the same table are considered, and not just a subset of the possible cores in the later layer.

Because of c(S)≥h+6≥12, each letter still has a rank of at least n−2; the pairs of interior points in the kernel belong to at most two maximum independent sets. Therefore, at most one isolated vertex enters the kernel. The process of independently inputting / and obtaining the single-step representation of the isolated vertex label, as well as generating the domain of all letters and the state arrows, is exactly the same as in the previous section. n≥8 ensures that there are indeed isolated vertices outside the six- or seven-point kernel, so the subsequent closed sets of the kernel are indeed non-empty proper closed sets.

**Complete common distance check for subsequent layers.** The subset distance still satisfies max d_i≥6; the core edge distances are changed to e_j∈{1, … ,h}. If a non-core edge input does not correspond to the core edge j, then e_j=h is obtained by merging edges with a distance of at least h+1. All other single-step inequalities, as well as the checks for distance reduction and strongly connectedness, remain unchanged.
The `--pair-cap h` in the program should simultaneously replace these two h, as well as the supply upper limits for which no distance has been assigned;
There is no case where only the upper bound of the loop is modified while the original mandatory value at the sixth layer remains unchanged.

| h | Common distance vector of core 0 | Common distance vector of core 1 | the remaining seven tight cores | strongly connected candidate |
|---:|---:|---:|---:|---:|
| 6 | 72 | 6 | both are zero | all zero |
| 7 | 20 | 12 | both are zero | all zero |
| 8 | 4 | 4 | both are zero | all zero |
| 9 | 0 | 2 | both are zero | all zero |

The letter arrows in all non-zero common distance pools also maintain the entire six-point tight core, and the closed-set mask remains 63.
Therefore, they violate the property of strongly connectedness, and these non-zero numbers cannot be considered as evidence of actual automata.
The seventh to ninth layers are completely calculated by assigning edge distances in both ascending and descending orders. All subset vectors, common distance vectors, and strongly connected candidate numbers are identical for each case; no letter pool is shared across different cores or layers.

In this process, all the labeled graphs at points six and seven were re-examined starting from the source code, resulting in the original 540 and 13212 qualified graphs as well as nine isomorphism classes. The signatures generated by the independent row-by-row transition generator and the kernel partitioning generator, along with the state-transition arrows, were once again verified to be completely consistent. By default, the 72, 6 results and the zero-strongly connected outcome for h=6 were also successfully reproduced.
Changing the order of edge distance assignments is a form of cross-control in the search algorithm; it is not intended to serve as another proof for classifying graphs.
Old checks that relied on the optional SMT solver were not rerun here; the conclusion was drawn based on an exhaustive search over integers that had already been completed.

By completely excluding h and taking the analytic upper bound of h≥10, (TC-h) can be obtained.

```sh
python3 run.py tau4 --threads 4 --pair-cap 7
python3 run.py script scripts/problem4/upper_bound/problem4_core_distances.cpp --threads 4 --pair-cap 8 --pair-order forward
python3 run.py script scripts/problem4/upper_bound/problem4_core_distances.cpp --threads 4 --pair-cap 8 --pair-order reverse
```

Replace 8 in the last two commands by 7 or 9 to replay those layers. Omitting `--pair-cap` still selects layer six, and `--pair-order` defaults to `forward`. The layer bound on the short-pair graph alone does not complete the joint exclusion involving protected sets and orbits.

## Verification sources

- [problem4_core_distances.cpp](../scripts/problem4/upper_bound/problem4_core_distances.cpp)
