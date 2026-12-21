---
id: F-ANTITONE-TAIL
status: proved
statement: "For a=[1,2,0,0], b=[3,2,0,1], G({0})=5<G({0,3})=6. Four states are minimal for failure of antitonicity."
requires: [L-FIRST-DROP, D-IMAGE-EXTENSION]
---

# Inclusion-maximal seeds and antitone policy tails both fail

[Route](main-policy.md) · Uses [L-FIRST-DROP](lem-first-drop.md), [D-IMAGE-EXTENSION](def-image-extension.md)

<a id="direct-attack-seed-inclusion-obstructions"></a>
<a id="direct-attack-seed-inclusion-obstructions--inclusion-maximal-seeds-and-antitone-policy-tails-both-fail"></a>

**REFUTED with paper-proved state minima over every finite alphabet.**
The best-policy square conjecture remains OPEN; these are failures of
stronger selection and potential rules. All sets below are actual images.
Seed selection statements assume n>=2; the n1 empty-reset base has no seed.

<a id="direct-attack-seed-inclusion-obstructions--policy-tails-need-not-decrease-under-inclusion-minimum-n4"></a>
## Policy tails need not decrease under inclusion: minimum n4

Let a=[1,2,0,0] and b=[3,2,0,1]. For S={0} and T={0,3}, exact
G(S)=5 but G(T)=6, despite S being a proper subset of T. Every e/G/W and
forward distance, actual reach word and best policy word is independently
checked. Thus G cannot serve as an antitone potential on actual images.

At n<=3, any nontrivial proper inclusion of nonempty actual images has
singleton S and rank-(n-1) image T. Q is the only larger image than T,
so G(T)=delta(Q,T). A G(S) policy constructs an actual word from Q into S,
and therefore into T, giving G(T)<=G(S). Inclusions into Q are immediate
from G(Q)=0. This proves the arbitrary-alphabet minimum n4.
