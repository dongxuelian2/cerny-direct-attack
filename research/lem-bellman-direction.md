---
id: L-BELLMAN-DIRECTION
status: proved
statement: "A potential zero on singletons with h(S)≤1+h(Sa) for every letter certifies a lower bound. A nonnegative integer H zero on singletons with some letter decreasing H at each nonsingleton certifies an upper bound."
requires: [D-ACTIONS]
---

# Bellman LP orientation (standard reconstruction)

[Route](main-compression.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-pair-information-and-lp--bellman-lp-orientation-standard-reconstruction"></a>

For a fixed synchronizing automaton, the shortest reset distance d(S) is the
pointwise largest feasible nonnegative potential h satisfying

    h({q})=0; h(S)<=1+h(Sa) for EVERY letter a.

Indeed, summing inequalities down any reset path bounds h(S) by its length,
while d itself is feasible. Maximizing h(Q) is therefore an exact LP for
the reset distance. Its flow dual is a unit flow from Q to singleton goals,
with unit edge costs. Standard shortest-path integrality makes an optimal
flow a path (cycles can be removed). Writing down this LP does not reduce
the exponential number of subsets or provide a uniform flow construction.

An arbitrary feasible h with h(Q)<=(n-1)^2 is only a LOWER certificate and
cannot prove Cerny's upper bound. For an upper certificate one needs a
nonnegative integer H with H(singleton)=0 and, for each non-singleton S,
SOME letter a satisfying H(Sa)<=H(S)-1. Following such choices produces a
reset word of length <=H(S). This is an existential descent requirement,
unlike the universal lower-potential inequalities.

A potential depending only on rank cannot satisfy this one-step upper
condition whenever a subset has no immediately compressing letter, since
all its outgoing targets have the same rank. Such subsets occur even in C3.
A rank potential on macro compression edges needs an actual phase-cost
bound; the proposed square-telescoping bound was refuted by C4. Pair-based
features need the compatibility information exposed above. These facts
explain the current LP obstruction without declaring all potential methods
impossible.
