---
id: C-PART-COVERAGE
status: computer-assisted
statement: "On four labelled states with two prescribed doubletons the two-letter restrictions of L-FIBRE-GAPS with sink K and their synchronizing one-map extensions give 354 restrictions and 75680 extensions. Both row comparisons hold for 27408 choices of restriction, distinct distance array and list rule. For the nine (m,k) in {4}×{3,4,5,6} ∪ {5}×{3,4} ∪ {6,7,8}×{3}, subset search agrees with both exact lengths of E-PART-LAYERS."
requires: [L-FIBRE-GAPS, E-PART-LAYERS]
---

# Checks on the two distance comparisons

[Map](main-deletion.md) · Uses [L-FIBRE-GAPS](lem-fibre-gaps.md)
and [E-PART-LAYERS](ex-part-layers.md)

Run the [program](../scripts/direct_attack/check_part_coverage.py)
from the repository root.

```text
python run.py script scripts/direct_attack/check_part_coverage.py
```

## Four states

Take the labelled partition $01\mid23$. Of $4^4$ maps, 32
permute its two parts. Try all $\binom{32}2$ unordered pairs
as $B$. Retain a nonempty common reachable set $K$ meeting
both labels and require a word forcing every combination
$(i,y)$ of input fibre and destination in $K$. Enumerate the
transformation monoid by breadth first search, keeping one
shortest word per map. A shortest representative has at most
$4^4-1$ letters by deleting repeated transformations. Every
retained restriction has transitive label action since it
is rooted and both labels occur.

Try all 256 maps as the extra letter. Count each synchronizing
choice, using reverse search on pairs to check synchronization
and compute $\mu$. For each $B$ retain every distinct $\mu$
once, since the row tests depend on the extension only through
that array. For each $(i,y)$ take the first forcing word in
the breadth first order. Test this one-word list and a two-word
list with a second word maximizing new coverage, breaking ties
in the same order and allowing repetition. No optimality over
all pairs of words is asserted.

The program computes $U,H,S,E$ directly. It checks both
row inequalities with the actual lengths, then each bound
on the column sums and aggregated exceptional counts. At each
positive attained gap $a$ it tests even the closed inequality
with gaps at least $a$, using rational arithmetic. The
proof works with this version by the same nonnegative sums.
The counts include individual row inequalities even if the
final upper bound exceeds the number of pairs.

## Rotating layers

Construct the nine instances in the statement. Verify the
single-fibre words for every source and destination, the
letter ranks, connectivity, the failure of every deletion
and the row inequalities. Evaluate the two proposed words
literally. Run independent breadth first searches on subsets
for the least length attaining rank $m$ in the deletion
and the least reset length in the full alphabet.

At $(m,k)=(4,3)$ also keep all transformations reached in
length at most five, just below $\binom42$. For each
nonidentity $w$ check that its full output fibres form a
nonempty proper subset of its image and the kernel classes
represented by intact fibres form a nonempty proper subset
of its classes. For every transformation $v$ in the same
finite list test preservation of these two sets whenever
$v$ permutes the corresponding image or induces a permutation
on the classes. The proof for unbounded $|v|$ is analytic.

## Expected output

```text
small [('arrays', 27408), ('extensions', 75680), ('improved', 8224), ('listed', 266664), ('positive', 137584), ('proper sink', 164), ('restrictions', 354), ('thresholds', 30672), ('unequal', 11864)]
layers 4 3 7 14
layers 4 4 7 14
layers 4 5 7 14
layers 4 6 7 14
layers 5 3 11 21
layers 5 4 11 21
layers 6 3 16 29
layers 7 3 22 38
layers 8 3 29 48
layer totals [('arrays', 9), ('improved', 0), ('listed', 910), ('positive', 2114), ('thresholds', 47), ('unequal', 9)]
invariants 363 4311 8868
```

Here `listed` counts word entries including repeats, `positive`
counts ordered pairs with positive gap, `unequal` counts tests
with nonconstant row sums of $H$, and `improved` counts
two-word tests with smaller mean uncovered set. The columns
after `layers` are $m,k$, the deletion length and the reset
threshold. The final line counts transformations, successful
image permutation tests and successful kernel permutation
tests. These controls are independent of the
[subcubic proof](thm-part-coverage.md).
