---
id: T-FOUR-EXACT
status: computer-assisted
statement: "For strongly connected synchronizing n≥11 every (n−4)-set compresses within 11. For all 1≤r<n−4, F_bin=F=min(n−r,11) at defect four."
requires: [T-FOUR-TWELVE, T-SEVENTH-LAYER, C-FOUR-DOMAINS, L-FOUR-ACTION, T-TWO-BLOCK, T-COFINAL, T-FIRST-FACES, L-UNIVERSAL-BOUNDS]
---

# Exact codimension-four values and eighteen steps at codimension five

[Route](main-four.md) · Uses [T-FOUR-TWELVE](thm-four-twelve.md), [T-SEVENTH-LAYER](thm-seventh-layer.md), [C-FOUR-DOMAINS](calc-four-domains.md), [L-FOUR-ACTION](lem-four-action.md), [T-TWO-BLOCK](thm-two-block.md), [T-COFINAL](thm-cofinal.md), [T-FIRST-FACES](thm-first-faces.md), [L-UNIVERSAL-BOUNDS](lem-universal-bounds.md)

**Current scope.** Use the exact codimension-four result here. The later [codimension-five theorem](thm-five-exact.md) improves the transferred bound to fourteen.

<a id="problem4-four-exact-eleven"></a>

**Computer-assisted upper bound and analytic lower bound.** For a strongly connected synchronizing automaton over any finite alphabet, for every set |S|=n−4, when n≥11, the condition c(S)≤11 is satisfied; it is not required that S be an image that can be reached.
Therefore, for all legal parameters n≥6 and 1≤r<n−4 of the original problem,

$$
 \boxed{F_{\rm bin}(n,n-4,r)=F(n,n-4,r)=\min\{n-r,11\}.}\tag{G11}
$$

