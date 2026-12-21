---
id: Q-RELATIVE-TRANSPORT
status: blocked
statement: "The uniform subcubic route still needs a joint low-corank supply and transit estimate beyond the lift obstructions, or a replacement using relative transport or coherent fibre dynamics on a stable image."
requires: [T-RELAXED-TRANSIT, T-LAYER-LIFT, T-SMALL-FIBER-STABILITY]
---

# Relative transport, cheap edges and coherent preimages

[Route](main-subcubic.md) · Uses [T-RELAXED-TRANSIT](thm-relaxed-transit.md), [T-LAYER-LIFT](thm-layer-lift.md), [T-SMALL-FIBER-STABILITY](thm-small-fiber-stability.md)

1. **Cheap-edge supply and transit tradeoff after structural reduction.** Can the true pair dynamics, on a residual class excluding the global-corank barriers above, force $|E_{L,L^{1/2+o(1)}}|\ge L$ over suitable scales, or can it produce enough edges on a different adaptive time/corank schedule? Can allowing longer transit words replace near-linear $D^{\mathrm{tr}}$ by a fixed power saving? Prove or refute these statements on the actual filtration, not an arbitrary graph. The proposition above identifies exactly where either result would enter the proof.
2. **Relative transport inside stable images.** A stable image $A=Qv$ loses only $o(n)$ active states under every subquadratic excursion and return, even when global corank is linear. The current argument charges missing vertices of $Q$; a relative transport argument should instead charge missing neighbors in the transported image and preserve the identity of the active set. The difficulty is that inserting $v$ after every letter changes the word and can multiply its length; an induced return system must retain actual time costs and coherent witnesses.
3. **Coherent preimage and fibre dynamics.** A shortest compression word has a whole sequence of subset images and nested suffix kernels, not an arbitrary skew-intersecting sequence. The static examples do not address compatibility of these objects under the same letters. Seek a quantitative invariant of that coupled evolution (or a time-controlled approximate congruence), rather than another unweighted graph-density inequality or an exact-congruence assertion. A per-letter approximate partition defect must be controlled over the entire subquadratic horizon; a small local defect alone is not enough.

Retain the finite verification script at `scripts/direct_attack/check_subcubic_stable_images.py` (run with `python3 run.py script scripts/direct_attack/check_subcubic_stable_images.py`). Its earlier 9-block pass is a historical finite check, not verification of the subsequent proof corrections or of the new asymptotic proposition. For $\mathcal D_m$ the general proved reset result is an interval, not an exact reset threshold.

## Verification sources

- [check_subcubic_stable_images.py](../scripts/direct_attack/check_subcubic_stable_images.py)
