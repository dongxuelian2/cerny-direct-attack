---
id: C-E26-SIXTH
status: computer-assisted
statement: "For B0/C14/D5/E26 with F17 or F27 and K={1,2} covering P₅, a fresh sixth fibre G lies in a P₃ clique with |G∖K|≤1 and |G|≤3."
requires: [C-D5-FIFTH]
---

# Sixth entrances in E26/F17 and E26/F27

[Route](main-binary-flags.md) · Uses [C-D5-FIFTH](calc-d5-fifth.md)

<a id="problem4-b1-e26-overlap-sixth"></a>
<a id="problem4-b1-e26-overlap-sixth--sixth-entrances-in-e26f17-and-e26f27"></a>

10 October2026. Conditional at n=13, |S|=9, ac(S,{3})=12,
B0/C14/D5/E26, with E={2,6}, F={1,7} or{2,7} and K={1,2}.
The complete fifth Boolean inventories have no companions in these
two geometries: pre(E) outside A belongs to B,C,D,E,F. No individual
protection of2/6 or either F endpoint is assumed.

Every pre(F) meets each actual collision-free nine-set through depth5
once. A fiber containing3 is A alone; another member would be absent
from all such images, contrary to strong connectivity reaching every
point from S in at most4 letters. Distinct one-count fibers are
incomparable. If all pre(F) were already known fibers, their proper
nonempty union would be backward closed. Therefore a fresh G exists.

Equality gives dimV5=6; its annihilator has restricted dimension7 on
O=Q minus A. The six columns1_O,B,C,D,E,F are independent, and the
complete fifth Boolean inventory contains only the five known fibers
as one-count columns in their span. Fresh G adds an independent
seventh column. Every outside pre(F) is a Boolean one-count column
in that basis, with coefficient identity8*c0+sum(c_i)=1.

A letter maps F into E and another maps E to singletonD5. Thus every
pre(F) is a clique in P3. K covers P5, so |G minus K|<=1, |G|<=3.
All Boolean companions are retained before cover/incomparability cuts.
The intersection of every literal nine-set family is mandatory through
five and hence throughfour; the core lemma protects it in P7.

Known outputs A,B,C,D,E,F have eight disjoint membership atoms.
F17 shares target1 with C14; F27 shares target2 with E26. An input
state may lie in both corresponding preimage fields, and then maps
to the shared target. Exact input/target membership signatures retain
this legal overlap. Binary incoming capacities are checked atomwise,
while all-alphabet individual-letter feasibility remains separate.
This necessary admission alone neither gives a model nor an exclusion.


<a id="problem4-b1-e26-overlap-sixth--complete-exact-geometry-and-scope-of-the-cuts"></a>
## Complete exact geometry and scope of the cuts

F17 has G8,G12,G16,G18,G24,G27,G28,G128; F27 has
G8,G12,G16,G17,G18,G24,G28,G128. Each branch has8 geometries and24
labels;8 represents any of the five unused8-12 points. Every literal
nine-set family and its intersection is reconstructed independently.
The checker tests48 labels,196,560 outside3 masks and17,360 augmented
ranks modulo100003. Boolean minors have order<=8 and absolute
value<=8^4=4096<100003, so these ranks are rationally exact. Generator
coefficients are verified literally and every Boolean fiber is unique.

In F17/G12 the companions46,67 are uncovered. The G16,G24,G27
profiles each have the other two of{16,24,27} as covered companions.
In F27/G12 the companions46,47 are uncovered. Its G16,G17,G24
profiles each have the other two of{16,17,24} as covered companions.
All companions are retained before cover/incomparability cuts, even
where a companion is compatible but the chosen fresh G is impossible.

Every fresh/covered companion fiber R is checked against all720
individual pre(A),...,pre(E) choices, without binary incoming capacity.
The choices are{A,B}, {A,B,C}, ..., {A,B,C,D,E,F}. Exact membership
compatibility reconstructs every supplying parent tuple; no individual
letter is lost through a prior binary-pair restriction.

For F17, every admitted R meeting E is impossible. If pre(B)=C,
pre(A),pre(C),pre(D) consume singleton inputs0,3,5, since E meets R.
Then pre(E) has no input: E meets R, F meets C, and all other known
inputs were used. If pre(B) is not C, pre(A),pre(B) use0,3, and the
nonempty disjoint inputs pre(C),pre(D) consume C,D5 in some permitted
order, since E meets R. Again pre(E) has no remaining input: E meets
R and F meets C. Legal shared C/F target1 is retained throughout;
only the disjointness of outputs A,B,C,D,E is used. This excludes
G12,G16,G24,G27,G28,G128 and their covered companions. Unrestricted
F17 keeps G8/G18,ten labels, with individual letters still admitted.

For F27, every admitted R meeting both C and E is impossible.
Pre(A),pre(B) must use0,3; pre(C)=D5; every allowed pre(D) then
intersects used input0,3,5 or R (C/E). Legal shared E/F target2
cannot help pre(D), whose output5 is disjoint from F. This excludes
G12,G16,G24,G128 while retaining the compatible G17 companion.
Unrestricted F27 keeps G8/G17/G18/G28,sixteen labels. All these
individual exclusions have zero RAW compatible tuples, independently
of short-pair or alphabet-size cuts.

Binary atomwise incoming capacity additionally excludes F17/G18:
none of the complete two-letter parent extensions supplies every
output state. Binary survivors are F17/G8 (24 field pairs), and
F27/G8,G17,G18,G28 (81,12,12,27 pairs). They still cover all12/27
original fifth field pairs. This admission alone is not a whole F
exclusion; the complete row domains and coupled scans supply that.

**Related checks.** [check_b1_e26_overlap_sixth.py](../scripts/problem4/check_b1_e26_overlap_sixth.py)
