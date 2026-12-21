---
id: L-PREFIX-GROWTH
status: proved
statement: "In a synchronizing DFA let |S|=s≥2 and R_d={Sw:|w|≤d}. If c(S)>d then R_d⊊R_{d+1} and |R_d|≥d+1."
requires: [D-AVOID-COMPRESS]
---

# Growth of actual prefixes

[Route](main-short-pairs.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-paper-dependency-reductions"></a>

The common arguments use actual prefixes, Johnson geometry and closure on proper support. Where they do not apply, retain the exact letter actions, short-pair budgets and local case analyses. These reductions use original-letter costs and do not require a reachable initial set. Strong connectivity is stated where needed.

The nine-step bound at codimension three now has an analytic proof. The reductions at codimensions four and five replace only the specified graph families. The remaining finite exclusions are essential. Action counts, distance vectors and enumeration programs for the replaced branches remain as controls. These reductions carry no claim of Lean verification or priority.

<a id="problem4-shared-proof-mechanisms"></a>
## Strict growth (PFX)

Let $s=|S|\ge2$ and $R_d=\{Sw:|w|\le d\}$. Before compression each row contains $s$ states. In a synchronizing DFA, $c(S)>d$ implies $R_d\subsetneq R_{d+1}$. Otherwise $R_d$ would be forward closed under all original letters and compression could never occur. Hence at least $d+1$ distinct actual images occur by depth $d$. Strong connectivity is unnecessary.
