---
id: L-HIDDEN-ORBITS
status: proved
statement: "In any finite DFA the existential quotient for cardinality and membership on A has the same distance as concrete subset transport allowing free permutations fixing A pointwise."
requires: [D-ACTIONS]
---

# General orbit interpretation (any finite DFA)

[Route](main-anchors.md) · Uses [D-ACTIONS](def-actions.md)

<a id="anchors-layout-and-information-theorems--general-orbit-interpretation-any-finite-dfa"></a>

Let A be any set of observed states and H=Q\A. The feature
(cardinality, membership at every A-state) has exactly the orbits of
Sym(H) acting on subsets and fixing A pointwise. Two subsets have the
same feature precisely when a hidden-site permutation maps one to the
other: identical observed part and equal hidden cardinality suffice.

Consequently its existential quotient distance equals the minimum paid
letter cost in the concrete power graph augmented with zero-cost hidden
permutations. One direction projects any augmented path; zero-cost moves
stay in a class. Conversely, for each abstract edge choose its concrete
witness. A zero-cost permutation takes the current representative to
that witness, then its letter realizes the edge. Full-set and singleton
endpoints are preserved. This proves equality, without requiring the DFA
letters to commute with the permutations.

The same argument applies to any group action whose orbits are the
feature classes. Recording occupancy counts in disjoint hidden blocks
gives a product of symmetric groups. This is a general semantic
interpretation of these abstractions, not a claim that an arbitrary
quotient path lifts to an ordinary concrete reset word.
