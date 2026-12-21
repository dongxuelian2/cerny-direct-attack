---
id: C-RETURN-AUDIT
status: computer-assisted
statement: "Finite return-monoid and profile tests check the confined and unrestricted generation statements on the audited families."
requires: [L-CONFINED-MONOIDS, L-LOCAL-PROFILE]
---

# Bounded independent verification

[Route](main-quotients.md) · Uses [L-CONFINED-MONOIDS](lem-confined-monoids.md), [L-LOCAL-PROFILE](lem-local-profile.md)

<a id="direct-attack-return-monoid-independent-audit--7-bounded-independent-verification"></a>

New files:

* `check_return_monoid_independent_audit.py`: ordinary tuples and subset
  BFS; imports none of the existing generators or checkers.
* `data/return_monoid_independent_audit.json`: exact saved controls and
  scope/count report.

Reproduction from this repository, with the supplied Python runtime:

    python direct_attack/check_return_monoid_independent_audit.py

Completed scopes, **COMPUTATIONALLY VERIFIED**:

* Complete fixed-labeled 2+2 congruence cover: all 64 allowed letters and
  all 4096 ordered binary alphabets. Of these 2592 synchronize; 1440
  synchronize with a strongly connected quotient; 568 are SC and
  synchronizing as base DFAs. There are 784 with strongly connected J.
* 1568 original full-return/gauge monoid comparisons on that cover,
  containing 4892 monoid elements. All generator words are independently
  checked to be genuine first returns and to obey the charged cutoff.
* 8192 SCC-confined monoid comparisons, containing 17116 monoid elements.
  The 2k-1 alphabet, the gauge alphabet, and the full confined return
  monoid agree at each designated root, including isolated SCCs.
* 1136 short-return synchronization checks for the SC synchronizing
  base inputs at cap n-h+1=3.
* 86400 exact actual-word lifts of lengths 1 through 4 on the uniform
  cover. The original reset suffix and its literal whole-Q action are
  independently checked against (A), without free inverse operations.
* Complete fixed-labeled binary covers of profiles (2,1) and (3,1):
  12769 inputs total, including 706 synchronizing SC-quotient inputs.
  Their 8472 actual-word lifts of lengths 1 and 2 satisfy the nonuniform
  profile formula. No larger nonuniform cover is asserted.
* 24 sharp controls, h=2,...,7 and m=2,...,5, and nine nonbijective
  controls, odd h=3,...,19. Exact macro subset BFS checks the sharp
  thresholds and the full reset words; all base SC claims are checked.
* Ten unary inverse-cost controls, h=3,...,12.
* 171071 exact arithmetic triples with 2<=m<=30, 2<=h<=200,
  `1<=r<=min(h-1,2m+1)`. The minimum square gap is six at (m,h,r)=(2,2,1).
  Another 396 exact polynomial-identity controls use 2<=m<=100. Nineteen
  r=2m+2 large-h budget failures are saved as METHOD controls only.
* Four deliberately corrupted fields, cutoff, macro threshold, full
  reset word, and transition row, are all rejected.
* 18546 nontrivial nondecreasing profiles with 2<=m<=6 and class sizes
  1,...,12 satisfy the rank-three identity and square gap; 12364 have
  no singleton. The sole zero-gap profile is (1,2). Six selected
  controls also check word-budget equality at L=K+1 and failure of that
  budget at L=K+2, including profiles (7,15), (1,1000), and twelve
  two-state classes. These boundary checks concern the bound, not an
  alleged automaton attaining it.
* Twelve nonuniform SC DFA controls, as specified in section 5, have
  local rank three and full-letter ranks at least four. Their original
  transition arrays and literal full-Q reset words are saved.
* Four additional corrupted profile fields, Phi_3, K, the word-length
  threshold, and a class size, are all rejected. The total corruption
  count in the two independent groups is eight.

The all-n conclusions follow from the proofs in sections 2--5, not from
these bounded counts. No expensive historical audit was rerun.

## Verification sources

- [check_return_monoid_independent_audit.py](../scripts/direct_attack/check_return_monoid_independent_audit.py)
