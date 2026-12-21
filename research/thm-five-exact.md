---
id: T-FIVE-EXACT
status: computer-assisted
statement: "For strongly connected synchronizing n≥16 every (n−5)-set compresses within 14. For every 1≤r<n−5, F_bin=F=min(n−r,14) at defect five."
requires: [C-NINE-COVER, C-ELEVEN-EXCLUSION, L-MULTIPARTITE-OVERLAP, T-TWO-BLOCK, T-COFINAL, T-FIRST-FACES, L-UNIVERSAL-BOUNDS]
---

# Fourteen steps are exact at codimension five

[Route](main-five.md) · Uses [C-NINE-COVER](calc-nine-cover.md), [C-ELEVEN-EXCLUSION](calc-eleven-exclusion.md), [L-MULTIPARTITE-OVERLAP](lem-multipartite-overlap.md), [T-TWO-BLOCK](thm-two-block.md), [T-COFINAL](thm-cofinal.md), [T-FIRST-FACES](thm-first-faces.md), [L-UNIVERSAL-BOUNDS](lem-universal-bounds.md)

<a id="problem4-five-exact-fourteen"></a>

**Calculate the auxiliary upper bound and the analytic lower bound for matching; ensure all parameters are valid.** For each strongly connected synchronizing automaton, whenever n≥16, any set (n−5)- of S necessarily contains c(S)≤14; it is not required that S be reachable.
Therefore, for all n≥7, 1≤r<n−5,

$$
 \boxed{F_{\rm bin}(n,n-5,r)=F(n,n-5,r)=\min\{n-r,14\}.}\tag{G14}
$$

**Complete upper bound dependency chain.** Assume n≥16 and c(S)≥15. Due to the nine-layer cover bifurcation, τ(P₉) can only be 4 or 5, and all actual letters must fall within the corresponding complete single-step relaxed domain.

| branch | complete coverage | ground for exclusion |
|---|---|---|
| τ(P₉)=5 | All 2294 -type kernels | The 72 non-overlapping intervals have all ended completely, resulting in a zero joint vector. |
| τ(P₉)=4, N(P₉)=11 | All 90 types of kernels and 3595 domains | Domain division checking, common exit points, and auxiliary maximum source reduction have all been completed. |
| τ(P₉)=4, 5≤N(P₉)≤10 | All 4568 types of kernels and 3245386 domains | 38398 necessary static exclusions; the remaining 3206988 domains are subject to complete dynamic checks. |

The dynamic result in the last row is 3206987 UNSAT domains plus one K_(4,4) surviving domain.
[Theorem on Intersecting Cover of Complete Multigraphs](lem-multipartite-overlap.md#problem4-multipartite-overlap-exclusion) This unique exception is ruled out through an analytic proof. Therefore, it is not the non-zero SAT results that are ignored, but rather the combination of a complete exhaustive exclusion and the final structural contradiction that leads to the conclusion c(S)≤14. All domains allow for any finite alphabet; there is no fixed requirement that it must be binary.

**Some computational dependencies have been removed.** The above table retains the historical complete coverage scope.
[Theorems of closure for two-exceptions and three-exceptions](thm-three-exceptions.md#problem4-three-exception-closure) now directly excludes the entire branch with a unique maximum independent set and a small exceptional family. It covers 7,499 dynamic domains from 507 cores on five through ten vertices and 20 filtered domains from 14 eleven-vertex cores. This totals 7,519. The eleven-vertex domains must not be subtracted a second time from 3,206,988. The theorem permits arbitrarily many additional isolates.
The count only indicates the positions that it covers in the old finite classification and does not contribute to the new analytic proof.

The row exit distance of the real automaton, the short-pair merging distance, and the connectivity of the quotient graph must all satisfy all the necessary conditions for program verification; adding other compatible signatures will only result in additional compatibility. Therefore, the finite field UNSAT can be excluded as a candidate for the real automaton structure, while SAT itself has never been considered as suitable for constructing a real automaton.
The generator uses the same necessary filtering and distance computation in both orders; therefore, they do not constitute two completely independent proofs.
The square condition checks the necessary squares of individual letters only. The upper bound follows from a necessary relaxation without realizing every relaxed model or checking every mixed word.

In the case of n≤15, for the original problem q=n−r≤14, there are already sufficient ways to avoid the boundary ac(S,A)≤q.
When n≥16 is used in combination with ac(S,A)≤c(S)≤14 and ac(S,A)≤q, the upper bound min(q,14) for all parameters can be obtained. In this case, no pure compression bound for small states is derived from ac≤q.

**The lower bound for the matching of all parameters.** [the aforementioned decomposition into constructs](thm-five-sixteen.md#problem4-five-global-sixteen) has been presented item by item as follows: min(q,14): q≥12 is constructed using a unified two-piece approach; q=6,7 utilizes the first two base surfaces; q=8, … ,11 are constructed using co-tail intervals. All of them employ two original letters, are strongly connected and exhibit synchronization. Moreover, S is an actually reachable image of Q; the size of the protected set is exactly equal to r. Therefore, the lower bound for binary cases matches the upper bound for any alphabet, resulting in (G14). In particular, the old gap in q=15 due to [14,15] has been closed.

This is a computational auxiliary proof that includes analytic reduction, complete finite computation, and the final elimination of paper-based exceptions. It is not a purely paper-based global proof, nor has it undergone formalization in the Lean framework or external peer review. The codimension ≤5 has now been fully determined; however, the remaining exact extremals for m≥6 and q≥3m, as well as the general conjecture Černý, remain open.

**Related checks.** [fifteen_low_cover_domains.cpp](../scripts/problem4/fifteen_low_cover_domains.cpp)
