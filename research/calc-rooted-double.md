---
id: C-ROOTED-DOUBLE
status: computer-assisted
statement: "With a fixed rotation of three or four doubletons and any one additional singular map permuting those parts, all 6096 choices pass the pairwise representative test at twice the maximum single forcing length on the sink. In 16 choices simultaneous collapse of all sink fibres costs more. Three fixed restrictions with four parts pass 83568 lifted paths on pairs over the tested synchronizing extensions. All 20996 transitive permutation and removal tests through four labels empty the marked set."
requires: [D-DELETION-KERNELS, L-PART-IMPLICATIONS, L-PERMUTATION-SWEEP, T-ROOTED-DOUBLE, E-ROOTED-SWEEP]
---

# Pairwise choices and literal sequences of removals

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-PART-IMPLICATIONS](lem-part-implications.md),
[L-PERMUTATION-SWEEP](lem-permutation-sweep.md),
[T-ROOTED-DOUBLE](thm-rooted-double.md) and
[E-ROOTED-SWEEP](ex-rooted-sweep.md)

Run the [Python control](../scripts/direct_attack/check_rooted_double.py)
from the repository root. It uses the [pair and subset controls](../scripts/direct_attack/check_deletion_kernels.py)
and [permutation arithmetic](../scripts/direct_attack/check_permutation_cuts.py).

```text
python run.py script scripts/direct_attack/check_rooted_double.py
```

## Simultaneous versus pairwise

On $m$ doubletons fix the first letter to be a rotation of the
parts preserving both signs. The second letter uses any permutation
of the parts and either output sign at every point. Exclude the
bijections. This leaves $m!(4^m-2^m)$ cases. Each has a one-letter
collapse on a part and a common reachable state.

Enumerate images of the sink $K$ by breadth-first search. Take
$T$ to be the largest, over $x\in K$, of the shortest lengths
leaving $x$ the sole point of its part in the image. Forbid any
pair of representatives that cannot simultaneously be made sole
points of their respective parts within $2T$. This uses the
single-point cost directly in the implication proof, with the
empty suffix. Check every possible choice of representatives.
Each individual value occurs in some choice avoiding all
prohibitions.

| $m$ | cases | proper sink | with prohibitions | forbidden pairs in total | cost to collapse $K$ to $m$ points exceeds $2T$ |
|---:|---:|---:|---:|---:|---:|
| 3 | 336 | 84 | 78 | 222 | 0 |
| 4 | 5760 | 720 | 2792 | 9328 | 16 |

For the adjacent exchanges at $m=8$ the corresponding two
budgets are $2T=18$ and simultaneous cost $36$.

## Weighted path lifts

Use four parts. For doubletons use the same rotation and a
letter folding the first part to its first point, with the
identity or the exchange on the other three parts. Adjoin each
rank-two transformation of the eight states once. There are
$\binom82(2^8-2)=7112$ choices for each restriction. For triples
use the rotation, the simultaneous three-cycle on internal
coordinates, and the map fixing part labels, folding the first
part to its first point and moving the third point to the second
in each other part. Use that last letter as the nonempty suffix
$u$. Adjoin each of the $12\cdot11$ unit maps moving just one
state.

Test synchronization independently by pair search. For every
synchronizing extension, take a feasible section found by the
previous test. For each pair of its points enumerate all images
through length $n-1$ by subset search. Prepend the corresponding
pair-forcing word, recording the actual two **input** labels.
Append a word taking the result into $K$. Include those steps
at the price in the theorem and the original label permutations
at price one. Find shortest paths to equality by relaxation, using
at most six steps on distinct pairs. Expand and apply each path
to both entire input fibres in $K$. Check the cost, output label,
sink membership and decrease inequality at every cheap generator.

| part size | sink size | extensions | synchronizing | paths checked | forcing words changing the label pair | longest expanded path |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 4 | 7112 | 6808 | 40848 | 0 | 11 |
| 2 | 8 | 7112 | 7048 | 42288 | 35240 | 11 |
| 3 | 12 | 132 | 72 | 432 | 360 | 15 |

A change of input pair is counted once per requested pair in
each synchronizing case, before selecting paths. These tests use
a sufficient subset of the allowed steps. They make no optimality
claim for the expanded lengths.

## Removal and the adjacent exchanges

For $2\le m\le4$ exhaust all transitive sets of one or two
permutations, every designated label, and every permutation after
the removal. Use exact dyadic numerators in the sweep proof and
maximize displacement through the directed diameter whenever
averaging. Unroll the averages backwards, choosing a branch of
no larger remaining mass, then apply the chosen factors to the
marked set. The counts at $m=2,3,4$ are $8,252,20736$ with
maximum numbers of factors $3,9,15$ respectively. These are
existence checks. The proof uses displacement per letter for
the uniform estimate.

For the adjacent exchanges with $3\le m\le24$ check the deletion
graph by pair search, strong connectivity of the deletion and
both displayed words by direct application. Through $m=8$ also
check minimality by deletion, the two exact lengths by subset
search and the closed formulas. The final line is
`Adjacent examples through 24 parts passed.`
