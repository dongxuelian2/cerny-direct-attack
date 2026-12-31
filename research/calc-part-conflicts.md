---
id: C-PART-CONFLICTS
status: computer-assisted
statement: "With the generators B and a of E-PART-CONFLICTS, for (h,r,k)=(2,2,3),(2,3,3),(3,2,3) the exact reset lengths are 23,35,42. The corresponding shortest B-minimum lengths are 4,4,7. With suffix b₀ and pair budget 2n+1 there are respectively 12,36,18 prohibitions between choices in large domains."
requires: [D-DELETION-KERNELS, E-PART-CONFLICTS, L-PART-CONFLICTS, T-PART-CONFLICTS]
---

# Checking implication closure and selections on branches

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[E-PART-CONFLICTS](ex-part-conflicts.md),
[L-PART-CONFLICTS](lem-part-conflicts.md)
and [T-PART-CONFLICTS](thm-part-conflicts.md)

Use [the checks](../scripts/direct_attack/check_part_conflicts.py)
from the repository root with assertions enabled.

~~~sh
python run.py script scripts/direct_attack/check_part_conflicts.py
~~~

## Ternary domains

For $m=3,4$ take $m$ parts with layers $0,1,2$. One letter
rotates the parts cyclically and preserves layers. The other
preserves parts and acts independently within them. At $m=3$
use all $27^3$ choices of maps within the three parts. At
$m=4$ the choices at each part are the eight rows
$012,120,000,001,011,121,210,202$, in order of input layer.
The second domain is a restricted test.

Discard permutations for the second letter, require rootedness
and find all reachable images of the sink $K$ by forward subset
search. Retain cases whose smallest such image has size $m$.
Every single point can then be forced. Take $T$ to be the largest
minimum forcing length of a point in $K$, raised to one if zero.
The same search gives the earliest forcing length of each pair,
by recording the singleton intersections of each visited image
with the parts.

Use the empty suffix and the second letter separately. For
each, test $L=\ell+jT$, $2\le j\le m+1$, skipping repetitions
of the same set of allowed pairs at successive budgets. Compare
all sections in the original domains with every compatible
choice after eliminating binary domains, by equality of their
projections. Repeat after applying the numerical removal test.
Compute minimum forest height recursively by taking the maximum
over components, or trying each possible root for a connected
graph. When the height fits the budget, follow the construction
along every branch with actual words, both before and after
removals when the graphs differ. Check the chosen values have a
completion among the original sections.

| parts | initial choices | retained | domain and budget tests | both binary and larger | forest constructions |
|---:|---:|---:|---:|---:|---:|
| 3 | 19683 | 18375 | 37488 | 7074 | 48570 |
| 4 | 4096 | 3935 | 7922 | 2750 | 10716 |

The numerical test removes 42570 and 14796 domains over the
respective runs. No extra prohibitions between large choices
were created by implication paths in these two finite families.
For a direct control of that step, take two ternary endpoints
and $j=1,\ldots,5$ binary domains between them. Choose one
value at each endpoint and one orientation for each binary
domain. Forbid the first choice with the opposite of the first
binary value, each binary value with the opposite of the next,
and the last binary value with the final endpoint choice.
In all $9\sum_{j=1}^5 2^j=558$ cases exactly the specified
endpoint pair is excluded by propagation. These are synthetic
constraints with no claim of realization by a DFA.

## Common-layer examples

For each triple construct all letter rows. Check state
connectivity of $B$, lack of a common reachable state after
each other deletion, the full set of pairs merged by $B$ and
a literal reset by the algorithm of the example. Compute every
image under $B$ to check the minimum length, joint forcing
through $2n+1$ and the common layer of all left outputs.
Use suffix $b_0$. The prohibitions coincide exactly with unequal
layers at distinct positions of one right block.

| $(h,r,k)$ | states | shortest $B$-minimum | $B$ images | prohibitions | constructed length | full minimum |
|---|---:|---:|---:|---:|---:|---:|
| $(2,2,3)$ | 24 | 4 | 49 | 12 | 38 | 23 |
| $(2,3,3)$ | 36 | 4 | 49 | 36 | 62 | 35 |
| $(3,2,3)$ | 36 | 7 | 178 | 18 | 64 | 42 |
| $(3,2,5)$ | 60 | 7 | 1046 | 60 | 64 | |
| $(3,4,4)$ | 96 | 7 | 477 | 216 | 148 | |
| $(4,2,5)$ | 80 | 11 | 6266 | 80 | 95 | |
| $(4,3,3)$ | 72 | 11 | 769 | 72 | 143 | |

The first three full searches reach 6411, 116907 and 282773
subsets. Breadth-first distance to the first singleton gives
the exact reset threshold since each edge appends one letter.
Every noninitial subset reached before the shortest $B$-minimum
length has both a full and a partial fibre. The four blank
entries leave the exact thresholds open.
