---
id: F-PERIOD-MULTISETS
status: refuted
statement: "For U={0,1,2} of least period six, {0,3} and {1,4} have equal membership totals on every cyclic shift of U despite distinct residue multisets."
requires: []
---

# Equal cyclic sums need not determine a multiset

[Route](main-roots.md)

**REFUTED extension of the two-point residue inference to sums:** on
period6, U={0,1,2} has least period6, yet positive multiset{0,3} and
negative multiset{1,4} have equal membership totals in EVERY cyclic
shift. They are different residue multisets. Thus a sum of point
differences can cancel across all shifts without identifying residues.
The independent checker tests every shift and every smaller period.
The PROVED two-point congruence lemmas are unaffected.

This is the concrete obstruction in a naive generalization: for an
unpaired root component, nu a^k-nu is a sum of transported point
differences rather than a single isolated difference. Cyclic averaging
may lose the individual information. In short tails h<tau-1, root
mass can also drop below2 for intermediate a phases, so nonpositive
averaged gains cannot simply be declared zero.

The following limited lemma remains PROVED by direct counting. Before
the tail hits r, if the first transported defect pair distinguishable
by all shifts of an actual-period p target occurs at index i<h, then
a^(i+1) b^s has gain1 for a suitable s<p and retains r for a root-
present target. Earlier differences vanish. Since h<tau and tau+h<=M+1,
for order-two displacement p<=L one has i+1+s<=h+p-1<=M-1. This
eliminates an early mismatch, but does not solve the later cancellation
or root-deficit phases. No complete general unpaired theorem is claimed.
