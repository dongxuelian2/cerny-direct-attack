---
id: T-STRUGACZ-STRIP
status: computer-assisted
statement: "For every r≥1, binary strongly connected synchronizing automata satisfy F_bin(r+18,r+12,r)=F_bin°(r+18,r+12,r)=17, including arbitrary initial sets."
requires: [T-PAIR-FLAGS, T-TWO-BLOCK]
---

# Alex Strugacz's calculation and the full binary strip at defect six

[Route](main-arrivals.md) · Uses [T-PAIR-FLAGS](thm-pair-flags.md), [T-TWO-BLOCK](thm-two-block.md)

<a id="problem4-strugacz-strip"></a>

**Computer-assisted corollary.** For every $r\ge1$,
$$
 F_{\rm bin}(r+18,r+12,r)=F_{\rm bin}^{\circ}(r+18,r+12,r)=17.
                                                               \tag{FA6}
$$
Together with the earlier lower construction and the $q$ bound
this covers the binary case $m=6,\ q\le18$.

Credit for the upper computation at $(19,13,1)$ belongs to Alex
Strugacz, *A sharp 17-letter bound for binary avoid-or-compress words
on 19 states*, research note and reproduction files supplied
12 December 2026. The lower construction is Wang and Dong's
[two-block family](thm-two-block.md#problem4-two-block-proof). The repository already
contains [equality flags over arbitrary fields](lem-integral-flag.md#problem4-integral-equality-flag)
and the [binary-field prefix basis](lem-binary-field.md#problem4-binary-field-flag--necessary-flags).
Strugacz enumerates **both images of each new basis row** using
disjoint source patterns packed into target capacities, records
counts within membership cells, enumerates joint overlaps in each
cell, and propagates the entire dependent family by binary elimination.
His second generator partitions target demands first. It shares
the overlap, rank, family and connectivity tests with the first.

For clarity, the finite statement used here excludes two maps on
19 points with strong connectivity and a 13-set whose images through
depth 17 all have size 13, have a common point, and have binary linear
rank $i+1$ through each depth $0\le i\le17$. These are exactly the
hypotheses needed for the induction in Sections 4–6 of the note.
The source assignments realize the old images because each of the
13 slots per old index has to be used. Swapping future assignments
at two targets with equal residual capacities within a cell preserves
the cell totals. Reordering identical sources restores increasing
target order. For the two simultaneous new rows, each cell splits
into four classes determined by its size, the two counts and the
overlap. The same within-cell permutation therefore realizes both
rows and fixes all old data. At each step all previous basis
images lie in the old span. A one-dimensional increase over
$\mathbb F_2$ leaves just one nonzero coset. Testing every propagated
row is essential because an XOR image of weight below 13 detects
a collision even on a dependent row.

Suppose a binary delay of 18 exists. Apply
[PC1–PC2](thm-twelve-strip.md#problem4-protected-collapse-strip) with $q=18$ and
$s-r=12$. Each letter has at most one exit from $A$. Indeed
the depth-16 exterior rows have rank 17 in 18 coordinates by
the equality flag, and the one-count equation of each external
entrance gives a vector $12\chi_B-\mathbf1$ in their one-dimensional
annihilator. Two disjoint nonempty entrances would give independent
vectors. Collapse $A$ to one point with **one map per original
letter**. Strong connectivity and safety transfer. Over $\mathbb F_2$
deleting the repeated protected coordinates is injective on the
safe row span (keep one coordinate). By the affine plateau proof
the original ranks are $i+1$, even when $s$ is even, so the collapsed
ranks are exactly those required. Strugacz's exclusion now applies
directly, regardless of synchronization after collapse. The matching
reachable example uses $t=5,\ p=r+7$.

For reproduction run `python verify.py` with `CXX=clang++` inside
the supplied `avoid-compress` directory. Both generators reproduced
the depth counts
$$
1,12,925,26439,115171,210885,546759,3884849,1078051,
429061,275034,158072,27746,567,452,505,567,0.
$$
Of 1944 final pairs, 567 lost the common point immediately, 405
failed rank, and 972 failed full propagation. The 17-state positive
control retained 378 histories at depth 15. Both witness checks
and all three transcript comparisons passed.

## Implementation checks

The [reference evaluator](../scripts/problem4/arrival_formula.py) builds
the maximal alphabet by testing (FA3) as each input is assigned.
It extends a binary basis in batches, reserving one dimension per
remaining step. With the first marked coordinate one, linear
membership plus that coordinate test is affine membership.
The [controls](../scripts/problem4/check_arrival_formula.py) check
the partial matching rule on all hit and occupied patterns for
$0\le j\le4$, $2\le u\le7$ and admissible missing counts
(9131 cases), plus 105 two-trajectory demands. They check 16 size
changes on explicit constructions at defects one through seven,
including changes to 17 and 21 states at defect six. The examples
use ordinary permutations to implement reservoir reorderings.
Forward pair search, independent backward short-pair layers, exact
minimum covers, path lifting and the protected path are checked.
For $q=16,17,18$ and $1\le r\le6$ the two-block controls compare
the full protected families with their projections through the
last safe depth. All 18 cases preserve binary rank, with exact
one-dimensional increments required for $q=16,17$.
The tests also cover 51 incompressible cases on three points, the
general tail at defect one, 12 small threshold witnesses and two
negative controls. For $(n,s,r,L)=(5,3,1,3)$ the table ordering
retains 666 of 2187 tables and covers all 648 orbits. The symmetric
and labeled threshold tests agree on 159 inputs through four states.
See [execution instructions](../docs/RUNNING.md#first-appearances).
The numerical values of $C(21,6)$ and $C^\circ(17,6)$ remain open.

**Historical files.** `verify.py` is mentioned in the original record and absent from this checkout. Treat those references as provenance.
