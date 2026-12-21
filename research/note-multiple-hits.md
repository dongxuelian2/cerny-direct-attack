---
id: N-MULTIPLE-HITS
status: blocked
statement: "With intermediate regular fast degree, the small targets of Proposition I require multiple representatives on linear-length images. It is open how to obtain persistent mass on a single short fibre or eliminate multiple representatives together."
requires: [T-SINGLE-JUMP, T-PERSISTENT-MASS, T-PACKING]
---

# Several surviving representatives per target

[Route](main-incidence.md) · Uses [T-SINGLE-JUMP](thm-single-jump.md), [T-PERSISTENT-MASS](thm-persistent-mass.md), [T-PACKING](thm-packing.md)

The price of a selector matters. If the hypothesis of [Theorem IV](thm-single-jump.md)
fails and $0<f(t)<m$ at a regular time, [Proposition I](prop-inverse-mass.md) gives nearly
$\alpha n$ targets each meeting every linear-length image at least
twice. [Theorem IX](thm-persistent-mass.md) excludes a bounded output mass with a uniformly
positive lower mass on a linear-length fibre. Decide whether one
can force such a lower bound from the common target family, or
replace one-point elimination with a construction that works for
two surviving points. A positive lower bound on the sum over a
target can be shared differently after different prefixes.

For a fixed integer $k$ and a positive-density packing of disjoint
$k$-sets $\mathcal F$, let $D_{\mathcal F}(w)$ count the members
missed by $Qw$. The [inverse-set equivalence](thm-packing.md#packing)
asks for $\max_{|w|>0} n^2 D_{\mathcal F}(w)/|w|\to\infty$
uniformly over these packings. Combine the smallest-obstruction
argument there with [(T3)](prop-prune-neighbours.md), [(V3)](thm-rank-interpolation.md) and the current multiplicity
bounds. This can prove the global goal even when some individual
targets are very slow to avoid.
