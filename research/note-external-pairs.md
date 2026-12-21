---
id: N-EXTERNAL-PAIRS
status: blocked
statement: "Under Theorem XI and κ>0 a shortest merger spends all but o(n²) steps outside C. A bound of o(n²) on its pairs at positive normalized distance from C with positive normalized time left is missing."
requires: [T-PAIR-COMMUNICATION, T-REACHABLE-CUT, T-LATE-PAIRS]
---

# The part of a shortest path outside the communicating pairs

[Route](main-incidence.md) · Uses [T-PAIR-COMMUNICATION](thm-pair-communication.md), [T-REACHABLE-CUT](thm-reachable-cut.md), [T-LATE-PAIRS](thm-late-pairs.md)

Under the selector hypothesis write $\mathcal C$ for [Theorem XI](thm-pair-communication.md)'s
set and suppose $\kappa>0$. All its pairs have merge time
$(\kappa+o(1))n^2$ uniformly. A shortest merger starting there
spends all but $o(n^2)$ steps outside $\mathcal C$. Study the
directed distance from $\mathcal C$ and the remaining merge time
on this **one trajectory**. A useful sufficient estimate would be
$o(n^2)$ distinct pairs at positive normalized distance from
$\mathcal C$ and positive remaining time on that trajectory.

First split the external pairs according to whether an $o(n^2)$
return can put them back into $\mathcal C$. Keep track of which
pairs occur together in the same image. Each short image $Au$
inherits almost all of $\mathcal C$ forward, and its return to
$A$ loses $o(n)$ points. A late pair may be absent from every
early image even though both states are individually accessible.
Use the [transport branch](thm-tuple-neighbours.md#global-common-neighbours)
for the earlier work on unreachable pairs, late pairs, rectangular
mixing and tuple costs. It treated the two former candidates about
common neighbours and external pair counts.
