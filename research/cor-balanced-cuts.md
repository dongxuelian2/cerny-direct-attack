---
id: R-BALANCED-CUTS
status: proved
statement: "With uniform σ of s≥2 classes of size b≥2 and strongly connected bijective transport, square bounds on quotient and return DFA give rt≤s(s−1)+(2s−1)(b−1)²<(sb−1)²."
requires: [T-VERTICAL-HEAD, T-RETURN-MONOID]
---

# Bridge to return monoids and elimination of balanced-cuts

[Route](main-rv26.md) · Uses [T-VERTICAL-HEAD](thm-vertical-head.md), [T-RETURN-MONOID](thm-return-monoid.md)

<a id="direct-attack-rv26-vertical-radical--return-monoid-bridge"></a>

Fix a `sigma`-class `C` containing `F=Qe`. Its return monoid `M_ret(C)` has
corner `e M_ret(C) e` consisting of `G_e` together with constants from `N`, and
the core images inside `C` form one orbit under noncollapsing returns with
common local group `G_e` (acting transitively on core images via `ew` elements).
Passing to `U` projects away `s-1` stochastic-row weights needed for full-class
reset, explaining why `dim(Aug_other)` excursion spans stop at `n-b-s+2` while
synchronizing first-return cutoffs remain `n-b+1`. In RV26 Example 6.5
(balanced cuts `A_{b,s}`), the wreath action makes the bijective-edge graph
strongly connected, so the exact return theorem ([Bijective fiber returns](thm-return-monoid.md#direct-attack-bijective-fiber-return-monoid))
gives `rt(A) <= s(s-1) + (2s-1)(b-1)^2 < (sb-1)^2`, eliminating every uniform
balanced-cuts automaton from state-minimal counterexamples for all `b,s`.
