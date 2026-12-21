---
id: C-E6
status: computer-assisted
statement: "No binary (13,9,1) equality-12 witness realizes B0/C14/D5/E6."
requires: [C-E6-COVERS, C-E6-F17, C-E6-F24, C-E6-F27-G8, C-E6-F27-PAIRED, C-E6-F2, C-E6-F7]
---

# Complete binary fourth E6 exclusion

[Route](main-binary-flags.md) · Uses [C-E6-COVERS](calc-e6-covers.md), [C-E6-F17](calc-e6-f17.md), [C-E6-F24](calc-e6-f24.md), [C-E6-F27-G8](calc-e6-f27-g8.md), [C-E6-F27-PAIRED](calc-e6-f27-paired.md), [C-E6-F2](calc-e6-f2.md), [C-E6-F7](calc-e6-f7.md)

**Scope.** This local argument records an intermediate restriction. The full $(13,9,1)$ calculation is in [the entrance audit](thm-eleven-audit.md). For all codimension-four parameters see [the final bound](thm-four-exact.md).

<a id="problem4-b1-e6-exclusion"></a>
<a id="problem4-b1-e6-exclusion--complete-binary-fourth-e6-exclusion"></a>

9 October2026. Conditional at n=13, |S|=9, ac(S,{3})=12,
B={0}, C={1,4}, D={5}, E={6}, K={1,2} covering P5.
The actual-image equality flag and complete entrance classifications
are the explicit upstream premises. This proof excludes the whole
binary E6 fourth geometry. It gives no exact F value or numerical
alphabet separation, and does not exclude E6 for larger alphabets.

<a id="problem4-b1-e6-exclusion--last-fifth-f27"></a>
## Last fifth F27

[Fifth entrances in the residual B0/C14/D5 branch](calc-d5-fifth.md#problem4-b1-fifth-entrance) gives seven E6 fifth possibilities:
F2,F7,F12,F17,F24,F27,F127, retaining every Boolean companion and label.
For F27, [Sixth entrances in three disjoint residual E/F geometries](calc-d5-sixth.md#problem4-b1-sixth-entrance) gives exactly G8,G12,G17,G18,G24,G28,G128.
Its four crossed G12,G17,G24,G128 are excluded for every alphabet by
input-fiber disjointness; no covered companion is dropped silently.
[Complete binary E6/F27/G8 exclusion](calc-e6-f27-g8.md#problem4-b1-e6-f27-g8-exclusion) excludes G8 completely for binary letters.
[Complete binary E6/F27/G18,G28 exclusion](calc-e6-f27-paired.md#problem4-b1-e6-f27-paired-g-exclusion) excludes G18/G28 completely for binary
letters, using the exact overlapping target atoms and all seventh H
possibilities. These sets exhaust all seven G types. Therefore the
binary fifth F27 itself is impossible. This removes every122 original
F27 fifth field pairs, including all93 remaining after the G8 cut.

<a id="problem4-b1-e6-exclusion--all-seven-fifths-and-all-fourth-field-pairs"></a>
## All seven fifths and all fourth field pairs

| F | complete exclusion premise |
| --- | --- |
|2|[The singleton fifth F2 is impossible in E6](calc-e6-f2.md#problem4-b1-e6-f2-exclusion) (all alphabets)|
|7|[Complete binary E6/F7 exclusion](calc-e6-f7.md#problem4-b1-e6-f7-exclusion) (binary)|
|12,127|[Two binary fifth-cover exclusions after E6](calc-e6-covers.md#problem4-b1-e6-f12-f127-exclusion) (binary)|
|17|[Binary fifth F17 after E6 is impossible](calc-e6-f17.md#problem4-b1-e6-f17-exclusion) (binary)|
|24|[Binary fifth F24 after E6 is impossible](calc-e6-f24.md#problem4-b1-e6-f24-exclusion) (binary)|
|27|the complete seven-G composition above (binary)|

A target in E6 must have a fresh fifth from this complete classification.
Every such fifth is impossible. Hence no binary target lies in E6.
The independent composition checker matches the excluded sets literally
to all seven fifth representatives and all seven F27 sixth representatives;
it never substitutes a timeout, a field admission or a smaller-n check
for a full conditional exclusion. Earlier symbolic proofs with full
ordinary-label controls are preserved as premises, not relabelled as
new thirteen-state coupled scans. All41 E6 fourth field pairs are removed.

For the seven labels of E6, normalize the fresh point to6 by a permutation
of the unused6-12 cell, fixing A,B,C,D,K. Each subsequent fresh-label
normalization fixes preceding fibers. Every equality, target-atom,
short-pair, strong-connectivity and synchronization test commutes with
these relabellings. Complete classified labels and retained companions
are explicitly checked at each entrance stage. Thus the canonical
composition covers all E6 labels, not only one fixed state naming.

<a id="problem4-b1-e6-exclusion--remaining-scope"></a>
## Remaining scope

The earlier fourth cuts leave E6,E26. Removing E6 leaves E26 alone:
one geometry/seven labels/41 fourth field pairs. Its fifths F7,F17,F27
retain three geometries/eighteen labels/161 pairs and still cover all14
original third field pairs and all41 E26 fourth pairs. Selected E26/F7
sixth admission remains G8/G18/G28,three geometries/fifteen labels/443
pairs, covering all122 parent fifth pairs. E26/F17,F27 sixth branches
remain unexamined. No whole D5, third or joint geometry is excluded.

Unrestricted fourth admission remains six geometries/thirty labels,
including E6. The new individual all-alphabet cuts leave F27/G18 with
H9/H19 and F27/G28 with H9/H18/H19/H29; earlier unrestricted branches
also remain. The binary chain cannot be transferred to a larger alphabet.
Both F(13,9,1) maxima remain[11,12], with no numerical separation.
The accepted article,109-file supplement and release are unchanged.

Run the paired-G seventh generator/checker, paired-G row generator/
checker and check_b1_e6_composition.py. The minimal new certificate
reruns these new steps only. Its stated older fifth, G8, F7 and core
premises have separate certified sources; their original full scans or
controls are not all rerun by this package. The root auxiliary checkpoint
verifies every current proof-source binding in the whole audited chain.

## Verification sources

- [check_b1_e6_composition.py](../scripts/problem4/check_b1_e6_composition.py)
