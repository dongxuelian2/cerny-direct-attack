---
id: C-C14-FOURTH
status: computer-assisted
statement: "For the B0/C14 joint at equality 12 with K={1,2} covering P₅, the nonsingleton third types D12,D15,D24,D25,D125 require a fresh fourth direction meeting every image through seven exactly once."
requires: [L-THIRD-SPACE, L-JOINT-ORBITS]
---

# Fourth entrances for the five nonsingleton D types in B0/C14

[Route](main-binary-flags.md) · Uses [L-THIRD-SPACE](lem-third-space.md), [L-JOINT-ORBITS](lem-joint-orbits.md)

<a id="problem4-b1-c14-nonsingleton-d-fourth"></a>
<a id="problem4-b1-c14-nonsingleton-d-fourth--fourth-entrances-for-the-five-nonsingleton-d-types-in-b0c14"></a>

Conditional on n=13, |S|=9, ac(S,{3})=12, strong connectivity and
synchronization. Put A={3}, B={0}, C={1,4}, K={1,2} covering P5.
This classification concerns precisely D12,D15,D24,D25,D125. Digits
denote state sets. D2 is already excluded for every alphabet; D5 is
excluded only in binary by the separate complete D5 certificate.

The earlier complete covered Boolean inventory has pre(C) in
{A,B,C,D} for these five D geometries. A letter maps D into C, and
another maps C into B, so D is a clique in P2. Each preimage of D is
therefore a clique in P3 and has at most one point outside K.

Every image through eight meets D once. A preimage R of D meets every
image through seven once. It contains3 only if it is A; distinct
one-count fibers are incomparable, by the four-step strong-connectivity
reachability argument. If all preimages of D were among A,B,C,D,
their nonempty proper union would be backward closed under every
letter. Strong connectivity supplies a fresh E outside those fibers.

The trajectory span V7 has dimension eight. Its annihilator has
dimension five and restriction to O=Q minus A is injective. The four
columns 1_O,B,C,D are independent. The earlier covered Boolean
classification in their span lists only B,C,D, so fresh covered E is
independent. Thus 1_O,B,C,D,E is a basis. Every further outside
preimage of D is a Boolean column in this span, with functional
8*c0+cB+cC+cD+cE=1. All companions are retained before the cover and
incomparability tests; no common-E assertion is assumed.

The complete literal family consists of nine-sets containing3 and
meeting B,C,D,E once. It contains every actual image through seven.
Its intersection is mandatory through four, hence isolated in P7 by
the mandatory-core theorem. Pair and triple D/E endpoints are not
individually protected unless they occur in that intersection.

Letters are classified by pre(A),pre(B),pre(C),pre(D). Exact four-bit
output atoms preserve shared1 or4 between C and D. Empty input groups
are allowed. Singleton output atoms force kernel pairs, which must
meet K, avoid the mandatory core, and number at most four. Binary
incoming capacities and the combined four-pair limit are applied only
to binary pairs, with at least one letter supplying E. An individual
all-alphabet exclusion instead uses all24 earlier field tuples without
binary capacities. A field admission is not an automaton model.

The independent checker enumerates literal E choices, all outside3
masks, augmented ranks and actual nine-set intersections. The prime
10007 exceeds the absolute value of every Boolean minor of order at
most six (at most6^3=216), so modular rank equals rational rank.
Exact rational coefficients, uniqueness and all labelled orbits are
also checked. This is auxiliary research, not a new global F value.

<a id="problem4-b1-c14-nonsingleton-d-fourth--complete-independent-result-and-seven-all-alphabet-cuts"></a>
## Complete independent result and seven all-alphabet cuts

The complete inventory has27 orbits/148 labelled E choices. The
independent checker tests606060 literal outside3 masks and10444 exact
augmented ranks, every atom field/parent pair, and all24 individual
earlier tuples for each fresh or covered companion.

| D | fourth orbits/labels | all-alphabet impossible E | remaining binary E | binary pairs |
| --- | --- | --- | --- | ---: |
|12|3/24|none|5,15,25|24|
|15|8/32|2|6,12,16,24,25,26,126|42|
|24|4/32|125|5,15,25|24|
|25|7/31|12,15,24,126|6,16,26|56|
|125|5/29|24|6,26|12|

For D15/E2, mandatory2 is isolated in P7. Removing it from K leaves
{1} covering P5. But Q minus {1} compresses within three letters by
Frankl--Pin, producing a P3 pair outside {1}. This is a contradiction.

For D24/E125 the three one-count equations force4 and5: if1 occurs,
C excludes4 and D forces2, violating E; otherwise C forces4, D
excludes2 and E forces5. Mandatory4 is an endpoint of the immediate
clique C14, contradicting P7 isolation. D125/E24 has the same forced
4,5: presence of1 forces2 absent and hence4, violating C; absence
of1 forces4, then excludes2 and forces5. Both are all-alphabet cuts.

For D25, each of E12,E15,E24,E126 meets both C and D. In a supplying
letter, pre(B) cannot be C (outputs B and D are disjoint). Pre(A)
and pre(B) are therefore0,3 in some order. Pre(C) cannot use either
singleton, or C or D, since each overlaps an assigned disjoint-output
preimage. No nonempty pre(C) remains. The24-tuple checks have zero
compatible choices. The covered companions of E15/E24 meet both C
and D as well, and are retained before this same cut.

The seven all-alphabet cuts remove20 E labels, leaving20orbits/128labels.
D125/E16,E126 have individual fields but no binary incoming-capacity
pair; they are not unrestricted exclusions. Binary retains18orbits/
114labels/158fieldpairs. All26 original third pairs remain covered
(3,3,3,14,3). No whole D/joint, actual model, F value or numerical
alphabet separation follows from this classification.

**Related checks.** [check_b1_c14_nonsingleton_fourth.py](../scripts/problem4/check_b1_c14_nonsingleton_fourth.py)
