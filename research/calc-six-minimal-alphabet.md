---
id: C-SIX-MINIMAL-ALPHABET
status: computer-assisted
statement: "Among all inclusion-minimal synchronizing alphabets of transformations on six labelled states the maximum alphabet size is six, attained by exactly 293546700 unordered sets of maps. There is no restriction on ranks, connectivity or permutation letters."
requires: [D-DELETION-KERNELS, L-DELETION-GRAPHS, L-DELETION-GRAPH-SPAN]
---

# Six states

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-DELETION-GRAPHS](lem-deletion-graphs.md) and
[L-DELETION-GRAPH-SPAN](lem-deletion-graph-span.md)

We count all sets of sizes six through fifteen together.
The graph span at the empty alphabet excludes larger sizes.
The search starts with all $6^6$ transformations. In particular it
requires no reduction to strong connectivity or special ranks.

## Reproduction and controls

Use the [C++17 search](../scripts/direct_attack/count_extremal_alphabets.cpp)
with assertions enabled. Run from the repository root.

~~~sh
python run.py script scripts/direct_attack/count_extremal_alphabets.cpp 6
python run.py script scripts/direct_attack/count_extremal_alphabets.cpp 6 reverse
~~~

The number is the worker count. The second run reverses the graph
scan and the map order within ties of equal family size. Both runs
give the same answer. The control counts at orders four and five
agree with the separate [full counter](calc-minimal-alphabets.md).

| states | all maps | minimum size sought | eligible marked classes | at minimum size | larger |
|---:|---:|---:|---:|---:|---:|
| 4 | 256 | 4 | 10 | 492 | 0 |
| 5 | 3125 | 5 | 31 | 60980 | 0 |
| 6 | 46656 | 6 | 99 | 293546700 | 0 |

For auditing the two traversals, the output also gives the number of
visited nodes by prefix size before restoring conjugacy weights.
At order six the following are all the nonzero counts.

| size | default | reverse |
|---:|---:|---:|
| 2 | 135164 | 135164 |
| 3 | 4881138 | 4815075 |
| 4 | 25313149 | 24969123 |
| 5 | 78330069 | 79327705 |
| 6 | 4696769 | 4469813 |
| 7 | 22700 | 22965 |
| 8 | 287 | 274 |

A size-seven node is a partial alphabet passing the tests so far.
The answer counts synchronizing leaves only. The two runs test
branch order sensitivity in one algorithm.

## Reduction to finite graph families

Write $F_b$ for the set of nonempty graphs preserved by a map $b$.
For every graph $g$ compute the inverse image of its edges under
$b$ by union of the inverse images of the individual edges. A
collapsed pair contributes to none of these inverse images. The
test is $g\subseteq b^{-1}g$. Direct tests on every graph for a
representative of each map conjugacy class check this recurrence.

Let $g_0$ be the minimum size sought. For a prefix $A$ of size $k$
maintain the families

$$
 F(A)=\bigcap_{a\in A}F_a,\qquad
 W_i(A)=F(A\setminus\{i\})\setminus F_i\quad (i\in A).
$$

The first consists of graphs preserved by every chosen map. It is
empty exactly at synchronization by the kernel graph criterion.
The second lists possible certificates for indispensability of $i$.
A synchronizing set is minimal exactly when each list is nonempty.
Adding a map $b$ intersects every old list with $F_b$ and starts
its own list with $F(A)\setminus F_b$. A lost certificate can never
return. Every positive leaf is checked independently by pair closure
on the leaf and each of its deletions.

The dimension of the binary span of $F(A)$ must be at least $g_0-k$
by the graph span lemma, since the actual deletion graphs of future
letters are independent. Test this by elimination on the edge masks.
The test is vacuous for $k\ge g_0$. It applies also to each individual
map and every combination of the mark with a second map.

## Choosing the next letter

In a nonsynchronizing node consider all remaining candidate maps.
A map is viable only if it keeps an old witness for every chosen map,
has a witness of its own, and leaves enough dimension after insertion.
Every member of a successful extension passes these tests on its own.
If fewer than $g_0-k$ maps survive, the node is finished.

Choose a graph in $F(A)$. Every synchronizing extension must contain
a viable map failing to preserve that graph. The program prefers a
graph with few such maps, stopping the scan at a forced choice.
If none can break a tested graph, no extension works. Put the possible
breakers first in the candidate order. Branch on the **first** of
them in the eventual extension. Discard just it and the earlier
breakers from the next candidate pool. This partitions all possible
completions, regardless of how the target graph or ordering changes
at the next node. A synchronizing node is terminal by minimality.

## Marking and exact accounting

Every synchronizing alphabet on these orders has a singular map.
Mark a singular letter minimizing $|F_a|$ among its singular letters.
For a fixed mark try any other permutation and any other singular
map of at least that family size, subject to the necessary tests.
Branch on the first additional letter in this initial order before
using the graph rule.

State conjugation preserves these conditions and gives a bijection
on completions. Partition the marked searches by conjugacy class,
run one representative per class and multiply by the number of
distinct conjugates. For each size, also group the positive leaves
by their number $j$ of tied singular minima. Each unmarked alphabet
appears exactly $j$ times in this weighted sum. Divide by $j$ before
summing over ties. The workers handle disjoint marked classes.
The program checks coverage, divisibility and the arithmetic bounds
on the weighted totals.
