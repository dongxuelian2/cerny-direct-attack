---
id: C-E26-ROWS
status: computer-assisted
statement: "In the B0/C14/D5/E26/F7 joint all seven typed binary seventh survivors fail the actual-row test at equality 12."
requires: [C-E26-SEVENTH]
---

# Complete binary rows for the E26/F7 seventh survivors

[Route](main-binary-flags.md) · Uses [C-E26-SEVENTH](calc-e26-seventh.md)

<a id="problem4-b1-e26-f7-seventh-rows"></a>
<a id="problem4-b1-e26-f7-seventh-rows--complete-binary-rows-for-the-e26f7-seventh-survivors"></a>

Conditional hypotheses and complete seventh admission are specified in
[Complete seventh entrance admission in E26/F7](calc-e26-seventh.md#problem4-b1-e26-f7-seventh). Seven typed binary survivors require actual rows:
G8/H9,H19,H29; G18/H9; G28/H9,H18,H19.

The Python enumerator injects all inputs outside K={1,2} within each
exact output-membership atom, and assigns both guard inputs to every
output except those occupied by mandatory inputs. The separate C++
enumerator assigns sources 0 through12 recursively, retaining exactly
the same constraints. Both enumerate empty domains literally.

The mandatory core is the intersection of all literal nine-sets meeting
B,C,D,E,F,G,H once and containing3. Every actual image through four lies
in this family. Pure-letter powers must therefore stay in this family
through four and preserve rank9 and3 through eleven. Mandatory points
must be isolated in P7; outside-K pairs must not merge through five.
These are necessary conditions and do not require an initial Q-to-S
word for a negative result.

One complete coupled checker uses forward and reverse state reachability
and reverse pair-preimage closure to a fixed point. The other uses
Boolean state transitive closure and scalar forward pair-distance
relaxation to a fixed point, with a different rejection order. Bare
cycle/identity, cycle/constant and identity/constant controls disable
conditional cuts and check synchronization and strong connectivity.
Actual conditional domains enable the cuts. Raw-row hashes and every
retained row's initial-image mask must coincide independently.

Only completed scan results can justify a binary negative. Individual
row domains and two-letter pair scans cannot exclude a larger alphabet.
An uninvoked prefix/reaching check is not evidence of a model. A positive
candidate must pass exact local subset BFS, strong connectivity,
synchronization and actual Q-to-S reachability before being accepted.

The sources, data and audits here remain outside the accepted article
and its release. No new extremal value is asserted by this note alone.

<a id="problem4-b1-e26-f7-seventh-rows--completed-independent-scans"></a>
## Completed independent scans

All530 field rows and1418 parent field pairs are reconstructed. The
two individual enumerators agree on51,168 raw and24,960 retained rows,
including every initial-image mask. Each coupled implementation checks
all5,689,728 retained pairs with zero survivors:

| G | H | fields | field pairs | raw rows | retained rows | raw pair product | checked pairs |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
|8|9|128|1094|23424|10848|27832320|5454720|
|8|19|66|48|10176|5040|552960|69120|
|8|29|72|108|10944|5232|1327104|165888|
|18|9|76|48|2592|1416|0|0|
|28|9|88|108|2880|1560|0|0|
|28|18|50|6|576|528|0|0|
|28|19|50|6|576|336|0|0|

The total raw pair product is29,712,384. Four paired domains are exactly
empty on at least one side of each pair, independently enumerated; this
does not say that all supplying-letter rows are empty.
Nonempty pairs fail initial-image compatibility, strong connectivity,
synchronization, mandatory P7 isolation or the P5 cover. The secondary
scan rejects by strong connectivity/synchronization/short-pair cuts
alone. No pair reaches prefix or Q-to-S checks, so those uninvoked
functions are not used as evidence.

The exact admitted-H lists are covered by these seven domains together
with the independent individual and binary-capacity cuts. Consequently
all three binary G8/G18/G28 sixth geometries under E26/F7 are excluded.
The separate composition checker matches these against all seven sixth
types and every parent field pair before upgrading the exclusion to
F7, E26 and the entire singleton-D5 third geometry. Larger alphabets
retain the individual fields listed in [Complete seventh entrance admission in E26/F7](calc-e26-seventh.md#problem4-b1-e26-f7-seventh).

**Related checks.** [check_b1_e26_f7_seventh_rows.py](../scripts/problem4/check_b1_e26_f7_seventh_rows.py)
