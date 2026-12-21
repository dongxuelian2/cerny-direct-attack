---
id: F-TWO-POINT-MIXING
status: computer-assisted
statement: "A synchronizing seven-state mixed-coset example has gains 0 and 1 on {0,2,4} for the designated returns of costs 10 and 11. A core-staying extension costs exactly 5."
requires: [T-COSET-PAYMENT]
---

# Designated two-point moving-root returns cannot ignore mixed cosets

[Route](main-roots.md) · Uses [T-COSET-PAYMENT](thm-coset-payment.md)

<a id="direct-attack-failed-conjectures--designated-two-point-moving-root-returns-cannot-ignore-mixed-cosets"></a>

[Noncoprime core permutations: a class return, and a mixed-class boundary](thm-coset-payment.md#direct-attack-moving-root-coset-permutations) records a SYNC seven-state original
input where the old pool {a b v, a b v b} grows the core set{0,2,4}
by0/1, neverTWO, with costs10/11. Thus the TWO-point return mechanism
without its coset-preservation condition is REFUTED. The exact cheapest
core-staying extension is instead a b a b a, cost5, independently proved
by ALL128 subset Bellman equations. This does not refute proportional
growth, the new conditional coset theorem, or Cerny. The mixed-input
generalization and unrestricted square remain OPEN.
