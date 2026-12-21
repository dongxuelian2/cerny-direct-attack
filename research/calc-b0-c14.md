---
id: C-B0-C14
status: computer-assisted
statement: "At binary (13,9,1) equality 12 the normalized B0/C14 joint is impossible across all seven admitted third types."
requires: [C-C14-D125, C-C14-D12-D24, C-C14-D15-D25, C-C14-D5]
---

# Complete conditional binary B0/C14 joint exclusion

[Route](main-binary-flags.md) · Uses [C-C14-D125](calc-c14-d125.md), [C-C14-D12-D24](calc-c14-d12-d24.md), [C-C14-D15-D25](calc-c14-d15-d25.md), [C-C14-D5](calc-c14-d5.md)

**Scope.** This local argument records an intermediate restriction. The full $(13,9,1)$ calculation is in [the entrance audit](thm-eleven-audit.md). For all codimension-four parameters see [the final bound](thm-four-exact.md).

<a id="problem4-b1-c14-complete-binary-exclusion"></a>
<a id="problem4-b1-c14-complete-binary-exclusion--complete-conditional-binary-b0c14-joint-exclusion"></a>

At (13,9,1), ac=12, the complete small-first third classification for
joint b1_in_c3, B={0}, C={1,4}, has precisely seven third geometries:
D2,D5,D12,D15,D24,D25,D125. Their original binary profile-pair counts
are14,14,3,3,3,14,3, totaling54. The compression-cover floor excludes
D2 for arbitrary finite alphabets. Prior complete binary fourth/seventh
compositions exclude D5,D12,D24,D125. The fresh complete D15/D25
composition excludes the final two types. All Boolean companions,
original third pairs, and fully labelled fourth alternatives are covered.

The joint composition independently checks the literal seven-type
inventory, every prior audit and its current source bindings. It verifies
that each third ID occurs exactly once, and all54 original pairs are
covered. This excludes the whole normalized B0/C14 joint in binary
at singleton equality12. Relabelling gives the same conditional exclusion
for every relabelled joint admitted by the normalization. It does not establish a
value of F(13,9,1), exclude larger alphabets, or separate the two maxima.
The unrestricted nonsingleton-D fourth alternatives20/128 and
singleton-D5 alternatives6/30 remain.

**Related checks.** [check_b1_c14_complete_composition.py](../scripts/problem4/check_b1_c14_complete_composition.py)
