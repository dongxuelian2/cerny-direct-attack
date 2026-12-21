---
id: C-C14-D125
status: computer-assisted
statement: "At binary (13,9,1) equality 12 the normalized B0/C14/D125 entrance type is impossible."
requires: [C-C14-FOURTH, C-D125-COVER]
---

# Whole binary D125 third-type exclusion

[Route](main-binary-flags.md) · Uses [C-C14-FOURTH](calc-c14-fourth.md), [C-D125-COVER](calc-d125-cover.md)

**Scope.** This local argument records an intermediate restriction. The full $(13,9,1)$ calculation is in [the entrance audit](thm-eleven-audit.md). For all codimension-four parameters see [the final bound](thm-four-exact.md).

<a id="problem4-b1-d125-exclusion"></a>
<a id="problem4-b1-d125-exclusion--whole-binary-d125-third-type-exclusion"></a>

Conditional at n=13, |S|=9, ac(S,{3})=12, B0,C14 and
D={1,2,5}, with K={1,2} covering P5. No global F value is asserted.

The complete early-third inventory has three binary field pairs:
(1,5),(2,4),(4,5), and eight labelled choices for the ordinary D
point. The complete fourth classification supplies a fresh preimage
E of D and permits exactly five geometries:6,16,24,26,126, with
7,7,1,7,7 labelled choices. All Boolean companions are included.

* E24 forces4 and5 to be mandatory in the literal nine-set family.
  As4 is in the immediate clique C14, mandatory P7 isolation is
  contradicted. This exclusion holds for arbitrary alphabets.
* E16 and E126 have no binary incoming-capacity pair. Every compatible
  fourth field and all three original third pairs were checked.
  These types remain possible for unrestricted alphabets.
* E6 and E26 are excluded by the new complete actual row cover in
  [Complete binary row cover for D125/E6,E26](calc-d125-cover.md#problem4-d125-fourth-rows):3+9 fourth pairs,241920 raw individual rows,
  and7164000 representative row pairs in each independent scan.

Every actual alphabet in this binary third type therefore falls into
an excluded fourth alternative. This is a whole binary D125 exclusion,
not just a cut on one supplying letter or one chosen initial S.
Relabelling the ordinary D point to5 and the fresh E point to6 covers
all eight D labels and all29 E labels. No reachability premise was
used in the new negative row scans; adding actual-image reachability
cannot restore a model excluded by these necessary conditions.

The composition checker verifies the five-way coverage, every original
third pair, all source bindings for the new audit, and the frozen
parent audit. It records the binary removal of one typed third orbit
and three third pairs. The residual B0/C14 binary D types are12,15,24,25;
the broader third inventory still has150 typed binary orbits/767 pairs.
Unrestricted D125/E6,E16,E26,E126 are not excluded. Both maxima at
(13,9,1) remain in[11,12]; numerical alphabet separation is unproved.

**Related checks.** [check_b1_d125_composition.py](../scripts/problem4/check_b1_d125_composition.py)
