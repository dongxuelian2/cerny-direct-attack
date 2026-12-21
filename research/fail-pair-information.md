---
id: F-PAIR-INFORMATION
status: refuted
statement: "There are two three-state DFAs with the same three labeled merge distances 1,2,3 but respective reset thresholds 3 and 4."
requires: [D-ACTIONS]
---

# Pair information and the direction of the Bellman dual

[Route](main-compression.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-pair-information-and-lp"></a>
<a id="direct-attack-pair-information-and-lp--pair-information-and-the-direction-of-the-bellman-dual"></a>

<a id="direct-attack-pair-information-and-lp--an-exact-three-state-information-obstruction"></a>
## An exact three-state information obstruction

**PROVED by explicit finite computation, independently checkable.** Two
strongly connected binary synchronizing DFAs on {0,1,2} have identical labeled
pair compression distances but different reset thresholds:

    A: a=(0,0,2), b=(1,2,0), rt=3;
    B: a=(1,1,2), b=(1,2,0), rt=4.

For BOTH, d({0,1})=1, d({0,2})=2, d({1,2})=3. Their full reset-distance
vectors on masks 1..7 are respectively

    A: (0,0,1,0,2,3,3),
    B: (0,0,1,0,2,3,4).

A resets by aba and B by abba (right action). Every pair distance can also
be checked directly in the three-vertex pair graph. There is no smaller
state example: a synchronizing two-state DFA has a constant letter and
reset threshold 1. Thus three states are minimal even without fixing the
alphabet size.

The complete labeled pair-distance matrix cannot determine exact reset
threshold. This is stronger than failure of just a pair-distance histogram.
It does not rule out a universal upper bound built using the entire matrix
plus additional transformation information. A four-state pair of examples
with the same matrix and reset thresholds 4 and 6 is saved as well.

The shared pair graph labels/edges need not be identical: the claim is about
distances. Each pair distance can be realized by a different word. Treating
their individually optimal words as simultaneously compatible loses essential
information. The first compression in A and B places the surviving pair at
different positions despite the initial pair-distance data being identical.
