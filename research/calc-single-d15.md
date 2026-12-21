---
id: C-SINGLE-D15
status: computer-assisted
statement: "Neither B0/C4/D15 nor B4/C0/D15 occurs at (13,9,1) equality 12 for any finite alphabet."
requires: [C-SINGLE-D15-E12, C-SINGLE-D15-E25, C-SINGLE-D15-E26, C-SINGLE-D15-GUARDS]
---

# Two whole singleton-C/D15 third exclusions

[Route](main-entrances.md) · Uses [C-SINGLE-D15-E12](calc-single-d15-e12.md), [C-SINGLE-D15-E25](calc-single-d15-e25.md), [C-SINGLE-D15-E26](calc-single-d15-e26.md), [C-SINGLE-D15-GUARDS](calc-single-d15-guards.md)

**Scope.** This local argument records an intermediate restriction. The full $(13,9,1)$ calculation is in [the entrance audit](thm-eleven-audit.md). For all codimension-four parameters see [the final bound](thm-four-exact.md).

<a id="problem4-singleton-c-d15-unrestricted-exclusion"></a>
<a id="problem4-singleton-c-d15-unrestricted-exclusion--two-whole-singleton-cd15-third-exclusions"></a>

At(13,9,1), equality12, both b1_in_c1_third4 (B0/C4/D15) and
b1_out_c2_third4 (B4/C0/D15) are impossible for arbitrary finite
alphabets. This composes the full fourth classification, not just
a binary or sampled row subdomain. Numerical F(13,9,1) remains[11,12]
in both alphabet classes; no complete answer or separation follows.

For the first root, residual K12 covers P5. A fresh fourth fiber E
exists and its complete Boolean classification has seven geometries:

| E | labels per fixed D | exclusion |
|---|---:|---|
| 2 | 1 | mandatory2 strips the cover to one point; known cover floor |
| 6 | 7 | unique immediate pair from the credited compression refinement; closed D block |
| 12 | 1 | E12 free-image and supplier obstruction |
| 16 | 7 | independent-image traps and mandatory/SC obstruction |
| 25 | 1 | saturated two-guard trap and mandatory/SC obstruction |
| 26 | 7 | P3 classification and stabilized matching graph |
| 126 | 7 | two independent images |

The E2 argument is recorded in [Complete fourth spaces in the remaining B0/C4 joint](calc-c4-fourth.md#problem4-b1-c4-fourth-space) and
[A compression-bound floor for short-pair covers](lem-cover-floor.md#problem4-compression-cover-floor). Other proofs are respectively
[Unrestricted B0/C4/D15/E6 exclusion](calc-c4-d15-e6.md#problem4-c4-d15-e6-unrestricted-exclusion),
[Unrestricted B0/C4/D15/E12 exclusion](calc-c4-d15-e12.md#problem4-c4-d15-e12-unrestricted-exclusion),
[Unrestricted B0/C4/D15/E16 and E126 exclusion](calc-c4-d15-e16.md#problem4-c4-d15-e16-e126-unrestricted-exclusion),
[Unrestricted B0/C4/D15/E25 exclusion](calc-c4-d15-e25.md#problem4-c4-d15-e25-unrestricted-exclusion) and
[Unrestricted B0/C4/D15/E26 exclusion](calc-c4-d15-e26.md#problem4-c4-d15-e26-unrestricted-exclusion). Every covered Boolean companion
is retained; the complete inventory has no additional covered fiber
in these seven cases. No common-E shortcut is assumed.

The state swap(0 4) transports the entire argument to the second root.
It preserves residual K12 and the mandatory core. For either root D
has16 labels {g,q}, g in K, q in5..12. At each D label the complete
fresh E family is {the other guard}, K, {the other guard,q}, and
{e}, {g,e}, {the other guard,e}, K union {e}, for every ordinary
e in5..12 distinct from q. There are31 choices. Exact rational-rank,
incomparability and literal nine-set checks independently reconstruct
this family. Thus all32 labelled D extensions have all31 E choices
excluded, not merely their normalized representatives.

The checker verifies all992 labelled fourth extensions and3968
Boolean identities across the roots. Native third fields/capacities
and all14 parent pairs per root transport literally. There were no
earlier common-block cuts in these two types, so all28 previously
remaining binary parent pairs are newly removed. Two unrestricted
third types and two binary third types are removed. Prior E cuts
are not counted again: the newly removed current fourth pairs are
E6/E26,82 per normalized root and164 across both roots.

The broad binary third inventory becomes140types/655pairs, with185
geometries after all cuts and joint22/42 unchanged. Unrestricted B1/B2
third218 plus B3third125 gives343. C4 has only the D5 branch left:
4geometries/29labels/164binary fourth pairs, with the same4/29 for
unrestricted admission. These are necessary admission counts, not
counts of actual automata or numerical extrema.

The E6/E26 proofs use neither SC nor mandatory isolation after their
exact entry/cover premises. Both retain dual supplier letters and
test synchronization without an SC filter. Complete individual rows,
small supplier alphabets, credited-refinement controls and literal
closed graphs support the proof. Seeded samples supply no negative
theorem. Boundary controls are not attaining F examples. The accepted
article/release remains unchanged; this is auxiliary structural progress
toward the still unfinished all-parameter objective.

**Related checks.** [check_singleton_c_d15_unrestricted_composition.py](../scripts/problem4/check_singleton_c_d15_unrestricted_composition.py)
