---
id: C-C4-FOURTH
status: computer-assisted
statement: "In the (13,9,1) B0/C4 joint, P₇-isolation of 0 reduces the P₅ cover to K={1,2}. Each preimage of a third fibre D meets every actual image through seven once."
requires: [L-THIRD-SPACE, L-JOINT-ORBITS]
---

# Complete fourth spaces in the remaining B0/C4 joint

[Route](main-binary-flags.md) · Uses [L-THIRD-SPACE](lem-third-space.md), [L-JOINT-ORBITS](lem-joint-orbits.md)

<a id="problem4-b1-c4-fourth-space"></a>
<a id="problem4-b1-c4-fourth-space--complete-fourth-spaces-in-the-remaining-b0c4-joint"></a>

Conditional at n=13, s=9, ac(S,{3})=12, strong connectivity and
synchronization, normalized P5 cover H={0,1,2}, B={0}, C={4}.
Since0 is mandatory, its P7 isolation leaves K={1,2} covering P5.
The complete earlier small-first classification has precisely D1,D5,
D12,D15,D125 (with labels2,8,1,16,8). Each has exactly14 formal binary
third-profile pairs before earlier all-alphabet cuts. D1 is already
excluded by the proved compression-cover floor. All five are retained
in this fourth generator for complete provenance.

The earlier covered Boolean inventory gives pre(C) in {A,B,C,D}.
All three known outside fibers B,C,D are pairwise disjoint, so a
Boolean one-count column in span{1_O,B,C,D} is only B,C or D: the
ordinary cell contributes five and these three contribute one each
on an initial image, whereas a one-count column must contribute one.
This elementary statement is also independently checked in the old
inventory. Since C is a singleton, a supplying letter merges every
pair of D in one step. Every preimage of D is consequently a clique
in P2, and has at most one point outside K.

Images through eight meet D once, and every preimage R of D meets
images through seven once. A preimage containing3 must equal A,
by strong connectivity reaching all points from S within four steps.
Distinct outside one-count fibers are incomparable by the same reach
argument. If all preimages of D belonged to A,B,C,D, their proper
union would be backward closed under every letter, contradicting
strong connectivity. Thus a fresh E exists. Local equality gives
an eight-dimensional V7, hence a five-dimensional annihilator with
basis restrictions1_O,B,C,D,E. Fresh E is independent because the
previous four-column Boolean one-count inventory has only B,C,D.

Every further preimage of D is either A or a Boolean one-count column
in this basis, with functional8*c0+cB+cC+cD+cE=1. Retain all companions;
never assume a common E across letters. The complete literal nine-set
family contains3 and meets B,C,D,E once. It contains every actual
image through seven. Its intersection is P7-isolated by the mandatory-
core theorem. A mandatory endpoint in a nonsingleton D(P1) or E(P2)
is therefore contradictory. If at most one cover point remains after
removing mandatory points from K, the old Frankl--Pin cover-floor
proof is contradictory independently of the alphabet.

Individual letters use exact membership atoms for outputs A,B,C,D
and inputs preA,preB,preC,preD. Since D is disjoint from A,B,C,
no overlapping-output shortcut is needed here, but D endpoints
must remain one atom with its actual capacity. Singleton target
atoms force pairs; they must meet K, avoid the mandatory core,
and number at most four. All24 earlier individual column tuples
are independently checked for every fresh/covered supplying fiber.
Only binary pairs use combined incoming capacities and the union
of forced kernels. Missing binary pairs never exclude arbitrary
alphabets. Geometry/field admission alone is not an actual automaton.

The generator uses exact rational Boolean coefficients and stabilizer
cell counts. The independent checker enumerates labelled E choices,
literal initial images, all4095 outside3 masks and augmented ranks.
Modulo10007 rank equals rational rank here because all Boolean minors
of order at most six have absolute value at most6^3=216<10007.
This is a necessary conditional classification, not a global F value.

**Related checks.** [check_b1_c4_fourth.py](../scripts/problem4/check_b1_c4_fourth.py)
