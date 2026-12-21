---
id: T-SIXTH-LAYER
status: computer-assisted
statement: "For a strongly connected synchronizing DFA with n≥8, any (n−4)-set with c(S)≥12 forces τ(P₆)=3."
requires: [L-PEELING, T-FOUR-C7, T-THREE-UPPER]
---

# Excluding all nine cores with a three-cover at layer six

[Route](main-four.md) · Uses [L-PEELING](lem-peeling.md), [T-FOUR-C7](thm-four-c7.md), [T-THREE-UPPER](thm-three-upper.md)

**Later result.** The [exact codimension-four theorem](thm-four-exact.md) gives the final bound. The reduction below has its own hypotheses.

<a id="problem4-sixth-layer-three-cover"></a>

**Computational auxiliary proof; 2026-10-12; any finite alphabet.** Suppose the automaton is strongly connected and synchronizing. Let $n\ge8$ and $|S|=n-4$ be given. If $c(S)\ge12$ holds, then

$$
\boxed{\tau(P_6)=3.}                                      \tag{TC6}
$$

Here, $P_h$ refers to a graph in which the maximum number of pairs that can be merged is $h$, and $\tau$ represents the minimum vertex cover number.
It is not required that $S$ be an image of all reachable states, nor is it necessary to have a protected state. This conclusion extends the result, which previously only excluded the sixth layer of $C_7$, to the entire four-point cover branch. It does not lower the upper bound of $(13,9,1)$ to eleven.

## Complete reduction to six or seven key aspects

$S$ is independent within $P_6$, therefore $\tau(P_6)\le4$. If two points are used for coverage, then their complement is a set with size $n-2$ and a compression length of at least seven, which contradicts the upper bound of six for the codimension of Frankl–Pin.
Therefore, it is only necessary to exclude $\tau(P_6)=4$.

Let $G=P_6$, $\mathcal F$ denote all the maximal independent sets $(n-4)$-, and let $W$ be the real linear span formed by their characteristic rows. For $|w|\le5$, $Sw\in\mathcal F$: otherwise, at most six more letters would be required after this prefix to achieve compression, which contradicts the property $c(S)\ge12$. The orbit space $V_i=\operatorname{span}_{\mathbb R}\{\chi_SD_w:|w|\le i\}$ must not stagnate before covering the entire space; stagnation would result in it remaining unchanged for each letter, whereas synchronization and strongly connectedness ensure that all properties $s e_q$ are satisfied.
Therefore, $\dim W\ge\dim V_5\ge6$.

