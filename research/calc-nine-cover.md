---
id: C-NINE-COVER
status: computer-assisted
statement: "At n≥16 and defect five, delay ≥15 forces τ(P₉)=4. The five-cover branch has 2,294 core classes, allowing up to seventeen maximum rows."
requires: [T-THREE-UPPER, L-LOW-COVER, L-TRAJECTORY-RANK]
---

# The layer-nine split for fifteen steps

[Route](main-five.md) · Uses [T-THREE-UPPER](thm-three-upper.md), [L-LOW-COVER](lem-low-cover.md), [L-TRAJECTORY-RANK](lem-trajectory-rank.md)

**Later result.** See [the exact codimension-five theorem](thm-five-exact.md) for the final bound. The domain below is an intermediate step.

<a id="problem4-five-fifteen-domains"></a>
Take n≥16, m=5, and c(S)≥15 for now.
C₃≤9 is given τ(P₉)∈{4,5}. If τ(P₉)=5, then the S with depth ≤5 that image covers Q is the maximum independent set, and its row rank is at least six; therefore, all graphs with six to ten vertices and a maximum degree of five are still used, but the lower limit on the number of edges is nine. Among the complete geng flows, there exist exactly in 1249939 graphs**2294 class** satisfy the conditions. Two nine-edge graphs have seventeen maximum independent sets each. The former fourteen-row capacity assertion was inapplicable and has been raised to seventeen. The first comparison of generators stopped at this assertion and supplies no complete check. After the correction the comparison completed normally on all 2,294 types and all signatures and core arrow unions agreed. A separate full-domain power identity test also finished normally over all 2,294 types, covering every identity injection with at most two crossings per original map.
It does not replace the analytic proofs for the other cross-entry numbers, nor is it based on the exclusion of common distances. For single letters, the source rank remains five, the row exit threshold is six, and the corank of the kernel does not exceed three. This is established based on the special cases of the original letter in (RD1) and C₄≤11.
The upper bound 2·1+11=13<15 corresponding to corank four.
It remains safe even when raised to the fifth power; only for the first power is it required that the corank be at most three, and for subsequent powers, at most four.
This is different from the requirement that the corank decreases by at most three in the first two powers for a sixteen-step candidate. The corresponding program accepts `5 6 9`.

**The case where the vertex cover number is five has been completely ruled out.** The 72 non-overlapping intervals sequentially cover the specification numbers 0, … ,2293 (the first 71 intervals belong to category 32, and the last one belongs to category 22 ); all sub-processes end normally with a code of zero.
For each interval, the processed count, start index and number of terminal joint vectors were checked. The domain has neither gaps nor overlaps. The joint and strongly connected vector counts are both zero. Eight outer workers with single-threaded generation per type took 3,314.828 seconds of wall time. The separate generator and small-crossing power tests above cover all 2,294 types. The distance step uses layerwise row assignment and an equivalent CaDiCaL pair encoding. There is no independent end-to-end implementation or Lean formalization of this step. Thus every remaining fifteen-step candidate must satisfy

$$
 \boxed{\tau(P_9)=4.}                             \tag{F15-C4}
$$


If τ(P₉)=4 is chosen, then the later layer takes P₁₁; its largest independent set D has a row rank of at least four and at most two elements are omitted. (AMH5) provides a total naming support of at most eleven, hence the core of the earlier layer also has at most eleven elements.
Using the same fixed four-point cover generation method, the lower bound on the number of edges is reduced from ten to nine, resulting in**4658 class**.
Each row is still either a one-point deletion from an early maximum set or a nonextendible near-maximum set. Each early maximum set supplies at most two late rows. Full closure generation retains every possible identity for the omitted isolates and allows two unseen points. The older exit filter for a single unseen point is inapplicable.
(ENT) Exclude the two types of early-layer graphs that cannot be entered from a common isolated vertex; for the remaining graphs, this condition is exactly satisfied.**3248981 ones** The closure domain contains at most thirteen rows. The complete static execution ended successfully, taking 5.327 seconds.
These are necessary families of graphs.**It is not 3248981 automatons.** For the complete exclusion of subdomains thereafter, see [codimension five exact value](thm-five-exact.md#problem4-five-exact-fourteen).

For the entire branch that consists solely of the largest set and exactly two or three exceptions, there are already analytic proofs with all parameters provided in [closure under two exceptions](thm-two-exceptions.md#problem4-two-exception-closure) and [closure under three exceptions](thm-three-exceptions.md#problem4-three-exception-closure).
Among the 521 type kernels and 7960 original domains, 7519 domains that originally required dynamic checking are directly excluded by these two theorems. The calculation of the historical global domain is retained for independent verification; for the remaining cases, computational assistance is still used for proof.

`fifteen_low_cover_domains.cpp --control` Conduct independent comparisons between all 33792 labeled graphs and the cover generation processes at 5 and 6 o’clock; for each generated class, directly traverse all candidate row subsets for at most two newly added isolated vertices, and compare them item by item with the results obtained from closure traversal. Recalculate the maximum independent sets on the actual graphs with two or three common isolated vertices. The entire process was completed in 6.836 seconds.
At point 11, there are 66 co-occurrence coordinates that include the diagonal. Therefore, 128 bits are used instead to avoid truncating the highest coordinate. The change in the largest row family in the later layer amounts to at most ten points. Each row is equivalent in the changed portion, and the common member columns are non-zero multiples of the sum of the changed columns. Thus, the actual row rank is at most ten. The bound for the ten-order submatrices established for matrices with rank modulo 1009 still applies; it has not been arbitrarily extended to any eleven-order matrix.
When the variable part is empty, there is only one non-zero row, and the conclusion still holds. After replacing the 128 bits and performing the sixteen-step old static domain analysis, the number of elements that remain unchanged is still 1000088, and the number of overlapping petals is still 121.

During the dynamic phase, D is required to have a single-letter safe source rank of at least three, a row exit threshold of four, and a distance between pairs of points on layer nine. Due to H−h=2, each actual letter square must ensure that all rows corresponding to D are sent to an independent set within graph G; in this case, the aforementioned [Necessary condition for identity matching to hold in square form](lem-four-action.md#problem4-twelve-actual-two-step) approach can be applied.
The implementation requires only the existence of a consistent matching of anonymous identities. It remains a relaxation and does not check mixed words in different letters. Every surviving necessary vector would still require exclusion or realization.
The only surviving domain in which the following code can execute correctly has been ruled out by the complete multi-paper analytic proof.

## Verification sources

- [fifteen_low_cover_domains.cpp](../scripts/problem4/fifteen_low_cover_domains.cpp)
