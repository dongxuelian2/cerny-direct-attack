---
id: F-SHORTER-BRIDGE
status: refuted
statement: "For a=[0,0,1,3], b=[3,1,3,2], u=aa and S={0,3}, the shortest v with |Svu|<2 costs 3=n−2+1, so the kernel bridge cannot be shortened by one."
requires: [L-KERNEL-BRIDGE]
---

# Shorter partition bridges and extremal tests

[Route](main-compression.md) · Uses [L-KERNEL-BRIDGE](lem-kernel-bridge.md)

| ID | Proposed statement | Status and saved obstruction |
|---|---|---|
| K1 | For any partition into k blocks and \|S\|>=k, a missing block can be forced in (\|S\|-k+1)(n-k+1) steps | **REFUTED**, C7 has \|S\|=3,k=2, distance 13>12; the infinite C_(6h) family has exact distance 6h^2+2h |
| K2 | The k-subset kernel bridge can replace n-k+1 by n-k | **REFUTED**, R1, u=aa, S={0,3}: bridge v needs 3 rather than 2 |
| P1 | The full labeled pair-distance matrix determines rt | **REFUTED**, n=3: the same pair distances (1,2,3), reset thresholds 3 and 4 |
| E1 | A square-extremal strongly connected DFA must have a full-cycle letter | **REFUTED**, the saved noncircular n=6 extremal has rt=25 and letter cycles (3,3) and (1,1,1,2) |
| E2 | A square-extremal DFA must maximize pair diameter | **REFUTED**, the same n=6 extremal has pair diameter 11, while C6 has 15 |

G1/G2/R1/R2/R3/R4 have no n<=3 examples over ANY alphabet. For n=3 a shortest
reset either is one letter or immediately reaches a pair. A pair compresses
in <=3 steps (simple path through the three distinct pairs); thus best greedy
is optimal and the stated pair/phase inequalities hold. The two-state case
has a constant letter. These elementary facts establish state-minimality of
the n=4 failures, beyond the finite binary/ternary enumerations.

K1 is additionally refuted for every fixed m>k>=2 by the generalized family:
n=kmh and exact bridge (m-k)n^2/(km)+n/m. See [Exact quadratic bridge costs for every fixed rank excess](thm-excess-bridge.md#direct-attack-generalized-bridge-obstruction).
K1 has complete distinct-letter binary coverage through n=5 (including nonsc
cases), supplemented by exhaustive unary/duplicate-letter checks, without
a counterexample; 20,000 six-state sampled instances also passed. This DOES
NOT prove n=7 minimal. The stronger uniform O(n) K1 variant is refuted by
the paper infinite family, independently of this minimality question.

K2 is tested with u an ACTUAL word, not an arbitrary map added as a letter.
P1 is minimal at three states. E1/E2 are finite refutations of alleged
necessary characterizations; no new classification theorem is claimed.

All search witnesses retain their input automata, shortest words, complete
distance data and independent-check reports under data/. Failures of these
strengthenings are not failures of the Cerny conjecture.
