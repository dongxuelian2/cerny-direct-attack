---
id: C-MINIMAL-ALPHABETS
status: computer-assisted
statement: "Over all sets of transformations on n labelled states, M(2),M(3),M(4),M(5) are 1,3,4,5 respectively. The numbers of inclusion-minimal synchronizing alphabets of those maximum sizes are 2,12,492,60980."
requires: [D-DELETION-KERNELS, L-DELETION-GRAPHS, T-DELETION-FOREST]
---

# Exhaustion through five states

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-DELETION-GRAPHS](lem-deletion-graphs.md) and
[T-DELETION-FOREST](thm-deletion-forest.md)

## Complete count

States are labelled. An alphabet is an unordered set of distinct maps
$Q\to Q$. Connectivity, rank and the presence of permutations are
unrestricted. From the repository root, with C++17 and assertions
enabled, run the [counter](../scripts/direct_attack/count_minimal_alphabets.cpp).

~~~sh
python run.py script scripts/direct_attack/count_minimal_alphabets.cpp 6
~~~

The argument is the worker count. The output gives these counts by
alphabet size $k$. Subsequent columns are zero.

| $n$ | classes of a marked map | $k=1$ | $k=2$ | $k=3$ | $k=4$ | $k=5$ |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 3 | 2 | 0 | 0 | 0 | 0 |
| 3 | 7 | 9 | 72 | 12 | 0 | 0 |
| 4 | 19 | 64 | 11424 | 21024 | 492 | 0 |
| 5 | 47 | 625 | 2273880 | 34076880 | 10369925 | 60980 |

## Why the recursion is exhaustive

For each of the $n^n$ transformations $a$ store the set $F_a$ of
nonempty simple graphs on $Q$ whose edges it preserves. Each graph
is a nonzero bit mask on the $\binom n2$ pairs. For a prefix $A$ put

$$
 F(A)=\bigcap_{a\in A} F_a,\qquad
 W_x(A)= F(A\setminus\{x\})\setminus F_x \quad(x\in A).
$$

The empty intersection is the set of all nonempty graphs.
$A$ synchronizes exactly when $F(A)$ is empty. Indeed any preserved
edge set prevents a reset, and a nonsynchronizing alphabet preserves
its nonempty kernel graph. At a synchronizing leaf every deletion
must have a witness in its $W_x$. Conversely these witnesses prove
minimality.

Appending $a$ intersects the old $F$ and every old $W_x$ with $F_a$,
and initializes $W_a$ to $F(A)\setminus F_a$. An empty witness set
remains empty in all extensions, so that branch can be pruned. The
candidate filter also discards later maps disjoint from the newest
witness set. A synchronizing leaf ends the branch. The distinct
witness edges bound the depth by $\binom n2$, even when a deletion
graph has several minimum kernels.

Mark one letter and partition these choices by conjugacy under all
state permutations. The workers process disjoint classes. For one
representative, try all other letters in increasing base-$n$ code
order, including those below the marked map. This counts each completion
of that representative once. Relabelling is a bijection to completions
of any conjugate. Multiply by the number of distinct conjugates and
divide the sum for size $k$ by $k$ to forget the mark. The code checks
class coverage, arithmetic bounds and divisibility.

## Direct controls

Run the independent [Python checks](../scripts/direct_attack/check_deletion_kernels.py)
with assertions enabled. They use the repository's forward subset BFS
and compute the transformation monoid, reverse pair distances and
strong components directly.

~~~sh
python run.py script scripts/direct_attack/check_deletion_kernels.py
~~~

| $n$ | sizes enumerated | sets tested | minimal counts in order |
|---:|---|---:|---|
| 2 | 1, 2 | 10 | 2, 0 |
| 3 | 1, 2, 3 | 3303 | 9, 72, 12 |
| 4 | 1, 2 | 32896 | 64, 11424 |

For every listed alphabet the checks compare minimum kernels with pair
mergers and test the [nested span and equal intersection](lem-rooted-cliques.md)
for every proper rooted subalphabet. On synchronizing cases they test
the point stabilizer and two-partition bounds. Minimal cases exercise
the missing-letter dimensions, witness distances and multipartite
refinements. The lift and its cross-layer graph formula run on all
listed minimal cases through three states.

For each listed minimal case and the four-state matching example the
control also tests all relative multiplicity thresholds realized in
the point incidence graph and in the incidence graph of each two
distinct deletions. For each clique size $2\le k\le n$ it computes
$t_k$ directly from subsets and checks the witnesses at every level.
The intersections use all subalphabets with finite mergers bounded by
$h\in\{0,1,n-1\}$. It tests the spanning implication under strong
connectivity and both escape estimates with $L=1$, $d=0,1,2$ and
$s=1,\dots,n$, including the entire clique containment in each test.

Additional controls use the four-state $2K_2$ example, a nonrooted
failure of divisibility, the rank-two chain, transposition star and
Černý automaton for $3\le n\le9$, the block examples at
$(k,b)=(3,8),(5,9),(7,10)$ and translations at
$(k,p)=(2,7),(5,7),(8,7),(6,11)$. On the
[directed family](ex-deletion-directed.md) at $(k,b)=(24,6),(33,8)$
the control checks all full pair distances, strong connectivity,
two fixed points per deletion, letter defects and the topological
order at each unmarked anchor. Reverse searches at every anchor
check the fixed-endpoint merger bound in at least one direction for
every cross-block pair. The last line reports that all eight groups
of controls passed. These finite comparisons accompany
the proofs on the [topic map](main-deletion.md).
