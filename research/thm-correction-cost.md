---
id: T-CORRECTION-COST
status: proved
statement: "For C_n the shortest suffix correcting the unit letter's defect to its exact negative costs 2n−3 original letters."
requires: [D-ACTIONS]
---

# On ordinary Cerny automata, exact correcting suffix cost2n-3

[Route](main-stationarity.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-original-letter-defect-reversal--on-ordinary-cerny-automata-exact-correcting-suffix-cost2n-3"></a>

For EVERY n>=2 let a=(0->1), fixing all other states, and b:q->q+1
modulo n. A row-reversing suffix u must satisfy

    c_a+c_(a u)=2[Q],

so a u has omitted image1 and doubled image0. Its rank is n-1.
Starting from a, no intermediate rank can drop and later recover.
Every intermediate row therefore has exactlyONE omitted p andONE
doubled q, p!=q, with all other columnsONE. Under b, both indices
increase modulo n. Under a, rank n-1 is retained only if p=0 or p=1.
If p=0, the row is unchanged. If p=1, the new omitted index is0;
the doubled index stays q unless q=0, when it becomes1.

Truncate u at the FIRST occurrence of the target(p,q)=(1,0).
Before that occurrence define delta=q-p mod n in{1,..,n-1}.
b and the p=0 a-steps keep delta fixed. A p=1 a-step before the
target has q!=0 and increases delta byONE. Starting delta1 and
ending delta n-1 therefore require at leastn-2 such a-steps.
Each starts at omitted p=1 and returns it to0; from the initial p=0,
and between successive such steps, at leastONE b is needed. After
the last one, at leastONE more b is needed to reach target p=1.
Thus u has at leastn-2 a's and n-1 b's: |u|>=2n-3.

The actual suffix

    u=(b a)^(n-2) b

attains2n-3: each b a raises the doubled index while returning the
omitted index to0, and the final b gives omitted1/doubled0.
For n2 the exponent is0 and u=b. This is PROVED paper ALL n,
with no novelty claim. It is a new cost metric here, NOT a new ordinary
reset threshold; Cerny's ordinary square remains the known value.
Even this sharp family fails(R1) at n>=3 and needs a growing paid
corrector. The criterion cannot be asserted as a universal reduction.
Letters with an in-degree>=3 admit no such row-reversing suffix at
ANY cost, since the complementary in-degree would be negative.
That last restriction concerns exact opposites in(R1), not(B1).
Indeed the retained high-in-degree controls below satisfy(B1).
Ordinary Cerny also fails(B1) at n>=3: at coordinate0, D(a) and
D(a a) are-1 while D(a b) is0, so a positive coefficient on D(a)
cannot be balanced with nonnegative coefficients on the other two.

<a id="direct-attack-original-letter-defect-reversal--independent-finite-verification"></a>
## Independent finite verification

430 retained inputs:ALL388 canonical binary rank-one/swap-permutation
pairs n2..5,35 sampled four-letter multi-defect inputs n6..12, plus
an explicit all-original-multicluster n6 input and an all-singular
corrector n3 input. Completeness of the388 is checked using unique
row signatures and the exact count n!(n-2)!/2 at each n. Their singular
input rows are arbitrary with column counts(0,2,1,...,1); no fixed-root
normal form is assumed.

Five further controls n4,8,16,32,64 use XOR translations as ORIGINAL
permutation letters and collapse0 and the standard binary basis states
to0, fixing all others. Every original letter has at leastTWO cycles;
the singular letter has in-degree log2(n)+1. Taking alpha=1 and beta=1
for all nonidentity translations satisfies(B1), since the average of
all translations distributes each row uniformly. No exact row-reversing
word exists for that singular letter at ANY cost. Pair Bellman and literal
compatible words independently check synchronization; no all-n threshold
for this control family is asserted.

309 SYNC inputs,37 with original corank>=2,133 with at leastTWO cycles
in EVERY original letter,4 singular correcting-letter designations.
ALL proper nonempty subsets are checked at n<=10; n11/12 have64
retained subsets each (also64 at n16/32/64). Controls:18780 literal extension witnesses,
9403 negative changes flipped,319898 pair Bellman edges,481632 literal
particle-letter controls, compatible seed/growth/reset words and TEN
rejected corruptions. All these retained witnesses happen to be
letterwise nondecreasing; this is not imposed on the general singular-
corrector proof.

The existing n5 boundary has32 independent extension Bellman edges.
Nineteen Cerny parameters n2..16,31,63,127,257 have COMPLETE retained
rank-one row graphs:89140 Bellman edges and38639553 literal weighted
row/letter controls, with matching actual correcting words. This is
not a negative search through bounded word lengths. The checker
imports NO generator or graph solver. The arbitrary-n class and
corrector lower bound are paper proofs, not finite extrapolation or
FORMALLY VERIFIED results. No full/general Cerny proof is claimed.
