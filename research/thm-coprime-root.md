---
id: T-COPRIME-ROOT
status: proved
statement: "In a strongly connected DFA with permutation b, all permutations preserving its p-cycle R and each singular letter omitting r∈R, fixing s=b^δ(r), identifying r,s and permuting Q∖{r}, gcd(δ,p)=1 and a singular letter suffice for every nonempty proper set to grow by one in ≤n letters and rt≤(n−1)²."
requires: [T-FIXED-ROOT]
---

# Coprime root displacement, and a necessary amortized boundary

[Route](main-roots.md) · Uses [T-FIXED-ROOT](thm-fixed-root.md)

<a id="direct-attack-coprime-fixed-root-refinement"></a>
<a id="direct-attack-coprime-fixed-root-refinement--coprime-root-displacement-and-a-necessary-amortized-boundary"></a>

Date:2026-10-02. **PROVED (paper), arbitrary n/alphabet under explicit
fixed-root hypotheses.** Refines [A paid n-extension theorem for a fixed common defect root](thm-fixed-root.md#direct-attack-fixed-root-cycle-extension).
No novelty or FORMALLY VERIFIED claim; priority OPEN. General Cerny
and the noncoprime/root-moving routes remain **OPEN**.

<a id="direct-attack-coprime-fixed-root-refinement--replace-adjacency-by-a-coprime-displacement"></a>
## Replace adjacency by a coprime displacement

Keep all original-letter assumptions of the fixed-root theorem except
b(r)=s. Instead require r,s to lie on the SAME original b-cycle R,
p=|R|, with s=b^delta(r), 1<=delta<p, and gcd(delta,p)=1.
Permutational controls still preserve R as a set, and every singular
control has omitted r, fixed s, kernel{r,s}, and a permutation on Q\{r}.
At least one singular original letter is present. The original DFA is SC.

Then EVERY proper nonempty subset extends by EXACTLY one in ORIGINAL
cost<=n, and ONE compatible reset has cost<=1+n(n-2)=(n-1)^2.

The preparatory routing proof is unchanged: root-full/root-empty
preimages have zero cardinality change; minimum distance in the original
b-cycle graph strictly decreases; each selected non-root cycle is paid
once, totaling<=n-p. It does not require adjacency, only r,s in R.

For the final mixed-root step, let x_i=1_V(b^i(r)), i modulo p.
The sum of differences x_(i+delta)-x_i is zero. If every difference
were zero, gcd(delta,p)=1 would make the entire cyclic pattern constant,
contrary to R being mixed. Thus some difference is POSITIVE, meaning
b^k(r) is absent and b^k(s) is present for some0<=k<p. The original
word f b^k has exact preimage growth1 and cost k+1<=p. Preparation
plus growth is<=n, as before. No b^delta macro is paid as a unit letter.

The seed {s} f^-1={r,s} still costs1. The support's exceptional edge
r->s still lies on the same b-cycle, so every underlying edge is on
a directed cycle and synchronizing inputs of these types are already
SC. Thus the square theorem also applies to all SYNC inputs of this
class without a separate SC hypothesis.

The original adjacency theorem is delta1. This is a genuine weakening
of its hypotheses, not an assertion that the general fixed-root class
is n-extensible. The cyclic sign argument also identifies exactly why
coprimality is sufficient. The standard extension framework is attributed
in [A paid n-extension theorem for a fixed common defect root](thm-fixed-root.md#direct-attack-fixed-root-cycle-extension); no specific literature priority claim
is added here.

<a id="direct-attack-coprime-fixed-root-refinement--dropping-coprimality-fails-even-on-the-unavoidable-seed"></a>
## Dropping coprimality fails even on the unavoidable seed

**REFUTED:** the same n-extension claim for every SC SYNC fixed-root
input, without coprimality. The FIRST tested relevant n5 proposal gives

    a=[1,1,3,2,4], b=[4,2,0,3,1], U={0,1}.

Here r0,s1, a fixes s; R=(0,4,1,2) has p4 and delta2, gcd2.
The original DFA is SC sync with EXACT ordinary rt13<square16.
But U's EXACT minimum extension cost is6>5. This U is the only
two-point seed supplied by the final singular original letter, so
the issue is not confined to an irrelevant arbitrary subset.

Independent positive-cost Bellman equations cover ALL32 subset vertices
for the extension-to-size>2 target problem, and a literal length6 word
attains it. A separate ALL32 ordinary-image distance certificate gives
rt13 and a matching original reset. The obstruction is finite and is
not a Cerny counterexample or a refutation of amortized growth.

In fact the independently reconstructed optimal reset is

    a b^3 a b a b^3 a b a,

of length13. Read its preimages backward from {1}: the initial a gives
{0,1} at cost1; the next growth factor a b^3 a b costs6 and gives
{0,1,2}; then a b costs2 and gives{0,1,3,4}; finally a b^3 costs4
and gives Q. The compatible positive growth costs are therefore

    1 + 6 + 2 + 4 = 13.

The first stage exceeds n, while later stages compensate. A universal
cap on each stage is false; a bound on one compatible sum is still
possible and still OPEN in general.

<a id="direct-attack-coprime-fixed-root-refinement--independent-finite-scope"></a>
## Independent finite scope

398 retained inputs:ALL348 coprime binary pairs n2..5, plus50 sampled
nonadjacent coprime SC inputs n6..10. Independent checks certify293
SC inputs,207 nonadjacent,127 multicycle-b inputs,ALL26762 proper-subset
witnesses,1316620 literal particle/letter controls,32 counter extension
and52 ordinary Bellman edges, and eight rejected corruptions.

The checker imports no generator or shortest-path solver. It reuses
ONLY the preceding independent literal checker routines for paid cycle
descent, then independently checks coprime hypotheses, complete finite
pair coverage, sample counts, original-label words, compatible resets
and both counter Bellman systems. Its deletion-corruption self-test
initially caught a missing sample-count assertion; the assertion was
added and all eight corruptions now fail. These are finite
**COMPUTATIONALLY VERIFIED** controls. The arbitrary-n theorem is
paper, not a finite extrapolation or a FORMALLY VERIFIED statement.

Research should now confront compatibility and amortized costs in
noncoprime or moving-root cases, rather than repeating the proven
coprime routing or the two refuted universal n-extension shortcuts.

## Root displacement

[Coprime root displacement, and a necessary amortized boundary](#direct-attack-coprime-fixed-root-refinement) weakens the preceding adjacency
condition to coprime displacement on the SAME original b-cycle, using
a cyclic sign-sum argument and the same paid preparation. This is
PROVED paper for arbitrary n/alphabet in its class, without novelty
or formal claim. Full fixed-root n-extensibility without coprimality
is REFUTED at SC sync n5 even on the only two-point seed: extension6>5,
ordinary rt13<16. Its compatible growth costs1+6+2+4 explicitly
illustrate compensation, leaving the universal amortized sum OPEN.

[A paid n-extension theorem for a fixed common defect root](thm-fixed-root.md#direct-attack-fixed-root-cycle-extension) supplies an elementary ORIGINAL-cost
cycle-routing n-extension proof under explicit fixed-common-root and
root-cycle-preserving permutation hypotheses, yielding ONE compatible
square reset for arbitrary n/alphabet in that class. The initial
two-point seed and n-extension square arithmetic use the standard
extension framework in
[Volkov2022, Section3.4](https://www.mathnet.ru/php/getFT.phtml?jrnid=rm&paperid=10005&what=fullteng).
The routing proof is written directly here; no source is asserted to
contain precisely this statement, no novelty is claimed, priority OPEN.
It is broader than the previous fixed-transposition trial and does not
require an original one-cluster letter or almost-circular product.
The fixed-root condition cannot simply be dropped: an independently
certified n4 almost-circular example has minimum extension6>4, while
ordinary rt9. The full A(1)!=1 class and general Cerny remain OPEN.

## Seed costs

<a id="direct-attack-research-continuation-134"></a>
<a id="direct-attack-research-continuation-134--coprime-routing-and-the-unavoidable-over-budget-seed"></a>
## Coprime routing and the unavoidable over-budget seed

Date:2026-10-02. Starting HEAD96929da (the fixed-root routing checkpoint).
Goal ACTIVE, general Cerny OPEN, frozen168ffff unchanged, ONLY
direct_attack edited.
Research continued after the fixed-root square theorem was committed.
The all-n/alphabet theorem survives weakening b(r)=s to coprime
displacement on the same original root cycle. On a mixed cyclic
Boolean pattern, the delta-shift differences sum to0 and cannot all
vanish when gcd(delta,p)=1. A positive difference supplies the actual
growth factor f b^k, cost<=p. Preparation still pays each non-root
cycle once, <=n-p. Thus the size2/cost1 seed and n-2 factors<=n give
ONE compatible square reset. PROVED paper, no novelty/formal claim.

An immediate counterattack rejects removal of coprimality: the FIRST
accepted relevant n5 random proposal is a=[1,1,3,2,4],b=[4,2,0,3,1].
Its fixed root1 is at displacement2 on root cycle(0,4,1,2), gcd2.
SC sync is exact; ordinary rt13<16. But the unavoidable inverse seed
{0,1} needs EXACT6>5 for its first extension. Dropping coprimality is
REFUTED for n-extensibility, not for Cerny or amortized growth. The
optimal original reset gives compatible inverse-growth costs1+6+2+4.

Finite independent scope:398 inputs,ALL348 coprime binary pairs n2..5,
plus50 sampled nonadjacent SC cases n6..10;293 SC/207 nonadjacent/127
multicycle-b inputs,26762 ALL proper-subset witnesses,1316620 literal
particle/letter controls,ALL32 counter extension distances/32 Bellman
edges and ordinary distances/52 edges. Eight corruptions rejected.
The first deletion-corruption test caught a missing sample-count
assertion; it was repaired before sealing, and all eight now fail.
The checker imports no generator or shortest-path solver, reusing ONLY
the preceding independent literal-checker routines for cycle charges.
These finite upper witnesses and exact counter costs are COMPUTATIONALLY
VERIFIED; arbitrary-n statements remain PROVED paper, not formal.

All data/captures replay deterministically and the prior capture prefix,
eight native hashes and exact Git/manifest coverage are sealed. Research
must continue on compatible amortized growth or a different general
route. Local maxcost n is already false on a required seed, so it cannot
be reused as an unstated assumption in a general proof. General Cerny OPEN.