The shortest state path from $S$ to any other state consists of at most four steps. Therefore, these maximum independent sets of depth four already cover $Q$. Fixing the maximum independent set $I$, we have $C=Q\setminus I$ and $|C|=4$.
Every maximum independent set is $(I\setminus N_I(T))\cup T$, where $T\subseteq C$ is independent and $|N_I(T)|=|T|$ as well. Due to the property of coverability, the union of these tight exchange sets is $C$.
[Lemma on Tight Exchange and Equality Holds for Matching](lem-short-span.md#problem4-short-pair-span--2-rank-of-maximum-independent-sets) ensures that $B=N_I(C)$ satisfies $|B|\le4$; if the value is four, there exists a perfect match among $C,B$. If we take one point from each of the four matching pairs for each maximum independent set, the row rank will at most be five, which leads to a contradiction.
Therefore, $|B|\le3$.

$I\setminus B$ is completely isolated; every point in $C$ has neighbors in $I$; otherwise, the original cover is not minimal; moreover, no point in $B$ is isolated. Therefore, the non-isolated core is precisely $C\cup B$, with a size of $r\le7$.
The size of the maximum independent set for each kernel is $r-4>0$; the value of all isolated coordinates is always one, and this value can be recovered by dividing the sum of the kernel coordinates by $r-4$. The row rank of the entire graph is equal to the row rank of the kernels, hence $r\ge6$.

In addition to [short-pair graph boundary](lem-peeling.md#problem4-problem4-short-pair-peeling--2-uniform-short-pair-edge-cap), the kernel also satisfies $\Delta\le4$, and the number of edges is at most nine. Therefore, the complete classification domain is:
$r=6$ or $7$, with no isolated vertices; the independence number is $r-4$, and each vertex belongs to some maximum independent set; the row rank of the maximum independent set is at least six; in addition, there are the aforementioned restrictions on degrees and the number of edges. Here, core connectivity is not assumed in advance.

`problem4_tau4_core.cpp` By performing an exhaustive search over all $2^{15}=32768$ six-point labeled graphs and $2^{21}=2097152$ seven-point labeled graphs, we obtain 540 and 13212 labeled graphs respectively, which correspond to two and seven isomorphic classes. Each isomorphic orbit is also matched one by one with the cores listed in the following table, ensuring that the nine inputs used for distance calculation correspond exactly to the complete classification without any omission. The rank calculation modulo 101 is precise: the number of repeated rows in each row family is at most three, and any relevant submatrices satisfy $|\det|\le3^{7/2}<101$ within the constraints defined by Hadamard. Therefore, it is impossible for a non-zero integer submatrix to vanish modulo 101.
The independent non-isomorphic graphs atlas, after elimination and verification using rational numbers, all fall into the same nine categories.

The numbers in the following table are consistent with the two-letter enumerator, and vertices are numbered starting from zero; $f$ represents the maximum size of an independent set.

| ID | $r$ | core edge set | $f$ |
|---:|---:|---|---:|
| 0 | 6 | 01 04 05 12 15 23 25 34 | 7 |
| 1 | 6 | 01 04 05 12 23 25 34 35 45 | 6 |
| 2 | 7 | 01 04 12 23 34 56 | 10 |
| 3 | 7 | 02 04 05 14 23 36 56 | 8 |
| 4 | 7 | 01 06 12 23 34 45 56 ($C_7$) | 7 |
| 5 | 7 | 01 05 06 12 15 23 34 45 | 6 |
| 6 | 7 | 04 12 15 23 24 36 45 56 | 7 |
| 7 | 7 | 01 04 12 23 25 36 45 56 | 6 |
| 8 | 7 | 01 04 12 15 23 34 35 45 56 | 6 |

## For any single-step letter representation with a complete set of states

Let $J$ be the set of isolates. In the nine graph types, each fixed core pair lies in at most two maximum independent sets, at most one for a six-vertex core. This property was checked on every survivor of the complete graph enumeration and was not used to prune it.
The rank of each actual letter is at least $n-2$, and its check belongs to $P_1\subseteq G$. Therefore, all the inputs of $J$ consist of isolated fibre elements, which are also different from the outputs of kernel fibre elements.

A single letter can at most send one $J$ input into the kernel. Otherwise, two different kernel outputs would appear simultaneously in the images of all depth-four tracks; these images would still lie within $\mathcal F$, and the space they span would have at most two dimensions.
However, $\dim V_4\ge5$ states that the zero space of a letter has at most two dimensions, meaning that the image space must have at least three dimensions, which constitutes a contradiction.

In the absence of such inputs, the letter permutation $J$ is applied while maintaining the tight core. If exactly $j_0\in J$ elements enter the core, the remaining $|J|-1$ isolated inputs occupy distinct isolated outputs; the only remaining isolated output $j_1$ must be supplied by exactly one core fibre, since each safe image contains all $J$ elements.
By labeling the input $j_0$ and the output $j_1$ with the same symbol $j$, the single-step data related to that letter can be represented using the $r+1$ positions. When there is no transition, $j$ remains constant.

The rank represented is at least $r-1$; the collision blocks form a tight core, and the total corank is at most two. It is allowed to have one binary block, two non-overlapping binary blocks, or one ternary block; permutations are also permitted. At depth four, there are already at least five different sets, so at least five $\{j\}\cup T$ elements are sent back to the same family of maximum independent sets.
Enumerate all transition rows that satisfy these conditions, ensuring that each actual letter is covered; it is allowed to retain additional rows as well.
This indicates that it is not a conjugate of the transformation.**It is not possible to treat $j$ composed of different letters as undergoing iterative transformations in the same actual state.**.
Below, only single-step subsets, kernel pair actions, and the actual state quotient graph are used.

## The common constraint of shortest distance and strongly connectedness

Let $d_i$ denote the shortest distance to exit the family from the $i$ -th largest independent set. Synchronization ensures that $1\le d_i\le f$ is satisfied; the shortest exit path guarantees that the number of layers $1,\ldots,\max d_i$ is not insufficient.
From the initial $S$, it does not exit after at least five steps, hence $\max d_i\ge6$.
Let $e_k\in\{1,\ldots,6\}$ represent the actual shortest merging length of the $k$ -th tight core edge.
For different state pairs that do not belong to $G$, the combined length of their corresponding sequences is at least seven.

Given $d,e$, a letter signature must satisfy the following conditions:

1. $d_i\le1+d_{f(i)}$, where the distance at the exit position is zero.
2. If the core edge $k$ collides immediately, then $e_k=1$; if it is mapped to the core edge $l$, then
   $e_k\le1+e_l$.
3. If an input pair that does not belong to $G$ forms the core edge $l$, then $e_l=6$.

At the same time, each $d_i$ must have compatible letters to enable a single-step reduction; each core edge must also have compatible letters to allow immediate merging or to implement $e_k=1+e_l$. Including all compatible letters simultaneously would only expand the available alphabet, so an insufficient supply would rule out that particular distance vector, and there is no need to set an upper limit on the actual size of the alphabet.

Strong connectivity is also required. Combine all the actual $J$ elements into the nodes $j$ of the quotient graph, while retaining each core point.
The one-step representation retains every state arrow involving the core. The only actual arrows it can miss are loops at $j$, which the closure computation restores. For each signature take the union of arrows of all its transition rows, then the union over all compatible signatures. The resulting digraph contains the true state quotient graph. If even this larger graph fails strong connectivity, no actual alphabet is strongly connected. Paths in this quotient graph need not be iterates of a single exact projected transformation.

## complete computation and results

`problem4_core_distances.cpp` First, enumerate the kernel partitions and output the bijections. For the independent `problem4_core_profiles_check.cpp`, list all $(r+1)^{r+1}$ transition rows one by one; there are a total of 119087598 rows for these nine domains. The union of the arrows representing each signature and each state in both cases must be identical for each item.

The main program enumerates all $d$ according to the non-zero distance layers, and prunes only when a compatible supplier is missing for a given layer.
Subsequently, each $e_k=1,\ldots,6$ is exhaustively searched for, and pruning is only possible based on known inequalities or given constraints.
Unassigned distances range over all possible values. No unknown target receives an assumed short distance. For each complete vector a final test checks all distance witnesses and strong connectivity of the quotient graph using the same compatible letter pool. The finite enumeration uses neither solver timeouts nor random search. The constructed positive control passes the full search and the identity-action negative control cannot exit.

| ID | legal single-step walk | number of signatures | exit distance vector | common distance vector | strongly connected survival |
|---:|---:|---:|---:|---:|---:|
| 0 | 2856 | 2676 | 1088 | 72 | 0 |
| 1 | 646 | 568 | 134 | 6 | 0 |
| 2 | 16100 | 9580 | 13720 | 0 | 0 |
| 3 | 6424 | 3874 | 970 | 0 | 0 |
| 4 | 1484 | 896 | 98 | 0 | 0 |
| 5 | 564 | 310 | 42 | 0 | 0 |
| 6 | 3232 | 2096 | 190 | 0 | 0 |
| 7 | 270 | 158 | 18 | 0 | 0 |
| 8 | 584 | 320 | 42 | 0 | 0 |

In this case, the initial position is not fixed, as in the original C7 program; therefore, the number of exit vectors is $98=7\times14$.
Among the 72 and 6 common distance vectors remaining from the two six-point kernels,**All compatible letters maintain the six-point tight core itself.** (The closed-set bitmask 63 ) is in contradiction with $J\ne\varnothing$ and the concept of strongly connectedness.
Exclude all nine categories to complete (TC6).

Re-calculation is only required for:

```sh
python3 run.py tau4 --threads 8
```

The output is calculated on the spot; the program does not save the proof package, logs, or result list.
The optional `problem4_core_distances_check.py` uses an independent letter generator and simultaneous integer Bellman constraints. It checks strong connectivity by requiring an outgoing edge from every nonempty proper cut. This alternative check requires `z3-solver` and is independent of the exhaustive argument. All nine cores were checked. The distance system is unsatisfiable on each seven-vertex core. Both six-vertex cores admit distances but become unsatisfiable after adding all cut conditions. Reverse BFS independently confirmed the distances of the six-vertex positive controls.

**Next-step boundary.** For $(13,9,1)$, now $\tau(P_6)=3$ is determined, and thus $2\le\tau(P_3)\le3$ follows. If $\tau(P_3)=3$ is considered, it is assumed that all the additional vertex cover number hypotheses for the twelve shape classifications are satisfied; however, the historical exclusions listed in the table still need to be proven individually. $\tau(P_3)=2$ also requires further attention.
This theorem does not automatically rule out these two possibilities; the intervals corresponding to the two extreme values remain $[11,12]$.

## Verification sources

- [problem4_tau4_core.cpp](../scripts/problem4/upper_bound/problem4_tau4_core.cpp)
- [problem4_core_distances.cpp](../scripts/problem4/upper_bound/problem4_core_distances.cpp)
- [problem4_core_profiles_check.cpp](../scripts/problem4/upper_bound/problem4_core_profiles_check.cpp)
- [problem4_core_distances_check.py](../scripts/problem4/upper_bound/problem4_core_distances_check.py)
