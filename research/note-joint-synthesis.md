---
id: N-JOINT-SYNTHESIS
status: draft
statement: "Bounded binary and ternary synthesis on fixed joint entrance orbits supplies diagnostics only. A solver timeout or uncertified UNSAT answer does not exclude an orbit."
requires: [L-JOINT-ORBITS]
---

# Synthesis scope

[Route](main-entrances.md) · Uses [L-JOINT-ORBITS](lem-joint-orbits.md)

**Scope.** This local argument records an intermediate restriction. The full $(13,9,1)$ calculation is in [the entrance audit](thm-eleven-audit.md). For all codimension-four parameters see [the final bound](thm-four-exact.md).

<a id="problem4-joint-fiber-orbits--synthesis-scope"></a>

run_joint_fiber_slices.py fixes B,C in each admitted orbit and retains
necessary safe-word and nonempty pair-trap cuts from the previous
second-fiber batch. It also imposes the exact local fiber cardinalities
through their proved depths: B once through t-2, C once through t-3.
The new fixed-C encoding passes a pinned, reachable seven-step equality
control at n=8,s=5,r=1 before the thirteen-state batches are run.

The binary and ternary batches are bounded diagnostics. A timeout or
an uncertified encoding UNSAT excludes no orbit mathematically, and
even negatives at both alphabet sizes would not cover larger alphabets.
Every positive is subjected to ordinary BFS of reachability, exact
avoid-or-compress value and all structural requirements.

Subsequently [A binary exclusion for an entrance with one new point](lem-overlap-one.md#problem4-binary-near-equal-entrance-exclusion) and
[A binary exclusion when the second entrance is a singleton](lem-singleton-second.md#problem4-binary-singleton-second-entrance-exclusion) give symbolic binary
exclusions of b3_in_c1,c2,c3. [A binary exclusion with a three-point entrance cover](lem-overlap-three.md#problem4-binary-three-cover-overlap) independently
checks c2 by an explicit projected-plane argument. These exclusions
are independent of saved encoding UNSAT answers. That leaves 40 binary
joint cases and 43 unrestricted cases admitted, or five binary and six
unrestricted first-fiber cases.
This inventory is kept intact so the later exclusion is explicit rather
than silently removed from a case generator. Other solver UNSAT answers
are still uncertified and not counted as mathematical exclusions.

The later complete normalization and scan in
[The three-point first entrance cannot have singleton second entrance at (13,9,1)](calc-singleton-three.md#problem4-singleton-three-kernel-exclusion) also exclude binary b3_mixed_c1
and b3_mixed_c2. This leaves 38 binary / 43 unrestricted joint cases.
The first-fiber count remains five / six. The geometric generator is
unchanged; singleton_three_kernel_audit.json records the distinct
symbolic and finite-enumeration evidence. The former 40-case count
above describes the stage before these two further exclusions.

The later complete overlap normalization and scan in
[Exclusion of the binary three-point entrance with one new overlap point](calc-overlap-kernel.md#problem4-overlap-three-kernel-exclusion) exclude b3_mixed_c4,c5,c6,c8,c9,c10
for binary automata. There remain 32 binary / 43 unrestricted joint
cases; B3 mixed-cover admits only c3,c7,c11, each with two new C points.
The preceding 38-case count is an earlier stage. The generator retains
all 43 geometric records and no solver UNSAT answer is promoted.

The subsequent symbolic [Excluding the four-point second entrance at (13,9,1)](lem-four-second.md#problem4-four-point-second-entrance-exclusion)
excludes binary b3_mixed_c11. There now remain 31 binary / 43
unrestricted joint cases. In the B3 mixed branch only c3,c7 remain;
c7 has the forced common preimage of C={2,6} under both letters.
[A third entrance space, without assuming a common third fiber](lem-third-space.md#problem4-third-entrance-space) explicitly retains additional same-level
fibers in the general third space instead of assuming a common D.

The subsequent symbolic [Symbolically excluding the binary three-point overlap c7](lem-c7-symbolic.md#problem4-c7-third-profile-exclusion) also excludes
binary b3_mixed_c7. Its necessary row profile either produces a pair
outside H merging by depth four, or has a backward-closed merged-pair
graph that omits {3,4}, so is not synchronizing. The proof is independent
of finite counts. c7_third_profile_audit.json verifies all seven proof
cases, the complete row cover, forward pair BFS controls and full
sanitized scans. There remain 30 binary / 43 unrestricted joint cases;
the B3 mixed branch retains only the disjoint c3. The numerical extrema
and accepted partial-answer paper remain unchanged.

The later [Typed third entrances in the disjoint three-point/two-point case](lem-c3-types.md#problem4-c3-typed-third-entrances) reduces the remaining c3 third
geometry from twelve types (65 labels) to four types (35 labels), using
the disjointness of actual input preimages. This is valid for any finite
alphabet and proves a common D only in these specific typed profiles.
[Binary exclusion of D={0,1,6} in the disjoint c3 case](calc-c3-d016.md#problem4-c3-d9-binary-exclusion) and [Binary exclusion of D={0,6} in the disjoint c3 case](calc-c3-d06.md#problem4-c3-d4-binary-exclusion) exclude binary
D={0,1,6} and D={0,6}. Binary c3 retains D={6} or D={2,6}; unrestricted
c3 retains all four profiles. c3_typed_third_audit.json checks all exact
coordinate ranks, literal nine-sets, kernel partitions and core traps.
No whole joint orbit is removed, so the 30/43 counts are unchanged.

[Excluding D={2,6} in the binary disjoint c3 case](calc-c3-d26.md#problem4-c3-d6-binary-exclusion) subsequently excludes binary c3/D={2,6}.
The complete three-pair letter-type cover reduces to a constant-5
rank contradiction or a six-state core coordinate/reachability
contradiction. c3_d6_audit.json verifies all required exact ranks
and 432 finite core configurations. Binary c3 retains only D={6};
unrestricted c3 retains all four typed entrances. The 30/43 joint
counts and the unresolved extremal interval [11,12] are unchanged.

[Excluding the singleton third entrance in binary c3](calc-c3-singleton.md#problem4-c3-singleton-third-exclusion) finally excludes the binary singleton
third entrance D={6}, completing the b3_mixed_c3 exclusion. Its fourteen
typed letter pairs are handled by backward closure, the shared immediate
pair budget and explicit short outside-H pairs or core traps.
c3_singleton_third_audit.json checks all abstract kernels, typed core
maps and local preimage-port properties. The complete earlier B3 proofs
now exclude all fourteen original B3 joint records, so binary equality
at (13,9,1) has |B|<=2. There remain 29 binary / 43 unrestricted joint
records and four / six first-fiber cases. Both extrema stay [11,12].

## Verification sources

- [run_joint_fiber_slices.py](../scripts/problem4/run_joint_fiber_slices.py)
