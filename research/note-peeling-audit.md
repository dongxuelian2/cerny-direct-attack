---
id: N-PEELING-AUDIT
status: blocked
statement: "The withdrawn historical short-pair searches lack a complete coverage argument. Peeling, the K₄ exclusion and the sixth-layer cover reduction survive independently."
requires: [L-PEELING, T-FOUR-K4, T-SIXTH-LAYER]
---

# Problem 4 continuation: verified results and remaining scope

[Route](main-entrances.md) · Uses [L-PEELING](lem-peeling.md), [T-FOUR-K4](thm-four-k4.md), [T-SIXTH-LAYER](thm-sixth-layer.md)

<a id="problem4-problem4-continuation-audit"></a>
<a id="problem4-problem4-continuation-audit--problem-4-continuation-verified-results-and-remaining-scope"></a>

10 October 2026. Continued at the user's request, then prepared for GitHub
synchronization. Source baseline: `d57a2077e19932ff69bea9307b69110678e213de`.
AI/tool assistance: Codex supplied mathematical derivation, source inspection,
independent enumeration, and implementation; no external researcher review
or formal-kernel verification of the new arguments is claimed. Coordination:
[issue 2](https://github.com/dongxuelian2/cerny-direct-attack/issues/2).

At the date of this historical entry, both extrema still lay in [11,12].
The later [full fiber-flag exclusion](thm-full-flag.md#problem4-full-fiber-flag) determines both
to be eleven. The original pruning withdrawals and limits on local arguments are recorded here.

<a id="problem4-problem4-continuation-audit--results-now-supported"></a>
## Results now supported

- [Peeling, short-pair caps, rank transfer, and K4 exclusion](lem-peeling.md#problem4-problem4-short-pair-peeling):
  written uniform proofs, with supporting finite controls indexed separately.
  In particular |P_h|<=h+3 for 1<=h<=7 under codimension-four compression
  at least twelve, and P3=K4 is impossible for n>=8.
- [P6 seven-cycle exclusion](thm-four-c7.md#problem4-problem4-c7-sixth-layer): a uniform reduction
  plus complete finite action/distance checks, independently reproduced.
  This is stronger in layer number than the inherited P5 cycle exclusion.
- [Sixth-layer cover](thm-sixth-layer.md#problem4-sixth-layer-three-cover): the entire tau(P6)=4
  branch is excluded, giving tau(P6)=3 uniformly for n>=8 and c(S)>=12.
- The supplied twelve P3 shapes have been independently reclassified under
  the precise graph hypotheses below. Their historical elimination labels
  have not been accepted as proof.

<a id="problem4-problem4-continuation-audit--what-the-twelve-shape-list-actually-certifies"></a>
## What the twelve-shape list actually certifies

The following classification is complete for simple graphs with no isolated
vertices after restricting to their support, Delta<=4, at most six edges,
cover number exactly three, empty intersection of all minimum covers, and
maximum-independent-set row rank at least four. The checker enumerates
all relevant labeled graphs, performs rational elimination, and compares
isomorphism classes with the supplied list.

| Supplied ID | Edges on the nonisolated support | Current exclusion status |
|---|---|---|
| 0 | 01 02 03 12 13 23 | Excluded by the written K4 proof |
| 1 | 01 23 24 34 | Historical exclusion unverified |
| 2 | 03 12 14 24 34 | Historical exclusion unverified |
| 3 | 03 04 12 14 23 | Historical exclusion unverified |
| 4 | 04 12 13 23 24 34 | Historical exclusion unverified |
| 5 | 03 04 12 14 23 34 | Unresolved |
| 6 | 05 14 23 | Historical exclusion unverified |
| 7 | 05 14 23 45 | Historical exclusion unverified |
| 8 | 05 14 23 35 45 | Unresolved |
| 9 | 05 14 23 25 34 | Unresolved |
| 10 | 05 14 23 34 35 45 | Unresolved |
| 11 | 05 14 23 25 34 45 | Unresolved |

Why support at most six is complete: use the tight-exchange argument in
`SHORT_PAIR_SPAN`.
For a maximum independent set I and a three-vertex complement C, let U
be the union of tight exchanged subsets of C and B=N_I(U). Empty minimum
cover intersection means every vertex appears in some maximum set, hence
U=C. The union inequality gives |B|<=|C|=3. Every vertex of I\B is
isolated. Thus the nonisolated graph has at most six vertices.

The new [sixth-layer theorem](thm-sixth-layer.md#problem4-sixth-layer-three-cover) gives tau(P6)=3.
These conditions therefore follow for an actual short-pair graph **if
tau(P3)=3**. Take an independent (n-3)-set R of P6. All
its images through depth three are uncompressed and independent in P3,
so they are maximum independent sets of P3. Their span has dimension at
least four. Strong connectivity reaches every state from R within three
letters, so their union is Q and no vertex belongs to every minimum
cover. The edge and degree caps follow from the new peeling argument.

The case tau(P3)=2 still lies outside this twelve-shape classification.
The former tau(P6)=4 gap is now closed by the complete theorem above. In particular,
"seven exclusions leave five types" is not presently a verified complete
reduction. The original unidentified P7 branch could not be recovered;
only the newly specified K4 branch has a full eleven-edge argument here.

<a id="problem4-problem4-continuation-audit--exploratory-work-and-negative-evidence"></a>
## Exploratory work and negative evidence

The earlier nine-core atlas is now replaced by the complete
[sixth-layer classification and exclusion](thm-sixth-layer.md#problem4-sixth-layer-three-cover).
The new proof establishes the six/seven-point support bound, reconstructs
all nine isomorphism classes, enumerates complete one-letter domains, and
rejects their exact-distance/strong-connectivity relaxations.

Earlier power-based cuts after identifying isolated input/output labels
remain invalid and are not used. The new calculation uses single-letter
profiles and a state quotient only for a necessary connectivity test.
It does not iterate the projected transformations as actual letters.

Other partial SAT/early-pair probes timed out or retained configurations;
they supply no exclusion. A small rank-two-defect binary probe at six
states is not an all-n theorem. Scratch binaries, caches and unsuccessful
search implementations are omitted from the contribution; their lack of
a proved conclusion is preserved here. No unavailable earlier ChatGPT ZIP
or claimed 137-to-108 geometry reduction is asserted to have been recovered,
verified or synchronized.

<a id="problem4-problem4-continuation-audit--reproduction-and-verification-boundaries"></a>
## Reproduction and verification boundaries

Supporting standard-library controls:

```sh
python3 run.py script scripts/problem4/upper_bound/problem4_peeling_controls.py
python3 run.py script scripts/problem4/upper_bound/problem4_k4_controls.py
python3 run.py script scripts/problem4/upper_bound/problem4_p3_shapes.py
```

Observed outcomes: 41031 peeling graph/parameter instances; 40320 K4
outside permutations and 48 local g alternatives; exactly twelve conditional
P3 isomorphism classes with labeled multiplicities
1,10,60,12,60,60,15,180,360,360,120,360 in supplied-ID order.

For the two complete C7 map enumerations and independent distance checks,
use [the C7 reproduction commands](thm-four-c7.md#problem4-problem4-c7-sixth-layer). Outcomes:
604800 kernel-domain maps; 16777216 independently filtered literal rows;
1484 retained rows identical between generators; 896 signatures; 3960 exit
vectors; 14 surviving exit vectors; 3919104 joint vectors with zero
survivors; independent Python search 4946 partial nodes with zero solutions.
Both distance checks accept the artificial positive control.

## Verification sources

- [problem4_peeling_controls.py](../scripts/problem4/upper_bound/problem4_peeling_controls.py)
- [problem4_k4_controls.py](../scripts/problem4/upper_bound/problem4_k4_controls.py)
- [problem4_p3_shapes.py](../scripts/problem4/upper_bound/problem4_p3_shapes.py)
