---
id: N-TUPLE-RATE
status: blocked
statement: "An estimate liminf_{j→∞} κ_j/j=0 would suffice for rt=o(n³). Excluding linear growth by sharing one word across disjoint batches is unresolved."
requires: [L-TUPLE-GAPS, P-PRUNE-NEIGHBOURS]
---

# Sublinear cost per simultaneous merger

[Route](main-kernel.md) · Uses [L-TUPLE-GAPS](lem-tuple-gaps.md), [P-PRUNE-NEIGHBOURS](prop-prune-neighbours.md)

It suffices to show $\liminf_j\kappa_j/j=0$. For fixed $j$ and
rank density $s>0$, the mean number of entries of a simultaneous
tuple in a current set after applying $v$ is $js/m+o(1)$. Thus the
cost per drop can be bounded by
$\kappa_j/(\lceil js/m\rceil-1)$ away from endpoints. For each
fixed lower rank cutoff, take $j$ large, then use the pair bound
below the cutoff. The difficult scenario has linear growth in
$j$. Apply [(T4)](prop-prune-neighbours.md) to all gaps, and quantify how disjoint batches can
share a word. The cost of a word merging one tuple gives no direct
control of the other tuples it merges.
