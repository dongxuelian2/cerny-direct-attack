---
id: L-RESIDUE-SIMULATION
status: proved
statement: "If g≥2 divides n and all hidden states of C_n lie in one residue class modulo g, then B_A(n)≥(g−1)²."
requires: [L-HIDDEN-ORBITS]
---

# Monotone simulation resolved by features

[Route](main-anchors.md) · Uses [L-HIDDEN-ORBITS](lem-hidden-orbits.md)

The reusable principle is **feature-resolved monotone simulation**.
For finite DFAs C,D, suppose a map of nonempty subsets V(S) is determined
by the feature alpha(S), sends singleton goals to subsets of distance zero,
and for each concrete letter S->S' there is a target subset U reached from
V(S) by zero or one D-letter such that U is contained in V(S'). If D's
subset distance is finite, it is monotone under inclusion; therefore

    distance_D(V(S)) <= 1+distance_D(U) <= 1+distance_D(V(S')).

This defines a feature potential and hence a lower bound on every abstract
path. Exact letter-commutation is unnecessary. Its abstract order/distance
transfer is kernel-checked as `monotone_simulation_transfer` in
`lean_sprint/ResearchCore.lean`; the DFA-specific set simulation below is
a paper proof. The principle is a standard simulation/potential argument,
not claimed as new general abstract-interpretation theory.

Let g>=2 divide n, and suppose all hidden states H belong to one residue
class modulo g. Then the corresponding anchored quotient obeys

    B_A(n) >= reset_threshold(C_g) = (g-1)^2.

Proof: projection pi(q)=q mod g of an occupied subset is fully determined
by the observed feature. All residues except the hidden residue are
determined by anchors; the remaining one is determined by its observed
bits and whether hidden occupancy is positive. Let D_g(T) be the true
subset synchronization distance on C_g. It is monotone under inclusion:
U subset V implies D_g(U)<=D_g(V). Define P(S)=D_g(pi(S)).

Projection commutes with a. If n-1 is absent, b is a concrete loop. If it
is present, pi(S b) contains pi(S) acted on by the b of C_g: extra states
in residue g-1 may remain, but all other residues and the new0 are present.
Hence

    D_g(pi(S))<=1+D_g(pi(S) b)<=1+D_g(pi(S b)).

The potential is zero on singleton classes and is feature-dependent, so
its value D_g(full) proves the bound. The numerical equality to(g-1)^2
is the classical Cerny-family theorem; the projection-potential result
does not need a new proof of that theorem.

In particular, for even n=2g and two antipodal hidden states {q,q+g},
there are n-2 anchors but B_A(n)>=(n/2-1)^2. The concrete reset word gives
B_A(n)<=(n-1)^2. Thus these layouts have order n^2. With the same n-2
anchor count but adjacent hidden states {1,2}, the main theorem gives
order n log n. Anchor quantity alone does not determine even the
asymptotic order. This is stronger than the one-anchor positional example.

More generally, fix any hidden count k>=2. Along n>=2k divisible by k, put
g=n/k and hide the full arithmetic progression

    H={q,q+g,...,q+(k-1)g},   0<=q<g.

Then there are n-k anchors and B_A(n)>=(n/k-1)^2, hence B_A(n)=Theta(n^2)
for fixed k. With the same count but hidden block {1,...,k}, the exact
contiguous formula gives Theta(n log n). This extends the same-count order
separation to every fixed codimension k>=2, not only two hidden states.

## Verification sources

- [ResearchCore.lean](../formal/ResearchCore.lean)
