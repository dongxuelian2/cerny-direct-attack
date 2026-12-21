---
id: F-SHORT-TAIL-EIGHT
status: computer-assisted
statement: "Let b cycle 0,…,17 in order and fix 18, and a=[17,10,18,3,13,15,2,14,7,8,1,18,6,12,5,11,16,4,0]. With weight 2 at 18 and 1 elsewhere, the shortest word whose preimage of {1,10} has weight >2 has length 9."
requires: [D-ACTIONS]
---

# Only open unpaired short tails: retained weighted cuts and a barrier

[Route](main-roots.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-unpaired-short-tail-pressure"></a>
<a id="direct-attack-unpaired-short-tail-pressure--only-open-unpaired-short-tails-retained-weighted-cuts-and-a-barrier"></a>

2026-10-03. **COMPUTATIONALLY VERIFIED retained controls only.**
The driver explicitly skips the already-PROVED physical paired class
and all h>=tau inputs. Proposal and omitted-target counts remain
EXPLORATORY, with no exhaustive absence theorem. General Cerny OPEN.

At M8/10/12/14/16/18/20 the seven retained weighted minima are
6/8/8/8/8/9/8. Every original attaining word, sparse lower cut and
actual full reset is independently checked. The resets have lengths
23/28/40/42/55/45/53, below their respective squares. Four corruptions,
including substitution of a solved paired input, are rejected.

**REFUTED constant8 weighted extension conjecture for unpaired short
tails:** the n19, M18 row

    a=[17,10,18,3,13,15,2,14,7,8,1,18,6,12,5,11,16,4,0]

with core-cycle b/root18 fixed, has opposite kernel{2,11}, root-cycle
tau8 and tail height7. The root-absent opposite target{1,10} has
exact positive nu-extension minimum9, nu core1/root2.52 lower-cut
vertices and66 closure edges prove all original words of length<=8
fail; a^3 b a^4 b attains9. Its actual reset upper word has length45.
This does NOT refute the M extension conjecture, the square, or Cerny.

## Remaining short tails

* Only OPEN unpaired short-tail pressure now excludes solved physical
  paired roots. Seven retained minima6/8/8/8/8/9/8 at M8..20, literal
  cuts and actual square resets independently checked; four corruptions
  rejected. Proposal counts are EXPLORATORY, not absence coverage.
* REFUTED constant8 weighted bound in that open region: n19/tau8/h7,
  target{1,10}, exact minimum9 (52 cut vertices/66 edges), reset45.
* REFUTED summed-row residue inference: period6 U{0,1,2}, positive
  residues{0,3}, negative{1,4}; every cyclic total equals, multisets
  differ. Generalized powers have cancellation and root-deficit phases;
  the PROVED individual two-point congruence argument remains valid.
