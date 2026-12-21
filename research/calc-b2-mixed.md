---
id: C-B2-MIXED
status: computer-assisted
statement: "At (13,9,1) equality 12 no finite alphabet realizes the normalized b2_mixed_c5_third3 geometry."
requires: [L-JOINT-ORBITS, L-REAL-FLAG]
---

# B2-mixed C5 third3: complete first-pair actual-image staircase

[Route](main-entrances.md) · Uses [L-JOINT-ORBITS](lem-joint-orbits.md), [L-REAL-FLAG](lem-real-flag.md)

**Scope.** This local argument records an intermediate restriction. The full $(13,9,1)$ calculation is in [the entrance audit](thm-eleven-audit.md). For all codimension-four parameters see [the final bound](thm-four-exact.md).

<a id="problem4-b2-c5-first-pair-staircase-exclusion"></a>
<a id="problem4-b2-c5-first-pair-staircase-exclusion--b2-mixed-c5-third3-complete-first-pair-actual-image-staircase"></a>

Conditional scope is `(n,s,r,ac)=(13,9,1,12)`, for arbitrary finite
alphabets, strong connectivity and synchronization. This excludes only
the normalized geometry `b2_mixed_c5_third3`. It changes neither numerical
F bound nor the published partial-answer scope.

Use H={0,1,2}, A={3}, B={0,4}, C={1,2}, D={0,5}. The independently
audited inverse-union inventory supplies every possible immediate graph:
three of its seven classes have no required supplier, and four remain.
For each of those four take G=P1 union K_C union K_D, contained in P3.
The mandatory frame core is J={3}, isolated in P7. The full native fields
and exact kernels, all output-atom bijections and all output permutations
are retained; no alphabet-size bound is imposed.

Under equality12, the row spans of actual images of S through depth i
have dimension i+1 for 0<=i<=11. The safe rows have total9 and entry1
at A, hence lie in a12-dimensional linear subspace. Stabilization at any
earlier step would be permanent. Strong connectivity and synchronization
make the limiting row span all of R13: reset S and route its singleton
to every state. Thus growth cannot stop before12, or exceed one per step
through11. Rows through11 are characteristic vectors because safety
prevents every collision from S. These are the existing equality-flag
premises, not a new all-parameter bound.

Enumerate every ordered pair S,T of distinct nine-sets containing A,
meeting B,C,D once and independent in G. Every actual first-image span
has such a basis, and a line through two distinct Boolean vectors contains
no other Boolean vertex. Each letter therefore maps S to S or T, with
at least one supplier of S->T. Initial letters additionally map T to a
safe depth-two image, and supply pre(A)=B, pre(B)=C and pre(C)=D. These
four suppliers can coincide. The full labelled pair catalogue has12320
pairs. Canonicalization sorts states inside H,A,B,C,D membership cells
by ordered S,T membership. It transports the WHOLE P1 graph, as well as
S,T; no triangle-plus-extra-edge assumption is used. Every pair is
transported to one of64 stored representatives. The checker verifies
every permutation, every field/kernel catalogue, the transported G and
the multiplicity of each representative. It need not certify that the
representatives are a minimal orbit transversal.

For each representative enumerate every literal letter in its initial
domain. The generator uses output colors and atom bijections. The
independent checker assigns exact kernel blocks directly to labelled
outputs. Their sorted literal-row and supplier-flag digests must match.
The earlier uniform inverse-domain criterion applies to arbitrary output
atoms, so its use does not rely on the old B3 geometry.

At an actual basis R0=S,...,Ri, constrain each earlier basis image to its
specified next prefix span. A next image outside the current span must
come from Ri: images of all earlier basis rows already lie in the current
span. Enumerate every such image and restrict every letter's image of Ri
to the enlarged span. Adjoin the required supplier Ri->Ri+1. If all
images lie in the old span, invariance contradicts the equality dimensions.
Retain every Boolean vertex of the enlarged span, including extra cube
vertices without assuming they are actual or independently invariant.

At image depth d<=11 require size9 and inclusion of A. Require one count
on B through10, C through9, D through8, and G-independence through8.
No safety at depth12 is imposed. Every stored branch here ends by depth5,
with an empty required supplier group or a nonempty proper closed set
in the maximal transition graph. A surviving depth11 flag would be a
candidate, never a negative. Basis safety is necessary only; it is not
asserted sufficient for all-word safety. The optional exact forced-word
routine is retained from the audited generator but makes zero deletions
in this certificate.

The checker reconstructs every branch and required domain using rational
row elimination. Modular ranks in the generator are exact: each nine-set
row has Euclidean norm3, so every minor has absolute value at most3^13,
less than the prime1000000007. Closed sets are checked against every
remaining literal arrow. The certificate covers1002240 initial literal
maps and20072 flag nodes, of which15840 lose a required group,2340 have
a proper closed set and1892 are complete internal branches.

Every canonical D orbit is transported under H,A,B,C-preserving state
permutations. These conjugate fields, kernels, mandatory cores, graph
catalogues and flag trees. All admissible nine-sets are covered, so the
exclusion also covers actual reachable images. Composition retains all
four older binary profile-cut lists and removes a joint only after every
third geometry is excluded. This cut removes no whole joint. Both
F_bin(13,9,1) and F(13,9,1) remain [11,12].
