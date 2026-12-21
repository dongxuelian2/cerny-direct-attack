---
id: C-OVERLAP-FAMILY
status: computer-assisted
statement: "For the specified restricted overlap family at n=7,8,9, none of 1,536, 110,640 and 8,040,000 retained actual subset tests attains n−1. This gives no general disjointness inference."
requires: [L-JOINT-ORBITS]
---

# Restricted overlap-family control

[Route](main-entrances.md) · Uses [L-JOINT-ORBITS](lem-joint-orbits.md)

**Scope.** This local argument records an intermediate restriction. The full $(13,9,1)$ calculation is in [the entrance audit](thm-eleven-audit.md). For all codimension-four parameters see [the final bound](thm-four-exact.md).

<a id="problem4-joint-fiber-orbits--restricted-overlap-family-control"></a>

The subsequent [Excluding the B2 / four-point second entrance](lem-b2-four.md#problem4-b2-four-point-second-exclusion) excludes binary
b2_mixed_c12, B={0,4}, C={0,1,2,5}, by a complete symbolic third-preimage
reduction and an explicit outside-H pair or backward-closed set. Its
independent audit is small_first_third_audit.json. The B1/B2 third
admission has 235 geometric orbits and retains all additional Boolean
fibers; 182 typed binary orbits and 965 letter pairs are necessary
admissions before this new joint exclusion. There remain 28 binary /
43 unrestricted joint records. Binary equality now requires |B|<=2 and
|C|<=3. Both extrema remain [11,12]; no full transition-table search
or alphabet separation is claimed.

probe_fiber_overlap.cpp separately exhausts a binary rank-one-defect /
permutation family with protected point 0, B={1,2}, C={2,3}, all external
permutations, and every actual reachable five-set meeting both fibers
once. The complete scans at n=7,8,9 inspect respectively 2,304, 57,600,
and 2,073,600 labelled row assignments, with 1,536, 110,640, and 8,040,000
retained actual subset tests. None attains n-1 in this restricted family.
check_fiber_overlap_probe.py independently re-enumerates the entire n=7
family using literal sets and ordinary BFS; a sanitized native n=7 run
also agrees. The n=8,9 totals are checked against the assignment formula,
not independently re-enumerated. fiber_overlap_probe_audit.json records
the scopes. These scans prove neither general disjointness of B,C nor
an upper bound on F.

The later [Singleton first entrance and a covered second entrance](lem-covered-second.md#problem4-binary-singleton-first-second-cover) excludes binary
b1_out_c6 and b1_in_c5. Its general quotient/affine proof shows that
for s>=6, singleton B and |C|>=3, a one-new-point D forces the
C-merging letter to have an outside-C collision; consequently C cannot
cover P3. In the second joint case the two-point protected-set bound
makes b isolated in P6, so all usable H-cover endpoints are in C.
The proof additionally excludes b1_out_c5_third1 with singleton D={2}.
There remain 26 binary / 43 unrestricted joint records. The unmodified
small-first inventory retains all original records; after proved joint
and third-profile exclusions it has 173 residual typed third orbits
and 942 letter-profile pairs. These are necessary admissions, not
numbers of automata. Both extrema remain [11,12]. Independent finite
controls are in singleton_first_second_cover_audit.json; the universal
statement is proved symbolically, not inferred from k<=5 or solver data.

[Excluding third entrances with sole new point 2 in the B1/C3 mixed case](calc-mixed-new-two.md#problem4-b1-mixed-c3-new-point-2-exclusion) subsequently excludes four third
profiles in the remaining b1_out_c5 joint: {0,2},{2,5},{0,1,2},{0,2,5}.
Its complete kernel and twelve-case core proof uses short outside-H pairs,
strong-connectivity obstructions or backward-closed kernel graphs. The
independent audit retains all ordinary output choices and additionally
checks complete small literal row families. The remaining mixed D shapes
are {6},{0,6},{2,6},{0,1,6},{0,2,6},{0,1,2,6}, using the original D-point
normalization rather than the extra-kernel partner label of the proof.
There are now 169 residual binary typed third orbits and 930 profile pairs.
No further original joint record is removed: joint cases stay 26 binary /
43 unrestricted, and both extrema stay [11,12]. No full thirteen-state
row enumeration or numerical alphabet separation is asserted.

[Excluding the remaining singleton third entrance in B1/C3 mixed](calc-mixed-singleton.md#problem4-b1-mixed-c3-singleton-exclusion) then excludes the singleton D={6}
profile in b1_out_c5. A missing or permuted E output gives a backward-
closed kernel graph, and the remaining R permutations give an outside
pair in at most three steps or an incoming-self-loop obstruction.
Its independent partition/permutation/closure checks and full small
literal row control do not infer a thirteen-state bound from finite data.
B1/C3 mixed now retains {0,6},{2,6},{0,1,6},{0,2,6},{0,1,2,6}; the
original label 6 is the D point, distinct from the kernel partner q=7
in this proof. Residual binary typed third orbits/pairs number 168/927.
Joint records stay 26/43 and both extrema stay [11,12].

[Excluding one-new-point overlapping third entrances in B1/C3 mixed](calc-mixed-overlap.md#problem4-b1-mixed-c3-one-new6-exclusion) additionally excludes D={0,6} and
{0,1,6}. It distinguishes the kernel partner q=6 from q different from
6. The latter has an incoming-transition obstruction after explicit
short pair words; the former has a complete 26-case core cover by
short words, incoming-self-loop obstructions and backward-closed
kernel graphs. Independent complete kernel/output/core checks and
small literal row families support the symbolic proof, retaining every
unspecified ordinary output. Remaining B1/C3 mixed D shapes are now
{2,6},{0,2,6},{0,1,2,6}; these have two new points relative to C and
are not covered by the one-new-point outside-kernel proposition.
Residual binary typed third orbits/pairs number 166/921. No whole
joint record is newly removed, so joint records stay 26/43 and both
extrema remain [11,12]. The accepted paper/release remain unchanged.

[Four-point third entrance in the B1/C3 mixed joint](calc-mixed-four.md#problem4-b1-mixed-c3-four-point-third-exclusion) then excludes D={0,1,2,6}
in B1/C3 mixed. Its kernel cover includes the possible pair combination
01+26, rather than imposing a one-pair kernel prematurely. Output
predecessor counts reduce to twelve core maps, discharged by explicit
outside/protected pair words, incoming-transition obstructions and
backward-closed graphs. The proof allows L injective outside C and
retains every ordinary permutation. Its independent complete kernels,
universal graph checks and normalized row controls do not extrapolate
from small-state data. B1/C3 mixed retains only {2,6},{0,2,6}. Residual
binary typed third orbits/pairs number 165/918; joint cases remain
26/43 and both extrema stay [11,12]. No new F value or numerical
alphabet separation is established; the accepted release is unchanged.

[The three-point overlapping third entrance in B1/C3 mixed](calc-mixed-three.md#problem4-b1-mixed-c3-three-point-third-exclusion) subsequently excludes the
overlapping D={0,2,6}. The complete thirty-pattern kernel cover retains
singular and injective ordinary rows. Eight core maps are exhausted
by short pair words, backward-closed graphs or actual nine-set count
forms; the count proof includes every ordinary permutation and a
separate five-cycle average. Independent universal graph/count checks
and full normalized small row controls support the symbolic proof,
without extrapolating from smaller subset sizes. B1/C3 mixed retains
only disjoint D={2,6}, with fourteen typed letter pairs. Residual binary
typed third orbits/pairs number 164/915; original joint counts stay
26/43 and both extrema stay [11,12]. No new F value or numerical
alphabet separation is established, and the accepted release is unchanged.

[A common singleton fourth entrance in the disjoint B1/C3/D2 profile](lem-disjoint-fourth.md#problem4-b1-mixed-c3-fourth-entrance-reduction) next treats disjoint D={2,6}
in B1/C3 mixed. The equality flag and strong connectivity force a
common fourth fiber E={j} union U with U subset H. All 48 labelled
possibilities have six orbits. Two have no disjoint row supplier;
exact K6 rank constraints and actual-image counts exclude the three
remaining nonsingleton shapes. Thus E is singleton. Its full fourth
fields still have 41 admitted pairs covering all fourteen earlier
profiles. No entire third/joint orbit or F value is determined by
this reduction. Binary third counts stay 164/915, joint counts stay
26/43, and both extrema remain [11,12]. Ordinary permutations are
retained throughout the symbolic proof. Independent rank, Boolean
fiber, single-letter thirteen-state count and smaller row controls
support it; none is a full thirteen-state transition-table scan.

[Excluding the singleton fourth entrance in disjoint B1/C3/D2](calc-disjoint-singleton.md#problem4-b1-mixed-c3-singleton-fourth-exclusion) then excludes all41 remaining
singleton-fourth pairs in disjoint D={2,6}. Its full555 kernel-pair
cover gives an inverse-closed C-triangle/D-pair graph, explicit short
outside/protected pair witnesses, or actual-image count/reachability
contradictions. The final hole argument uses only E counts through
seven and D counts through eight. Every ordinary permutation remains
free. Independent complete kernel/graph checks, smaller row controls
and thirteen-state hole-port controls support the symbolic proof.
Together with all ten earlier D exclusions this removes the entire
binary joint b1_out_c5. The original joint inventory is intact: binary
remaining25 /unrestricted43; third admission retains163 binary typed
orbits /901 earlier pairs. All singleton-B/three-point-C joints are
now excluded, so |B|=1 implies |C|<=2 for binary equality at(13,9,1).
Neither extremum is determined: both remain[11,12]. No numerical
alphabet separation is established; the article/release are unchanged.

[Singleton B and a two-point C completing the H-cover](calc-b0-c12.md#problem4-b1-c2-h-cover-exclusion) next excludes binary joint b1_in_c4,
B={0},C={1,2}, across both D={4},{1,4} and all17 earlier pairs.
Protected0 makes the H-cover an actual C-cover of P5, forcing outside-C
injectivity. Short protected/outside pair witnesses, incoming obstructions
and a backward-closed one-edge graph exhaust the complete551 kernel-pair
cover. Every ordinary permutation and injection remains free; no C3
kernel budget is imported. Independent complete smaller rows and all
individual thirteen-state ordinary output systems support the proof.
Binary remaining joint cases24 /unrestricted43; third admission161/884.
Both extrema remain[11,12]. No numerical alphabet separation or complete
answer is asserted; the manuscript/release remain unchanged.

[A compression-bound floor for short-pair covers](lem-cover-floor.md#problem4-compression-cover-floor) next excludes the entire b1_in_c2 joint
for every finite alphabet: protected singleton B={0},C={1} strip
two H points from the P5 cover, contradicting the known three-step
compression bound for an (n-1)-set. This is a corollary of the existing
Frankl--Pin theorem, not a new upper-bound theorem. Exact one-count
image intersections also exclude eight further third-profile geometries
for every alphabet, using P4 at the correct depth. All1,482 labelled
D choices in the intact235 B1/B2 inventory are checked; B3 is outside
that inventory. Additional Boolean fibers remain allowed.
Joint remaining counts are23 binary /42 unrestricted, not a numerical
alphabet separation. Binary third admission is152/784. Both extrema
stay[11,12]; the article/release are unchanged and full work is incomplete.

## Verification sources

- [probe_fiber_overlap.cpp](../scripts/problem4/probe_fiber_overlap.cpp)
- [check_fiber_overlap_probe.py](../scripts/problem4/check_fiber_overlap_probe.py)
