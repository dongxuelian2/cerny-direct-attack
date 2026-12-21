---
id: T-NINE-STAR
status: computer-assisted
statement: "In strongly connected synchronizing n≥8, an (n−4)-set with c(S)=13 forces τ(P₈)=3, at most eight nonisolates in P₈ and C₃=9."
requires: [T-EIGHTH-LAYER, L-LOW-COVER, L-STAR-EXIT]
---

# Ruling out a common distance in the nine-point equality case

[Route](main-four.md) · Uses [T-EIGHTH-LAYER](thm-eighth-layer.md), [L-LOW-COVER](lem-low-cover.md), [L-STAR-EXIT](lem-star-exit.md)

**Later result.** The [exact codimension-four theorem](thm-four-exact.md) gives the final bound. The reduction below has its own hypotheses.

<a id="problem4-nine-star-core-exclusion"></a>

**Computational auxiliary conclusion.** When strongly connected synchronizing automaton n≥8, |S|=n−4, c(S)=13,

$$
 \boxed{\tau(P_8)=3,\qquad N(P_8)\le8,\qquad C_3=9.}\tag{LCS6}
$$

Only (LCS5) needs to be excluded. The two private leaves can be exchanged with each other; the two ends of the path can also be interchanged.
Therefore, there are exactly three domains to be checked: the first domain has a path as its center and the selected i,j elements are adjacent; the second domain also has a path as its center, but the i,j elements are not adjacent; the third domain consists of a triangle. For each of these domains, D is fixed as the four elements of (LCS5), and the rank of this set is four.
Any actual letter can map the entire D onto ℱ, and the corank of this mapping is at most two.

**Single-step representation for any number of isolated vertices.** Isolated vertex inputs do not collide with each other, nor do they collide with the kernel inputs, because their verification falls within P₁⊆P₈. Suppose k isolated vertex inputs enter the nine-point kernel; their outputs are all contained within the kernel part of each D image. Therefore, k≤6. It is impossible for any isolated vertex output to be missing from the entire image of Q; otherwise, all images of D would have to be the same R\{z}, meaning the rank of their image row families would be one. However, the corank can at most decrease by two, which would reduce a rank of four to at least two. Hence, each isolated vertex output is guaranteed to be present.

After removing all the remaining isolated vertex inputs and their corresponding isolated vertex outputs, nine core inputs, k auxiliary inputs, and nine plus k outputs are left. The auxiliary inputs inject into the cores in a one-to-one manner; precisely k core blocks are responsible for generating all the auxiliary outputs. These core blocks form a clique of size G, with a total corank of ≤2. Both the auxiliary labels for inputs and outputs can be normalized accordingly.
Each source row of D contains all auxiliary inputs; the target family allowed consists of either nine core rows with five elements each plus all auxiliary outputs, or all six leaf nodes plus all auxiliary outputs except for one. This covers all one-step images of ℱ; in the case of k=0, the latter option is not applicable. If an output does not belong to D, it is simply classified as EXIT.
Do not iterate over these anonymous representatives, and do not regard EXIT as some reusable isolated vertex.

`star_nine_domain.cpp` Completely traverse the kernel of the clusters k=0, … ,6 and output the assignments. Check the actual image of each source row one by one. The independent generator first selects all four permitted target rows, and then matches the kernel blocks and outputs according to the four-member columns; repeated target rows, columns with zero members, and unused kernel outputs are allowed.
The complete sets of signatures obtained by the two methods, as well as the core output arrows corresponding to each signature, are identical in every detail.
The single-step image of signature record D, the kernel edge image, and the eight conditions that must be satisfied when non-edge elements are mapped to kernel edges.

| central graph and the two selected centers | regular one-step mapping number | different signatures | Four-row exit distance candidate | common distance vector |
|---|---:|---:|---:|---:|
| adjacent paths | 201978 | 3566 | 12 | 0 |
| Paths that are not adjacent | 205908 | 4650 | 12 | 0 |
| triangle | 205908 | 4650 | 12 | 0 |

The joint test uses permutations of exit distances 1,2,3,4 on D and core edge distances 1,…,8, with every pair layer nonempty. Letters must obey both sets of one-step inequalities, and the same compatible letter pool must supply a shortest descent step for every pair and every member of D. Both pair-distance checks give zero survivors. Filtering all 24 permutations by the one-letter inequalities produces the 12 row candidates. The complete run on all three domains and comparison of the two letter generators took 0.645 seconds.
The exclusion process is completed before the core closed set filtering is performed; therefore, it is not required that the original n be strictly greater than nine.

Thus, the branch at step 9 cannot implement the thirteen-step process; by combining (G13a) and (LCS2), (LCS6) is obtained.
This still does not rule out graphs with a vertex cover number of three or support for at most eight points, nor does it prove the new global twelve-step boundary.
At present, only an upper bound of thirteen is known; it is [subsequent complete domain check](thm-four-twelve.md#problem4-four-global-twelve) that reduced this value to twelve.

```sh
python3 run.py script scripts/problem4/star_nine_domain.cpp 4 --control
```

## Verification sources

- [star_nine_domain.cpp](../scripts/problem4/star_nine_domain.cpp)
