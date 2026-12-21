---
id: F-HARMONIC-TWO
status: proved
statement: "For arbitrarily large n some strongly connected synchronizing n-state DFA has a reachable (n−3)-set S with c(S)=9. Thus a universal unrounded bound c(S)≤Cn(n−|S|+1)/(|S|−1) requires C≥9/4."
requires: [T-CYCLE-INSERTION, D-AVOID-COMPRESS]
---

# New harmonic coefficient obstruction (2026-09-29)

[Route](main-compression.md) · Uses [T-CYCLE-INSERTION](thm-cycle-insertion.md), [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="direct-attack-failed-conjectures--new-harmonic-coefficient-obstruction-2026-09-29"></a>

**H2 — REFUTED.** For every reachable k-set in a strongly connected
synchronizing n-state DFA, c(S)<=2n(n-k+1)/(k-1), without rounding.
The protected-point cycle insertion family has k=n-3, c(S)=9, and unbounded
n with gcd(n-11,12)=1. Every eligible n>36 violates the proposal. This
forces a necessary unrounded coefficient C>=9/4. No state-minimality claim
is made. The rounded C=2 proposal remains OPEN: ceil(8n/(n-4))>=9.
Every rounded coefficient C<2 does fail eventually. See
[Protected-point cycle insertion](thm-cycle-insertion.md#direct-attack-cycle-insertion-theorem) and data/cycle_insertion/.