**The computational dependencies that have been replaced.** [closure under two exceptions](thm-two-exceptions.md#problem4-two-exception-closure) and [non-intersecting exchange holes](thm-disjoint-holes.md#problem4-disjoint-exchange-holes) eliminate all 196 named domains belonging to the fifteen types of kernels within the seven-layer low vertex cover number regions, as demonstrated in the analytic proof. The proper operation of the following 10142 domains confirms the accuracy of the original calculation of the vertex cover number.
These 196 domains can now directly utilize the aforementioned general theorems.
[Theorem on Two-layer Safe Family for Common Holes](lem-common-hole-two-layers.md#problem4-common-hole-two-layer-bound), [layer capacity](lem-pair-capacity.md#problem4-safe-family-layer-capacity), [double-deletion hole closure](thm-two-deletions.md#problem4-common-hole-two-deletion-bound), [star shortest path](lem-star-geodesics.md#problem4-common-hole-star-geodesics), [kernel forcing for later-layer exceptions](lem-star-kernel.md#problem4-common-hole-late-kernel), [Proof by single-deletion row](thm-star-three-rows.md#problem4-common-hole-one-deletion-A), and [Analytic classification of the whole core](thm-common-hole-core.md#problem4-common-hole-complete-core) collectively replace all fourteen domains of the common-hole core, resulting in a total of sixteen complete kernels and 210 named domains.
[whole-core theorem for the doubleton case](thm-double-core.md#problem4-doubleton-complete-core) By replacing another core eleven-domain, the current combination consists of seventeen complete cores and 221 named domains in total.
[Theorem on the Deletion of Isolated Vertices in Triangular Exchange Ports](thm-triangle-star.md#problem4-triangle-exchange-isolated-hole) Additionally, two domains of the eighteenth core are replaced, resulting in a total of 223 domains; not all eleven domains of this core have been taken into account.
For other domains, the corresponding dynamic exclusion methods are still applicable.
The original calculation result was not renamed as a pure analytic proof covering the entire domain.

**A complete dependency chain for the upper bound.** Suppose c(S)≥12. For τ(P₇)≥4 the 91 graph types of (T12a) exclude the candidate. Otherwise (T12b) gives τ(P₇)=3 and τ(P₉)=4. The support bound for actual short words, (LCS9), (T12c) and the complete 117-type graph classification place all late maximum independent sets D in 10,142 named domains. Each has at most ten named points, so n≥11 guarantees a nonempty common set of isolates. Every actual letter projects into the one-step domain.
The actual point-to-point distance, row exit distance, bidirectional short-pair graph, and the square of the same letter satisfy all the necessary conditions discussed in the previous section.
Therefore, it can be concluded that the relaxed common distance vectors are sufficient to exclude actual automata. There is no need to reverse-engineer these vectors, nor is it necessary to satisfy the two-step condition of including all possible combinations of different letters.

All the non-overlapping intervals listed below have been checked, and the results after filtering are all zero:

| complete domain numbering interval | domain size | dynamic necessary condition for use | final remainder |
|---|---:|---|---:|
| 0–1413 | 1414 | Single-step common distance and true kernel exit | 0 |
| 1414–1672 | 259 | plus the short-pair graph of the binary quotient | 0 |
| 1673–2650 | 978 | plus the square of the same letter | 0 |
| 2651–4999 | 2349 | common distance, short-pair graph, square | 0 |
| 5000–7499 | 2500 | idem | 0 |
| 7500–10141 | 2642 | idem | 0 |

The first three rows merge the completed sub-intervals respectively. After identifying the surviving domain, the re-checks and mid-process partitioning are all initiated from the domains that have not yet been excluded, without skipping any stop points. The number of common vectors in the last three intervals is 0, 116, and 9 respectively, and all these values become zero after filtering through the quotient graph. The corresponding execution times are 527.949, 652.976, and 1311.222 seconds. The reason why the partitioning process results in `PARTIAL` being printed is that a single iteration did not cover all domains.
In conclusion, using the complete union of the aforementioned non-overlapping intervals, the sum of the domain sizes is 10142.
All intervals were compared using two complete sets of single-letter generators and the two common distance measures.
The last domain 10141 was successfully completed, and the final exit code of the process was zero.

By combining the analytic proof of the necessary condition with the calculation of the vertex cover number, c(S)≥12 can be ruled out, thus obtaining c(S)≤11.
This derivation does not rely on the domain calculations of 1988 based on C₄≤12 earlier on, nor does it depend on the exclusion of certain entrance flags for q=12 and 13. The original problem of n≤10 satisfies q=n−r≤9; the original avoidance or compression boundaries of ac(S,A)≤q are used to supplement these parameters; for n≥11, ac≤c≤11 and ac≤q are applicable.

**Matching construction for all parameters.** When q≥10 is taken, t=3, p=q−6≥4, and k=r−1≥0 from [unified two-piece construction](thm-two-block.md#problem4-two-block-proof) are selected. The number of states in this case is n=p+7+k=q+r.
|S|=p+3+k=n−4, |A|=k+1=r. Analytic proofs have already been provided for the potential function and methods to avoid the lower bound.
It is shown item by item that for the arrival word and the reset argument, strongly connectedness, synchronization, S reachability, and ac(S,A)=min(p+6,11)=min(q,11) equality holds. The compressed word is a⁶ba³b, with a length of eleven.
Avoid the word length q. The valid range of q≤9 is exactly q=5,6,7,8,9.
At q=5, when s=r+1, use the single-moving point and fixed kernel of [construction of the first two faces](thm-first-faces.md#direct-attack-avoid-compress-sharp-faces), and select k=r+1 and L=n−k+1=5; at q=6, when s=r+2, use the alternating timer of the double-moving points among them, and select M=q=6.
When q=7,8,9 is used along with [construction of cocurrent intervals](thm-cofinal.md#problem4-cofinal-proof), and g=q−5 and M=q−1 are taken, then n=r+M+1 and s=r+g+1=n−4 are obtained, as well as M≥2g and g≥2.
These respectively provide the binary lower bounds q for all the remaining legal parameters.
The binary lower bound matches the upper bound on any alphabet, thus proving (G11).
Taking k=0 and p=n−7≥4 again, the potential of all initial point pairs is eleven; therefore, the pure compression extreme value is also eleven in this case ( n≥11 ). The value of ac is not used to replace the lower bound of pure compression here.

**Adjacent codimension lemma.** When n≥11, each set (n−4)- can be compressed within eleven letters; thus, τ(P₁₁)≥5. [Theorem on Complete Coverage with Codimension Five](thm-five-cover.md#problem4-five-cover-late-layers) provides C₅≤11+7=18. For n≤10, the original problem still involves q≤9; therefore, all valid parameters are satisfied.

$$
 \boxed{F_{\rm bin}(n,n-5,r)\le F(n,n-5,r)\le\min\{n-r,18\}.}\tag{G18}
$$

This step does not constitute a pure compression eighteen-step boundary of n=10, nor does it achieve an eighteen-step matching construction.
In this section, all parameters for codimension four are determined separately; subsequently, [Complete exclusion for codimension five](thm-five-exact.md#problem4-five-exact-fourteen) will further close the case of codimension five. The areas that are still open at present are m≥6 and q≥3m, and these do not constitute a sign that the entire Problem 4 problem has been solved. The upper bound has not been formalized in the form of Lean nor subjected to external peer review.

It is possible to uniformly enable more stringent conditions for reconstruction in the seven-layer low vertex cover number regions based on clean source code.

```sh
python3 run.py script scripts/problem4/low_cover_core_domains.cpp --layer 7 --domains --control
python3 run.py script scripts/problem4/low_cover_actions.cpp 0 10142 4 --layer 7 --control --actions --quotient --squares
```

## Verification sources

- [low_cover_core_domains.cpp](../scripts/problem4/low_cover_core_domains.cpp)
- [low_cover_actions.cpp](../scripts/problem4/low_cover_actions.cpp)
