---
id: T-THREE-UPPER
status: proved
statement: "In any strongly connected synchronizing complete DFA with n≥6, every (n−3)-set compresses in at most nine letters regardless of reachability."
requires: [L-TIGHT-TYPES, L-THREE-DOMAIN-RANKS, L-TRIANGLE-EXIT, L-CLOSED-T-EXIT, L-EARLY-PATH-TWO, L-EARLY-PATH-THREE, L-EARLY-TRIANGLE, L-EARLY-DISJOINT, L-EARLY-CROSSING, L-EARLY-KERNEL, L-EARLY-TAIL, L-THREE-MATCHING]
---

# Uniform codimension-three compression bound

[Route](main-low-defect.md) · Uses [L-TIGHT-TYPES](lem-tight-types.md), [L-THREE-DOMAIN-RANKS](lem-three-domain-ranks.md), [L-TRIANGLE-EXIT](lem-triangle-exit.md), [L-CLOSED-T-EXIT](lem-closed-t-exit.md), [L-EARLY-PATH-TWO](lem-early-path-two.md), [L-EARLY-PATH-THREE](lem-early-path-three.md), [L-EARLY-TRIANGLE](lem-early-triangle.md), [L-EARLY-DISJOINT](lem-early-disjoint.md), [L-EARLY-CROSSING](lem-early-crossing.md), [L-EARLY-KERNEL](lem-early-kernel.md), [L-EARLY-TAIL](lem-early-tail.md), [L-THREE-MATCHING](lem-three-matching.md)

<a id="problem4-codimension-three-upper-proof"></a>
<a id="problem4-codimension-three-upper-proof--uniform-codimension-three-compression-bound"></a>

**Theorem.** In every strongly connected synchronizing complete automaton
with n>=6 states, every (n-3)-subset admits a compressing word of length
at most nine. The alphabet is any finite alphabet; the subset need not
be a reachable image.

