---
id: C-ANCHOR-EDGES
status: computer-assisted
statement: "The concrete and quotient edge sets agree for all 44 pairs 3≤n≤10, 1≤r<n. The three-anchor potential equals every quotient distance in the checked range n=5 through 100."
requires: [D-ANCHOR-WINDOW]
---

# Reproducing the structural research

[Route](main-anchors.md) · Uses [D-ANCHOR-WINDOW](def-anchor-window.md)

<a id="anchors-structural-reproduction"></a>
<a id="anchors-structural-reproduction--reproducing-the-structural-research"></a>

This records the earlier boundary for fixed r. For the subsequent uniform proof see [All-parameter formula](thm-anchor-distance.md#anchors-all-parameter-proof).
Run the programs in `scripts/anchors/` with `run.py script`. They require no archived bundle.

<a id="anchors-structural-reproduction--verification-record-2026-09-28"></a>
## Verification record, 2026-09-28

* Symbolic P3 inequalities:98 representative edges; all passed.
* Concrete powerset edges versus the direct count/window quotient:
  44 parameter pairs (n=3..10, 1<=r<n); exact equality.
* Dense implicit reverse predecessors versus the sparse forward-edge graph:
  18 parameter pairs (r=2..10, m=2 or5); every distance equal.
* P3 against every quotient distance for n=5..100: exact equality.
* Independent affine certificate checks for all r=2..17:
  10,343,428 local representative inequalities; singleton, full-state value,
  base witness path, formula and hash checks all passed.

The ordinary BFS comparisons and n sweeps have status **COMPUTATIONALLY
VERIFIED**. The manually checked P3 theorem, the monotone integer sequence
argument for eventual linearity, and the affine extension lemma have status
**PROVED**. Combining the latter lemma with the explicit checked finite
integer certificates establishes the fixed-r infinite families: this is a
computer-assisted certificate proof, with an independent checker but without
Lean/kernel verification.

<a id="anchors-structural-reproduction--files-to-review"></a>
## Files to review

- [Three-anchor proof](def-anchor-window.md#anchors-b3-proof).
- [Stabilization at fixed r](lem-padding.md#anchors-general-stabilization).
- [Affine extension](thm-affine-certificates.md#anchors-affine-certificates).
- `scripts/anchors/anchor_quotient.py` and `dense_quotient.py` search the quotient space.
- `scripts/anchors/check_affine_certificates.py` independently checks the arithmetic.

<a id="anchors-structural-reproduction--remaining-mathematical-work"></a>
## Remaining mathematical work

The main gap is a uniform-in-r lower bound proving the binary-depth formula.
The finite certificates do not establish this for r>=18. The general
stabilization theorem proves eventual slope3 but neither the exact constant
nor stabilization already at capacity2. In particular it does not settle
the growing-r boundary n-2 beyond n=19. The candidate binary-tree external
path-length explanation lacks a rigorous correspondence to arbitrary
existential quotient paths; representatives can change in the hidden block,
and arbitrary paths can contain nonmerging b actions. Those freedoms must
be handled by any general lower-bound proof.

## Verification sources

- [anchor_quotient.py](../scripts/anchors/anchor_quotient.py)
- [dense_quotient.py](../scripts/anchors/dense_quotient.py)
- [check_affine_certificates.py](../scripts/anchors/check_affine_certificates.py)
