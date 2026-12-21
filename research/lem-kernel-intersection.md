---
id: L-KERNEL-INTERSECTION
status: proved
statement: "In every finite DFA stability equals the intersection of the kernels of all minimum-rank transformations in the transition monoid."
requires: [D-ACTIONS]
---

# A general minimum-rank-kernel identity

[Route](main-quotients.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-single-fiber-stability-boundary--a-general-minimum-rank-kernel-identity"></a>

For ANY finite DFA, let r be its minimum rank and let U be the set
of ALL original transformations of rank r. Then

    sigma = intersection_(u in U) ker(u).                (8)

If x/y is stable but xu!=yu for a minimum-rank u, a merging suffix
after u would lower rank below r, impossible. Conversely, suppose
every u in U merges x/y. For any prefix v and any fixed u in U,
the word vu also has rank r: its rank is at most r and cannot be
below the global minimum. Hence xvu=yvu for every v. This proves
stability, with the SAME minimum-rank suffix u for all v.

This identity requires neither SC nor any letter-rank restriction.
It reconstructs the usual stability interpretation, without a novelty
claim or a short-word assertion. The special corank-one structure
makes all those kernels equal; the present family shows why taking
their INTERSECTION is essential in general. The independent full-monoid
checker uses (8), separately from the generator's pair graph.
