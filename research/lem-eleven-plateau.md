---
id: L-ELEVEN-PLATEAU
status: computer-assisted
statement: "Under the fifteen-step defect-five hypothesis with an eleven-vertex P₉ core, P₉ has two adjacent maximum rows and P₁₀ a unique maximum row among them."
requires: [C-NINE-COVER, L-SHORT-HOLES]
---

# A persistent auxiliary maximum set on eleven early core vertices

[Route](main-five.md) · Uses [C-NINE-COVER](calc-nine-cover.md), [L-SHORT-HOLES](lem-short-holes.md)

**Later result.** See [the exact codimension-five theorem](thm-five-exact.md) for the final bound. The domain below is an intermediate step.

<a id="problem4-five-fifteen-eleven-plateau"></a>
Among the candidates n≥16, m=5, and c(S)≥15, if G=P₉ happens to have eleven non-isolated cores, then

1. τ(P₁₀)=4;
2. The complete family of maximum independent sets for G consists exactly of two row families R and T, which differ from each other by only one state.
3. P₁₀ has exactly one maximum independent set R₀∈{R,T}, and each original letter f satisfies this condition as well.
   R₀f∈{R,T}.

**Analytic proof.** If τ(P₁₀)=5, then take the earlier layer P₉, the later layer P₁₀, and window one.
(AMH) provides total naming support ≤10 for c(S)≥9+5+1, and this support includes all eleven non-isolated cores of G, which is contradictory. Therefore, the first point holds.

The vertex cover number of G is four; it has a near-maximum defect of one, and thus can support the deficiency δ=4·3−11=1.
[maximal family of deficit control](lem-support-deficit.md#problem4-support-deficit-maximum-family) specifies the maximum number of sets ≤2, and any two of these maximum sets differ by at most one element. P₁₀ The maximum sets are non-empty and are contained within the maximum family of G. Each row R₀ contains, for each letter, an independent element in P₉; therefore, R₀f still belongs to the maximum family of G, and its size remains unchanged.

If G has only one maximal set, and this set is closed under all letters, it violates the property of strongly connectedness.
Thus, G contains exactly two rows, R and T. If both of them are independent within P₁₀, then each letter will send both rows into {R,T}, thereby causing R∪T to return to itself. However, this still violates the property of strongly connectedness for |R∪T|=n−3<n. Therefore, only a single R₀ is retained in P₁₀, which completes the proof of all the conclusions.
This does not depend on a fixed number of letters, or the reachability of n or S originally.

More generally, if two consecutive short-pair layers have equal cover number, every one-letter image of a late maximum independent set belongs to the complete early maximum family. Thus we can branch on a single auxiliary late maximum set and let
**All letters share the same branch.** Here, it is not allowed for each letter to independently choose a different source R₀.
If the maximum row space of the earlier layer does not contain the reset vector, then the dimension of its first-order safe subspace decreases strictly.
This also imposes rank restrictions on general parameters; however, the inference in point eleven of this section only requires the aforementioned set closure argument.

`--plateau` Specifically applicable to the early-layer kernel at 11 o’clock: The domain that is unique among all maximal families is excluded through analytic proof; the domains of the two rows are checked separately for any common R₀ branches. The generator additionally retains the larger input row R₀, requiring that it retains all common isolated vertices and constitutes the largest independent set of G.
The original smaller D row still only corresponds to the near-maximal safe family of G; therefore, the row weights of the two cannot be interchanged.
This additional source is checked for both complete generation sequences; the calculation result must still end normally in order for it to be considered as a valid exclusion.

**Positive control.** In the twelve-state Černý synchronizing automaton, G=P₇ and D are taken as the seven-point maximal family of P₉, with P₈ serving as the unique eight-point maximal set as an auxiliary source. Both the original letters and the arrows are retained in the actual configuration.
When the number of letters allowed to cross over is ≤1 (including two actual letters), both methods generate 193848 mappings and 8126 signatures. After enabling the seven-layer budget, the original end-check process results in 16440 mappings, of which 14460 are rejected; with the budget increased, 1980 leaf nodes are obtained in both cases, and both methods still produce 728 signatures.
This tests retention of actual letters and agreement between two generators. Independent exhaustive coverage for arbitrary crossing counts is not claimed.
If the initially expanded positive control's unlimited cross-input exceeds the old 64 target capacity assertion, it is not considered to have passed.
What is specifically narrowed here is the control range. In the production domain at 11 o’clock, at most two maximum sets are allowed, and all the numbers that fall within these sets are still retained intact. Capacity failures are not considered as mathematical exclusions.

**The completed eleven-point double-omission matching branches.** The previous version fully covered all the early-layer kernels of type 90 and 3595 static domains. Among them, 864 of these domains were initially excluded based on necessary analytic proof conditions. For the remaining 1201 domains that involved both omission and six-point variations, all possible common exit paths and the generation of vectors with a distance of zero were checked one by one to ensure that the process would end normally with an exit code of zero. This matching process does not cover cases involving single omission domains on its own; it is used in conjunction with the subsequent calculations for single omission cases.
For tasks that originally did not have additional auxiliary sources, the 89 category should be completed first, while the remaining cases can be processed by reducing them to auxiliary sources.
