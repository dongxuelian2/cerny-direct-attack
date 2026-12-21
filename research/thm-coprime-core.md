---
id: T-COPRIME-CORE
status: proved
statement: "For M≥3, core rotation b fixing r, a(r)=0, a(0)=a(L)=r and any permutation on the remaining points, gcd(M,L)=1 gives rt≤M²."
requires: [D-ACTIONS]
---

# Arbitrary core permutations: pay the longer preparation with the first growth

[Route](main-roots.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-moving-root-core-permutations"></a>
<a id="direct-attack-moving-root-core-permutations--arbitrary-core-permutations-pay-the-longer-preparation-with-the-first-growth"></a>

Date:2026-10-02. **PROVED (paper), arbitrary n>=4 under explicit coprime
hypotheses.** No novelty or ** FORMALLY VERIFIED** claim. General Černý
remains **OPEN**. This continues AFTER commit85cfa05.

Keep n=M+1, Q={r} union Z_M, r=M, L=M-d, b fixing r and cycling the
core. Require gcd(d,M)=1 and 1<=d<M. Let the ORIGINAL a satisfy

    a(r)=0, a(0)=r, a(L)=r,
    a restricted to Z_M\{0,L} is ANY permutation of that set.

All remaining core points need no longer be fixed. There is ONE original
reset of length <=M^2=(n-1)^2. This includes multicycle original letters,
a moving doubled root, and arbitrary cycles away from the unique tail.
It is a further subclass theorem, not an assertion that an arbitrary
binary near-permutation input can be put in this form.

<a id="direct-attack-moving-root-core-permutations--the-return-is-not-assumed-to-be-a-unit-transformation"></a>
## The return is not assumed to be a unit transformation

The ACTUAL c=a^2 fixes r and0, sends L to0, and permutes the remaining
core points by the square of a's restriction. Thus its core row is

    [Z_M]P_c=[Z_M]+e0-eL.

It is generally NOT the map fixing all other points. Only that row
identity and c(r)=r are used. Hence c b^j grows a proper core U by
1_U(j)-1_U(L+j), has cost j+TWO, and keeps its preimage in the core.
Coprimality supplies a positive cyclic difference for every proper U,
so exactONE growth costs at mostM+1. Permutational action inside the
set is fully retained in every compatible preimage.

<a id="direct-attack-moving-root-core-permutations--a-literal-preparation-with-a-variable-paid-cost"></a>
## A literal preparation with a variable paid cost

The point2L mod M lies outside{0,L}, because M>=3 and gcd(d,M)=1.
Choose the UNIQUE p outside{0,L} with a(p)=2L, and put j=p-L mod M.
The word

    v=a b^j a b^d a

has cost j+d+3<=M+d+2. Its image holes successively are {L}, {p},
{L,2L}, {0,L}, {r,L}. The last a therefore gives

    Qv=Z_M\{L}.

The intermediate hole permutation is a(p), not p. The earlier
fixed-core formula j=L is not reused here. Nor is the earlier sharp
avoidance/support cost n+2 asserted for this broader class.

<a id="direct-attack-moving-root-core-permutations--the-forced-first-return-supplies-exactly-the-needed-savings"></a>
## The forced first return supplies exactly the needed savings

Original final a seeds {r}a^-1={0,L}, at costONE. At M>=4, deliberately
choose FIRST the actual factor a^2 b^L. Its row pairing is

    1_{0,L}(L)-1_{0,L}(2L)=1,

so it grows the core seed toTHREE and costs L+2=M-d+2. This is at
mostM+1, with saving d-1 from that generic growth budget. There remain
exactlyM-4 ONE-growth factors to reach a core preimage S of size M-1.
Each costs at mostM+1. Their choices may change S in arbitrary ways;
each is computed from the CURRENT actual preimage.

With the accumulated ORIGINAL suffix s, we have

    S={r}s^-1=Z_M\{q},
    |s|<=1+(M-d+2)+(M-4)(M+1).

Take k=q-L mod M. The SINGLE original word v b^k s resets all Q to r.
Paying |v|<=M+d+2 and k<=M-1 gives

    |v b^k s|
      <=(M+d+2)+(M-1)+1+(M-d+2)+(M-4)(M+1)
      =M^2.

The cheaper first factor compensates the longer preparation. None of
the powers, the return a^2, rotation, initial seed or original final a
is free. At M3 there is onlyONE remaining core point, so its permutation
is identity; the preceding moving-root theorem handles this case using
the sizeTWO truncated seed directly, without an invalid first growth.

This theorem rests on the same cyclic-sign extension mechanism already
attributed in the unit/cycle and fixed-root documents; no priority claim
is made for this exact paid combination. The arbitrary-permutation case
with noncoprime d is **OPEN here**: both the preparation and the special
two-point return formulas from [A paid two-point return removes the moving-root coprimality restriction](thm-two-point-return.md#direct-attack-moving-root-amortized-return) change.
That older all-parameter theorem for FIXED remaining points is intact.

<a id="direct-attack-moving-root-core-permutations--verification"></a>
## Verification

The generator records ALL remaining-core permutations and ALL coprime d
at M3..7, deterministic distinct samples at M8..14, and selected large
inputs. The independent checker imports no generator or graph solver.
It checks exact factorial completeness of the small parameter cover,
literal c=a^2 and its row, nonidentity squared-permutation controls,
the variable preparation, every proper core subset on complete scopes
or64 retained larger subsets, the forced first factor, compatible suffix,
growth budgets, alignment and original reset on ALL particles. All-n
claims are PROVED paper; finite controls are COMPUTATIONALLY VERIFIED.
Earlier Kari Lean files remain unchanged and do not formally prove this
new class. General Černý remains OPEN.

Completed scope:996 inputs,ALL798 complete small core permutations,
184 distinct sampled inputs and14 large controls,795 nonunit squared
returns,398 preparations longer than n+2,107156 proper-core witnesses,
3964415 literal particle controls andten rejected corruptions.
The initial scope-count assertion995 missed d3 at M256; it was corrected
to996 and the final run passed. This was a certificate-coverage counting
error, not a mathematical exception.  Deterministic generation replay,
8 native hashes, earlier Lean/compiler guards and frozen168ffff unchanged.

## First growth

<a id="direct-attack-research-continuation-141"></a>
<a id="direct-attack-research-continuation-141--arbitrary-remaining-core-permutations-and-a-forced-cheap-first-growth"></a>
## Arbitrary remaining-core permutations and a forced cheap first growth

Update after this checkpoint: [Noncoprime core permutations: a class return, and a mixed-class boundary](thm-coset-payment.md#direct-attack-moving-root-coset-permutations) now
audits and PROVES the conditional coset-permutation avenue below; the
CONJECTURED label was the status at this historical checkpoint. Arbitrary
noncoset-preserving permutations and general Cerny remain OPEN.

Date:2026-10-02. Start HEAD85cfa05. General Cerny OPEN; goal unfinished.
Research continued after the all-parameter fixed-core square was committed.
The next weakening allows arbitrary permutations on otherwise fixed core
points. a^2 retains row defect e0-eL but generally does not fix those
points. The preparation is reconstructed from a(p)=2L, not copied from
the identity-core word. Its extra cost is compensated by deliberately
choosing the cheaper first growth a^2 b^L.

[Arbitrary core permutations: pay the longer preparation with the first growth](#direct-attack-moving-root-core-permutations) PROVES the square at every coprime
parameter in this broader class. Literal original word order, every
power, first growth and final alignment are paid. Exact previous n+2
avoiding/support costs are NOT claimed in the broader class. The fixed-
core all-parameter theorem remains intact; noncoprime arbitrary-core
permutations still need another argument. No novelty or formal claim.

Independent996 inputs:ALL798 small core-permutation/coprime inputs
M3..7,184 distinct samples M8..14,14 large controls;795 nonunit squared
returns/398 preparations longer than n+2/107156 proper-core witnesses,
3964415 literal particles andten rejected corruptions. An initial
count assertion995 omitted d3 at M256; corrected to996 before final
verification. All final generator/checker captures are literal successful
subprocess records and deterministic generation replays exactly.

One further **CONJECTURED / unaudited** avenue: at noncoprime g>1, if the remaining-core
permutation maps whole cosets modulo g to whole cosets and preserves
coset0, the prepared v induces the cube of that coset permutation.
Choosing h<g whose image under that cube is1 makes actual a b^h v
a two-point boundary repair. Because the preparation exponent is a
multiple of g, its cost plus the two class-routing powers is<=2(M+1).
This promising extension is NOT promoted to a verified theorem here;
the original-r particle and all costs require independent control.
No claim for arbitrary noncoset-preserving permutations is obtained.
