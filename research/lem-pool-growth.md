---
id: L-POOL-GROWTH
status: proved
statement: "For a compatible signature pool containing every letter of a strongly connected candidate with row exit ≥R, its images from S through depth j<R cover at least min(n,|S|+j) states."
requires: [L-SATURATED-UNION]
---

# A growing start in the compatible letter pool

[Route](main-five.md) · Uses [L-SATURATED-UNION](lem-saturated-union.md)

<a id="problem4-compatible-pool-union-growth"></a>
Fix a complete assignment for the exit distance of each row and a corresponding set of compatible single-step signatures. If an actual candidate row starts from S and has an exit length of at least R, then for each 0≤j<R, the union of all row images in the pool with length ≤j will contain at least min(n,|S|+j) distinct states. In the case of a truly strongly connected automaton, the reachable states increase strictly with each step before reaching Q; since the original letters of these states are all contained in the pool, expanding the pool will only add more such row images. This is a necessary condition different from the rule governing the increase in row rank: multiple linearly independent rows of the same size may still result in only one additional member in the union.

Therefore, at least one row with an exit distance of ≥R must pass through all layers. Every row contains common members that are not specified by name; these can be eliminated during comparison. The weight of named rows is b−m, and the threshold is b−m+min(j,m). The implementation first transforms the rows in the pool into directed relationships and then expands them starting from each origin, assigning values only to those with complete distances; single-step anonymous state transitions are not considered as multi-step actual state transitions.
When the row signature is being recorded, D has not yet been exited, so exact entire-row images are captured. Therefore, composite row transitions are allowed in this case.
Taking all the compatible letters from the pool still represents a relaxation; it does not imply that they all share a common global implementation.

In the eight-state Černý case, positive control still retains three joint vectors. In the complete single-domain comparison for the fifteen-step vertex cover number and the five-core numbering 11, both the original model and the model with this additional condition result in zero joint vectors; among the 24018 complete row assignments, 7260 of them are pre-excluded due to reachability conditions, leaving 16758 to be considered in SAT.
This acceleration does not replace global computation; executable files that are already running do not require this condition.
