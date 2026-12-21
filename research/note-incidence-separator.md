---
id: N-INCIDENCE-SEPARATOR
status: blocked
statement: "For the priced image Y, deriving a sublinear separator or bounded inconsistent subsystem from the simultaneous restrictions imposed by actual prefixes is open."
requires: [P-PRICED-INCIDENCE, P-FIBRE-SEPARATORS, T-JOINT-DIMENSION]
---

# Bounded incidence and the exact prefix rule

[Route](main-incidence.md) · Uses [P-PRICED-INCIDENCE](prop-priced-incidence.md), [P-FIBRE-SEPARATORS](prop-fibre-separators.md), [T-JOINT-DIMENSION](thm-joint-dimension.md)

For the $Y$ of [(U3)](prop-priced-incidence.md), write the equations $y(U)=1$ for the restricted
inverse tests. There are $O(n)$ equations, row and column incidences
are bounded, and every inconsistent subsystem has linear size.
A linear component persists after deletion of any sufficiently
small linear set of vertices. The extra constraint is that an
actual prefix can isolate **any** selected point while deleting
at most a fixed number of vertices. Try to derive a bounded-size
inconsistent subsystem from these compatible restrictions, or a
sublinear separator. Either would exclude this branch.

An alternative uses inclusion-exclusion for the nonempty tests.
On $Y$ only $O(n)$ clique coordinates are needed because the
degree is bounded. The missing estimate is a dimension bound
after translating through all intermediate images. Counting
coordinates on $Y$ alone loses control when an input leaves $Y$.
Test this on the family of images $Yw$ with $|w|=O(n)$, where
[(U3)](prop-priced-incidence.md) still gives uniform bounds.