The upper bound now has a paper proof: the symbolic classifications below
combine with [trajectory-rank and image-family arguments](lem-prefix-growth.md#problem4-paper-dependency-reductions).
The former finite action projections are retained as independent controls,
not required proof steps. The n>=6 hypothesis remains essential for pure compression.

<a id="problem4-codimension-three-upper-proof--reduction-to-nine-ordered-early-pair-types"></a>
## Reduction to nine ordered early-pair types

The Frankl--Pin compression bound gives ten. Suppose some (n-3)-set
has shortest compression length ten. For h>=1 let P_h contain every
unordered distinct-state pair merging within h original letters.
The refinement of Kisielewicz, Kowalski and Szykuła, CIAA 2016 Theorem 1,
gives compression length at most 10-p(P_h)+h, where p is the longest
(n-3)-subset Frankl--Pin sequence over P_h.

Any q<=4 distinct pairs admit a sequence of length q. Index them
E_0,...,E_(q-1). Choose three holes for its ith subset outside E_i,
hitting an endpoint outside E_i of each later pair E_j, j>i. There
are at most q-i-1<=3 required endpoints, and n-2>=3 available states.
Fill to three holes. Thus E_i is in its own subset and is absent from
every earlier subset, exactly the standard Frankl--Pin convention.
Consequently |P_h|<=h for h=1,2,3. A nonempty synchronizing alphabet
has P1 nonempty. The recurrence adding all letter-preimages of P_h
grows strictly until every pair is present: a plateau is a fixed point
and would contradict synchronization. Since n>=6, it cannot exhaust
all pairs by depth three. Hence |P_h|=h for h=1,2,3.

Write P_h={E1,...,Eh}, E1=01. Each letter is a permutation or has rank
n-1 and common kernel 01. Every two-point inverse image of E1 belongs
to {E1,E2}; every such inverse image of E2 belongs to {E1,E2,E3}.
[Necessary early-pair types for tight compression](lem-tight-types.md#problem4-early-pair-types) proves that the following nine types exhaust all
ordered triples up to simultaneous state relabeling.

<a id="problem4-codimension-three-upper-proof--common-image-and-exit-argument"></a>
## Common image and exit argument

Let H be the three-hole covers of P3. Every image of the initial subset
reached by depth six is uncompressed and has holes in H, or a P3 word
of at most three letters would give compression by depth nine. Let
R_i be the distinct images reached by depth i. These grow strictly
until compression: a plateau is invariant under all letters and cannot
be reset. Thus |R_i|>=i+1 through depth nine.

A domain D defined by H-preservation under test words of length at
most L contains R_(6-L). The original classifications identify the domains
listed in the table below. Low-rank domains contradict trajectory growth;
five-cycle and four-row domains prohibit an entrance from their common
outside set; the closed-T domain has displayed actual exit words.
The remaining symbolic counts and invariant-family arguments are unchanged.
All word-length budgets and the special n=5 boundary are proved in
[the replacement lemmas](lem-prefix-growth.md#problem4-paper-dependency-reductions).
The old action-profile and distance-vector calculations in the detailed
case sections are now independent controls rather than proof dependencies.

<a id="problem4-codimension-three-upper-proof--complete-case-table"></a>
## Complete case table

The cited case notes supply the symbolic letter classifications and test domains.
The following paper arguments replace every formerly enumerated action/distance
step; their full details and row families are in
[the paper replacements](lem-prefix-growth.md#problem4-paper-dependency-reductions).

| type | E2 | E3 | paper exclusion |
|---|---|---|---|
| 0 | 02 | 12 | Original Case A/B1 counts; four-row common-entry argument for B2; rank at most four for Case C. |
| 1 | 02 | 03 | Original no-incoming-edge argument at state 0. |
| 2 | 02 | 13 | Five-cycle common-entry argument; original singular-domain counts and two immediate exits. |
| 3 | 02 | 23 | Five-cycle common-entry argument; literal T,TT,ff,f exits from the closed-T domain; original no-T counts. |
| 4 | 02 | 34 | Both six-row domains have rank at most four. In fact this type forces compression by eight. |
| 5 | 23 | 02 | Original inverse-pair disjointness / additional forbidden pair argument. |
| 6 | 23 | 04 | Five-cycle common-entry argument for closed II; original orientation-I and mixing-II counts. |
| 7 | 23 | 24 | All six-row domains and C_A,C_V,D_w have rank at most four; C_T is a five-cycle domain. Original breaker counts complete the reduction. |
| 8 | 23 | 45 | The matching family has rank at most four and contains no reset row in its span. Compression is at most seven. |

All cases contradict compression length ten. This proves the theorem.
Binary complete covers at n=11,12,13 are independent historical checks,
not a necessary step of this uniform upper proof.

<a id="problem4-codimension-three-upper-proof--exact-reachable-image-consequence-and-its-limits"></a>
## Exact reachable-image consequence and its limits

For n>=10 and 1<=r<=n-5, [A uniform lower bound at codimension three](thm-three-lower.md#problem4-codimension-three-proof) provides binary,
strongly connected, synchronizing witnesses with a reachable (n-3)-image
and local value min(n-r,9). For r=n-4 the first-face theorem provides
the same equality. For 5<=n<=9 every parameter is covered by a literal
binary witness in formula_certificates.json, independently checked by
ordinary subset BFS and original-letter reaching/reset/attaining words.
Since n-r<=8 there, its value U equals min(n-r,9).

Therefore for every n>=5 and 1<=r<n-3,

    F_bin(n,n-3,r) = F(n,n-3,r) = min(n-r,9).

For every n>=11 and 1<=r<=n-10 the conjectured value U is ten, whereas
both maxima are nine. This refutes the proposed formula under the full
binary requirements and for arbitrary finite alphabets. It gives a
partial answer to Open Problem 4; parameters with n-s>=4 are not all
determined. No alphabet separation, priority guarantee or all-parameter
replacement formula follows from this proof.

The hypothesis n>=6 in the compression theorem is necessary for the
five-state-invariant-set arguments. A reachable pair in the strongly
connected synchronizing five-state example in [Path early-type-3 exclusion at codimension three](lem-early-path-three.md#problem4-path3-early-exclusion)
has shortest compression ten. Its avoid-or-compress value is bounded
by n-r<=4, so it does not contradict the exact local maximum above.
