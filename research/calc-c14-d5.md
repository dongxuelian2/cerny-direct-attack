---
id: C-C14-D5
status: computer-assisted
statement: "At binary (13,9,1) equality 12 the whole B0/C14/D5 joint is impossible."
requires: [L-D5-FOURTH, C-E6, C-E26-F17-F27, C-E26-ROWS, C-D5-E16, C-D5-E24]
---

# Complete binary singleton-D5 third-entrance exclusion

[Route](main-binary-flags.md) · Uses [L-D5-FOURTH](lem-d5-fourth.md), [C-E6](calc-e6.md), [C-E26-F17-F27](calc-e26-f17-f27.md), [C-E26-ROWS](calc-e26-rows.md), [C-D5-E16](calc-d5-e16.md), [C-D5-E24](calc-d5-e24.md)

**Scope.** This local argument records an intermediate restriction. The full $(13,9,1)$ calculation is in [the entrance audit](thm-eleven-audit.md). For all codimension-four parameters see [the final bound](thm-four-exact.md).

<a id="problem4-b1-d5-exclusion"></a>
<a id="problem4-b1-d5-exclusion--complete-binary-singleton-d5-third-entrance-exclusion"></a>

At n=13, |S|=9, ac(S,{3})=12, a binary strongly connected
synchronizing automaton cannot have the normalized entrance geometry
B={0}, C={1,4}, D={5}. This is a conditional exclusion, not a value
of F_bin(13,9,1) or an unrestricted-alphabet exclusion.

The complete fourth classifier [The fourth entrance when B={0}, C={1,4}, D={5}](lem-d5-fourth.md#problem4-b1-partial-cover-fourth) gives seven
E types. E2 is excluded for every alphabet by the known-cover test.
Binary E12/E126 are excluded by the two-letter witnesses in the same
proof; E16 and E24 by their complete overlap proofs. The entire E6
fourth was already excluded in [Complete binary fourth E6 exclusion](calc-e6.md#problem4-b1-e6-exclusion). It remains to cover
E26; no other fourth geometry is omitted.

The complete fifth Boolean inventory [Fifth entrances in the residual B0/C14/D5 branch](calc-d5-fifth.md#problem4-b1-fifth-entrance) has seven
F types under E26. Its four crossed-fiber exclusions remove F12,F16,
F24,F127 for every alphabet. The complete binary negatives in
[Complete binary E26/F17,F27 fifth exclusion](calc-e26-f17-f27.md#problem4-b1-e26-overlap-exclusion) remove F17,F27. Only F7 remains.

The complete sixth inventory [Sixth entrances in three disjoint residual E/F geometries](calc-d5-sixth.md#problem4-b1-sixth-entrance) has seven G types
under E26/F7. Its crossed-fiber cuts remove G12,G16,G24,G128 for
every alphabet. The remaining G8,G18,G28 are all excluded by the
complete seventh classification and two independent full row scans in
[Complete seventh entrance admission in E26/F7](calc-e26-seventh.md#problem4-b1-e26-f7-seventh) and [Complete binary rows for the E26/F7 seventh survivors](calc-e26-rows.md#problem4-b1-e26-f7-seventh-rows). The latter check
5,689,728 coupled pairs each, and independently agree on all raw rows
and retained initial-image masks, including exact empty paired domains.

check_b1_d5_composition.py compares literal sets at each level. It checks
the seven-type sixth union, seven-type fifth union, seven-type fourth
union, all122 F7 fifth pairs, all41 E26 fourth pairs and all14 original
D5 typed pairs. It also identifies the original complete third record
b1_in_c3_third2, whose ordinary D label has eight choices. Thus no
parent field pair remains under this third geometry. The three final
G label orbits are transported by ordinary-label permutations; no
separate endpoint protection or discarded shared output atom is used.

The unrestricted fourth classifier still retains six E types,30 labels.
The selected unrestricted seventh classifier retains9 types,33 H labels
over the three canonical E26/F7 G branches. Individual supplying rows
remain, so two-letter negatives are not transferred to larger alphabets.
No numerical alphabet separation is established.

This removes one binary typed third orbit and14 profile pairs, leaving
151 orbits/770 pairs in the current broad frontier. The b1_in_c3 joint
still has other third geometries. Both F_bin(13,9,1) and F(13,9,1)
remain in[11,12]. The article and accepted release are unchanged;
the complete-answer goal is active and unachieved.

## Verification sources

- [check_b1_d5_composition.py](../scripts/problem4/check_b1_d5_composition.py)
