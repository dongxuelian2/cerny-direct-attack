---
id: C-C4-D15-E6
status: computer-assisted
statement: "The (13,9,1) equality-12 fourth-entrance test excludes E6 in B0/C4/D15 over arbitrary finite alphabets."
requires: [C-C4-FOURTH]
---

# Unrestricted B0/C4/D15/E6 exclusion

[Route](main-binary-flags.md) · Uses [C-C4-FOURTH](calc-c4-fourth.md)

**Scope.** This local argument records an intermediate restriction. The full $(13,9,1)$ calculation is in [the entrance audit](thm-eleven-audit.md). For all codimension-four parameters see [the final bound](thm-four-exact.md).

<a id="problem4-c4-d15-e6-unrestricted-exclusion"></a>
<a id="problem4-c4-d15-e6-unrestricted-exclusion--unrestricted-b0c4d15e6-exclusion"></a>

Conditional at (13,9,1), equality12, B={0}, C={4}, D={1,5},
E={6}, with K={1,2} covering P5. This last D15 fourth geometry is
impossible for arbitrary finite alphabets. The source proof does not
need SC, mandatory isolation or S reachability after the entry/cover
premises. No numerical F value follows from this cut alone.

The complete fourth classification has sixteen individual fields,
with exact preD in {A,B,C,D,E}. All sets in this list except D are
singletons. A supplier M0 with preC=D exists and collapses pair15.
One letter may also supply preD=E; all such dual suppliers are retained.

Under synchronization, [Unique immediate pair under a two-state P5 cover](lem-unique-immediate.md#problem4-two-cover-unique-immediate-pair) forces P1
to have just one edge. Since pair15 already belongs to P1, every
immediate kernel pair lies in binomial(D,2). Every letter has preD=D
or a singleton, so [A closed merging block](lem-closed-mergers.md#problem4-closed-merging-block) applies. Its pair recurrence
proves that every mergeable pair lies inside D. Any pair with an
endpoint outside the proper set D never merges, contradicting
synchronization. This excludes the complete arbitrary-alphabet E6
geometry, not merely the binary subdomain.

The two ingredients are established results: the unique immediate
pair is a direct use of Kisielewicz--Kowalski--Szykula CIAA2016 Theorem1,
and the closed-block recurrence is already proved in the investigation.
The two-state P5 cover, compressibility of Q-K, and n>=4 are retained
explicitly. Neither a retracted edge-count cap nor a binary incoming-
capacity constraint is used.

Independent individual-row generators check the complete small fields.
Complete binary/ternary supplier controls retain overlap of the two
suppliers and test synchronization without an SC filter. Every sync
control has an outside-K pair merged within five, checked literally
by forward pair BFS against independent reverse distances. Proper
closed pair graphs certify nonsynchronizing cover controls. Finite
and seeded controls support the proof and establish no sampled-negative
theorem. Boundary controls are not attaining F examples.

**Related checks.** [check_c4_d15_e6_unrestricted.py](../scripts/problem4/check_c4_d15_e6_unrestricted.py)
