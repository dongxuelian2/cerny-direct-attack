---
id: Q-CERNY
status: conjectured
statement: "Every complete synchronizing DFA on n≥2 states over any finite alphabet has a reset word of length at most (n−1)²."
requires: [D-ACTIONS]
---

# The Černý conjecture

[Route](main-compression.md) · Uses [D-ACTIONS](def-actions.md)

This is the global square target. The Černý family attains the proposed bound. The exact shortest-extension policy calculation for that family is in [T-CERNY-POLICY](thm-cerny-policy.md). The bound on rotations in [T-LONG-RUN](thm-long-run.md) explains the role of long runs.

For a putative state-minimal counterexample, [L-MINIMAL-COUNTEREXAMPLE](lem-minimal-counterexample.md) gives restrictions on congruence classes and original letters. To pursue a positive proof, distinguish [the best compatible extension policy](main-policy.md), [a bound on all shortest histories](main-history.md) and [lifting the square through a congruence](main-quotients.md). Each imposes its own requirements. For a uniform asymptotic improvement of a different strength see [Merge graphs and the subcubic problem](main-subcubic.md).
