---
id: T-POSITIVE-DEFECTS
status: proved
statement: "In a synchronizing n≥2 DFA let D(w)=[Q]P_w−[Q]. If each singular f has α_f D(f)+Σ_g β_fg D(fg)=0 for α_f>0, β_fg≥0 on original letters, all nontrivial sets extend within n letters and rt≤1+n(n−M), M the largest letter fiber."
requires: [D-ACTIONS]
---

# Positive original-letter defect balance gives a compatible square reset

[Route](main-stationarity.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-original-letter-defect-reversal"></a>
<a id="direct-attack-original-letter-defect-reversal--positive-original-letter-defect-balance-gives-a-compatible-square-reset"></a>

Date:2026-10-02. **PROVED (paper), arbitrary n>=2 and alphabet under
the stated row condition.** No novelty or FORMALLY VERIFIED claim;
priority OPEN. General Cerny remains **OPEN**. All word costs below
are ORIGINAL letter counts, with right actions and P_(fg)=P_f P_g.

<a id="direct-attack-original-letter-defect-reversal--the-broader-positive-weighted-criterion"></a>
## The broader positive weighted criterion

Write D(w)=[Q]P_w-[Q]. For EACH original nonpermutation letter f,
require a positive integer alpha_f and nonnegative integers beta_(f,g),
g ranging over ORIGINAL letters, such that

    alpha_f D(f) + sum_g beta_(f,g) D(f g) = 0.                (B1)

Then every proper nonempty subset extends in ORIGINAL cost<=n.
If M=max_(f,q) c_f(q), one compatible reset costs

    rt <= 1+n(n-M) <= (n-1)^2.

There are no fixed-root, collision-kernel, rank-one, permutation-group,
separate SC or permutation-corrector assumptions. The weights may differ
for different f. In particular, columns with in-degree>2 are permitted.
This is a sufficient explicit balancing condition, not a universal claim.
Rational feasibility can be tested by linear programming after normalizing
alpha_f=1; clearing denominators gives the stated integer certificate.
The retained checker verifies GIVEN integer certificates exactly, without
an LP solver. No existence certificate is guessed from floating point.

For the proof, take the shortest nonzero change w=f v as derived below,
with |w|<=n-1 and |U v^-1|=|U|=k. If its change delta is positive,
w works. Otherwise apply(B1) to P_v[U]^T. It gives

    alpha_f delta + sum_g beta_(f,g)(|U(f g v)^-1|-k)=0.

Since alpha_f delta<0, at leastONE positive-weight term is positive.
Choose that actual original g. The literal word f g v extends U and
costs at mostn. OnlyONE g is applied, not a probabilistic mixture or
an uncharged word. The intervening set need not be cardinality-monotone.

A synchronizing n>=2 input has a nonpermutation letter. The pigeonhole
principle gives M>=2. Start with the singleton having M preimages under
the attaining original letter, at costONE. At mostn-M positive growth
stages of cost<=n complete ONE compatible reset. This proves the bound.
Every hypothetical Cerny counterexample must fail(B1) at some original
singular letter. Neither positive-weight availability nor universal
one-step balancing has been assumed for an arbitrary automaton.

If the balanced terms use actual suffix WORDS u of length<=K rather
than original letters g, the same proof pays K and gives extension
<=n-1+K and reset<=1+(n-M)(n-1+K). On ordinary Cerny the minimum
possible maximum balancing-suffix cost is n-1: the earlier
[A short stationary mixture cannot use singular words in Cerny automata](thm-cerny-stationarity.md#direct-attack-singular-stationary-word-cost) proves singular stationary support
needs maximum total word cost n, while the actual prefix words
a b^j,0<=j<n, attain it. This is a REUSE of that proved result, not a
new stationarity search. Weighted balancing is cheaper there than one
exact opposite, but the generic escape-plus-suffix bound still costs
2n-2 per stage and does not recover the known square by itself.

<a id="direct-attack-original-letter-defect-reversal--exact-reversal-corollary-and-its-explicit-paid-proof"></a>
## Exact-reversal corollary and its explicit paid proof

Let A=(Q,Sigma) be a complete synchronizing DFA, |Q|=n. Write
c_f=[Q]P_f for the ORIGINAL letter f's column in-degree row.
For EVERY nonpermutation original letter f, require an ORIGINAL
letter g_f satisfying

    c_f + c_(f g_f) = 2[Q].                                  (R1)

Different f may have different correcting letters. They need not be
permutations, inverses or group elements. No common fixed root, collision
kernel, level, transitive permutation group or separate SC assumption
is imposed. Permutation original letters need no correction.

Then EVERY proper nonempty U has a literal extending word of length<=n.
There is ONE compatible reset of length<=1+n(n-2)=(n-1)^2.
Growth may exceedONE. The general theorem concerns cardinality at
macro boundaries; when the correcting letters are permutations, the
construction can keep cardinality nondecreasing at every literal letter.

This is the alpha=1/beta_(f,g_f)=1 special case of(B1).
Condition(R1) is directly checkable from the original transition rows,
in O(|Sigma|^2 n) integer operations. It is a sufficient structural
criterion, not a claim that every synchronizing automaton satisfies it.
Any hypothetical Cerny counterexample must have some original singular
letter with no such original one-letter corrector.

<a id="direct-attack-original-letter-defect-reversal--a-short-nonzero-change-without-assuming-its-sign"></a>
## A short nonzero change, without assuming its sign

For proper nonempty U, k=|U|, use the NONZERO centered column
x=n[U]^T-k[Q]^T. Put V_j=span{P_w x:|w|<=j}. Initially
dim V_0=1 and [Q]x=0. If V_j=V_(j+1), every original-letter operator
preserves V_j, so the chain stabilizes permanently.

A reset w has |U w^-1| either0 or n, and hence
[Q]P_w x=n(|U w^-1|-k)!=0. Thus the full orbit is not contained in
the(n-1)-dimensional hyperplane [Q]^perp. If every word of length<=n-1
had zero change, V_0,...,V_(n-1) would all be in that hyperplane.
No equality could occur, or the full orbit would remain there. The
n-1 strict dimension increases starting from1 would give dimension>=n,
a contradiction. Therefore SOME cardinality-changing word has cost<=n-1.

This is the usual orbit-chain escape mechanism, attributed to
[Steinberg2010, Lemma6](https://arxiv.org/pdf/0910.0410).
The argument is restated here to make its SIGN and cost scope explicit:
in a general synchronizing DFA the short change can be NEGATIVE.

Choose a SHORTEST nonzero-change word w=f v, |w|<=n-1. Every shorter
suffix has zero change. In particular V=U v^-1 has |V|=k, and the
inverse processing of v remains at size k. The leading f cannot be
a permutation. Set delta=|U w^-1|-k !=0.

<a id="direct-attack-original-letter-defect-reversal--pay-the-correcting-letter-and-flip-the-sign"></a>
## Pay the correcting letter and flip the sign

If delta>0, w already extends U at cost<=n-1. If delta<0, use the
actual original word

    f g_f v,

of length |w|+1<=n. Condition(R1) gives

    |U(f g_f v)^-1|-k
      = (2[Q]-[Q]P_f) P_v [U]^T-k
      = 2k-(k+delta)-k
      = -delta >0.

The order is essential: g_f is inserted BETWEEN f and the existing
suffix v. It is not applied as a free transposition of coordinates.
The preparatory suffix is the SAME actual word. If g_f is a permutation,
the suffix and g_f's preimage preserve cardinality, then f gives growth.
For a singular g_f, intermediate shrinkage is permitted; the final
preimage calculation still proves literal positive growth at cost<=n.

<a id="direct-attack-original-letter-defect-reversal--the-seed-and-one-compatible-reset"></a>
## The seed and one compatible reset

Condition(R1) and nonnegative in-degrees imply c_f(q)<=2 for everyq.
A nonpermutation f must have some double column: otherwise all counts
are<=1 and their sum n would force a permutation. Therefore a singleton
{q} with c_f(q)=2 has a sizeTWO preimage under f at costONE.

Starting from that actual two-point preimage, repeatedly extend the
CURRENT subset by the paid word just proved. Sizes strictly increase,
so at mostn-2 stages are needed. Prepend each extending word to the
accumulated original word. Its preimage of the SAME singleton becomes
Q, proving a compatible reset, not a sum of unrelated optimal stages.
Total cost<=1+n(n-2). No independent final-pair or initialization
cost is omitted.

The full proof also gives a paid-word variant. If every original singular
f has an actual correcting WORD u_f of length<=K, K>=1, with
c_f+c_(f u_f)=2[Q], then every proper U extends in cost<=n-1+K,
and one reset costs<=1+(n-2)(n-1+K). Every corrector letter is paid.

<a id="direct-attack-original-letter-defect-reversal--a-previously-retained-sharp-boundary-at-correcting-costtwo"></a>
## A previously retained sharp boundary at correcting costTWO

Reuse the already certified fixed-root n5 rows

    a=[1,1,3,2,4], b=[4,2,0,3,1], U={0,1}.

Here c_a+c_(a b^2)=2[Q], but NEITHER original a nor original b is
a one-letter corrector for a. The short NEGATIVE change word a b a b
costs4=n-1. Inserting the actual b^2 gives a b^3 a b, which extends
U at cost6=n-1+2. The existing ALL32-state positive-cost Bellman
certificate proves no extension of U costs less. Thus a cost2
correcting WORD cannot be silently substituted into(R1) at costONE.
No new search or rediscovery is claimed for this counterexample.

## Positive reversal

<a id="direct-attack-research-continuation-137"></a>
<a id="direct-attack-research-continuation-137--positive-original-letter-reversal-criterion-after-the-product-obstruction"></a>
## Positive original-letter reversal criterion after the product obstruction

Date:2026-10-02. Start HEAD844c223. General Cerny OPEN.
Research continued after committing the all-d backtracking tradeoff.

The final positive result is the BROADER weighted criterion(B1): for
each original singular f, alpha_f>0 and beta_(f,g)>=0 balance
alpha_f D(f)+sum_g beta_(f,g)D(fg)=0 using ORIGINAL letters g.
The paid sign-repair argument still gives n-extension, and maximum
column in-degree M supplies a cost1/sizeM seed: rt<=1+n(n-M)<=square.
No rank cap is required. Exact row reversal below is a corollary.
Five high-indegree/all-original-multicluster controls n4..64 pass(B1)
even though exact row reversal is impossible at ANY cost. Their given
integer weights are independently checked, without an LP solver.

An ORIGINAL row identity c_f+c_(f g)=2Q, with one original correcting
letter for EACH singular original f, closes a square subclass at every
n/alphabet. The usual centered-column orbit chain gives a SHORT nonzero
cardinality change within n-1; if its sign is negative, inserting the
paid correcting letter between f and its existing suffix flips it.
Every proper subset extends<=n; c_f<=2 provides a size2/cost1 seed;
one compatible chain costs<=square. This removes fixed-root/kernel,
rank-one, transitive-group, separate SC and permutation-corrector
assumptions UNDER the explicit row condition. PROVED paper, not formal;
no novelty/priority claim. The escape ingredient is Steinberg2010 Lemma6.

Self-attack retains the existing n5 cost2 corrector b^2: its unavoidable
seed needs extension6, exactly n-1+2. No old failure search is repeated.
A new ALL-n metric on ordinary Cerny proves minimum row-reversing suffix
cost2n-3 by an omitted/doubled-index gap count, with actual
(b a)^(n-2)b attainment. The original-family reset threshold is not new.
The class criterion thus cannot be claimed universal; in-degree>=3
also makes such row reversal impossible at ANY cost.

Independent checker:430 inputs/388 complete canonical binary n2..5,
309SYNC/37 multidefect/133 all-original-multicluster,18780 subset words
(9403 negative flips),319898 pair Bellman edges,481632 literal controls;
32 old-counter Bellman edges. Nineteen complete retained Cerny rank-one
row graphs through n257 have89140 edges/38639553 weighted controls.
TEN corruptions are rejected, including a Cerny reversal potential.
No generator/solver imports. All-n proofs are paper; no new Lean claim.

 Eight
native build hashes and the unchanged earlier Lean compiler/source
hashes are checked; deterministic regeneration and Git/manifest exact
coverage are sealed. Frozen168ffff is unchanged outside direct_attack.

The general proof remains unfinished. A state-minimal hypothetical
counterexample must evade this explicit positive one-step balance criterion,
as well as the prior original-one-cluster and proved congruence tests.
No unconditional improved n-only upper bound, full proof, independent
human audit or complete Cerny counterexample has been obtained.
