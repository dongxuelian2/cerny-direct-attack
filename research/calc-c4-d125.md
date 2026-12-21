---
id: C-C4-D125
status: computer-assisted
statement: "In the binary (13,9,1) equality-12 inventory B0/C4/D125 is excluded."
requires: [C-D125-ROWS, L-COMMON-BLOCK]
---

# Complete conditional binary B0/C4/D125 exclusion

[Route](main-binary-flags.md) · Uses [C-D125-ROWS](calc-d125-rows.md), [L-COMMON-BLOCK](lem-common-block.md)

**Scope.** This local argument records an intermediate restriction. The full $(13,9,1)$ calculation is in [the entrance audit](thm-eleven-audit.md). For all codimension-four parameters see [the final bound](thm-four-exact.md).

<a id="problem4-c4-d125-complete-exclusion"></a>
<a id="problem4-c4-d125-complete-exclusion--complete-conditional-binary-b0c4d125-exclusion"></a>

At(13,9,1), assumed ac=12, B={0},C={4},D={1,2,5}, K12 covering P5.
The complete parent third inventory has14 binary profile pairs and
8 labelled D choices. The uniform common-collapsing-block trap excludes
five parent pairs with both preC=D. This leaves exactly nine.

The complete fourth inventory has precisely E6,E16,E126, representing
7,14,7 labelled E choices, total28. Each has nine admitted actual-field
pairs, covering the nine remaining third profiles. All Boolean companions
are retained; there are none in these three domains. D125 remains one
size3 output atom, never three artificially independent singleton atoms.

The complete raw generator and native input recursion agree on2540160
raw rows. Two independent algorithms agree on1068480 retained rows and
all pointwise conjugacy transports. The stabilizer fixes0..6 and includes
all720 permutations of7..12;2160 separate group checks verify preservation
of every field and initial family. First rows alone are reduced; every
second row stays labelled.45/36/27-set masks use uint64_t, with a bit44
control and562176 retained masks above bit31. Every actual row pair and
initial image is represented by simultaneous conjugation.

Each implementation tests145980000 representative pairs, all rejected
before candidate safe-prefix/reaching BFS. In E6 the failures are only
strong connectivity or synchronization (possibly an empty common initial
mask in the primary cut order). [A closed merging block](lem-closed-mergers.md#problem4-closed-merging-block) proves the whole
binary E6 case independently on paper, with12798 complete finite M/F
controls and direct forward checks. E16/E126 strong connected survivors
fail mandatory P7 or outside-K P5 isolation, always within three steps.
No candidate attaining image or reset/reaching witness is asserted here.

The composition checker verifies every original third pair and every
fourth alternative. This excludes the whole binary b1_in_c1_third5 type,
removing nine previously remaining pairs and one typed/geometric orbit;
the original fourteen are fully discharged without counting the earlier
five again. The three unrestricted fourth alternatives remain. This
conditional thirteen-state exclusion is not a new numerical F value,
alphabet separation, whole B0/C4 joint exclusion or all-parameter answer.

**Related checks.** [check_c4_d125_composition.py](../scripts/problem4/check_c4_d125_composition.py)
