---
id: L-KERNEL-BUDGET
status: proved
statement: "In a synchronizing DFA with incomplete P_h every word of length 1≤ℓ≤h with nonempty fibre sizes k_i satisfies ∑binom(k_i,2)≤|P_h|−h+ℓ."
requires: [L-GLOBAL-LAYERS]
---

# An independent SAT encoding of pair distances

[Route](main-five.md) · Uses [L-GLOBAL-LAYERS](lem-global-layers.md)

<a id="problem4-pair-distance-sat-equivalence"></a>

<a id="problem4-short-pair-kernel-budget"></a>
**Unified budget for short-pair layer-by-layer kernel partitioning.** In a synchronizing automaton, if P_h is not yet complete, then for any actual words w, 1≤ℓ=|w|≤h, let the sizes of their non-empty kernel fibres be denoted as k₁, … ,k_t. It holds that…

$$
 \boxed{\sum_i\binom{k_i}{2}\le |P_h|-h+\ell.}       \tag{KPB}
$$

Proof: These interior points of the kernel all belong to P_ℓ; synchronization ensures that at least one additional edge is added in each distance layer from ℓ+1 to h, hence |P_ℓ|≤|P_h|−h+ℓ is also included. This conclusion relies solely on the property of synchronization, without being constrained by the number of letters or depending on S or any protected sets. It differs from the case of ∑(k_i−1), where the corank is less than the number of elements; in that scenario, the large kernel fibres would consume a larger number of edges in the first layer.

After `low_cover_actions.cpp` enabling the earlier-layer parameters h, the conditions of ℓ=1 are directly applied during the generation of kernel partitions. Subsequent joint entrance budgeting and all single-step goal checks are carried out as usual. The generation domains for those layers where the layer parameters have not been enabled remain unchanged. Thus, the two-step security mechanism involving the independent set of the later layer is not implemented here.
For the application of long words (KPB), the same actual transformation must be used; anonymous outputs cannot be freely matched.
Both generation orders share this kernel partition test. Agreement alone cannot establish the validity of that filter. Its justification comes from the preceding inequality and the additional positive controls.

Point by point, the control of the small automaton over BFS is applied to check the 57582 actual short-pair layers on the 18894 strongly connected synchronizing binary alphabet with two to four states; it is ensured that all original letters satisfy condition (KPB).
When the twelve-state Černý is in control under h=8, both generation sequences yield 1984 mappings and 972 signatures, while retaining the two original letters and their state arrows. The unfiltered original domain still consists of 133579 mappings and 4117 signatures; moreover, the reduced relaxed domain is not considered as a category of actual automata.

**Early verification of the joint budget.** The proof for (JEN) has already provided the budget for μ+F, which can be retained during single-step generation, rather than simply using separate entrances and merging upper bounds. For h≥2ℓ, the set of merged pairs must not intersect with the set of forced target edges in the later layer, and moreover

$$
 \mu+F\le |P_h|-h+2\ell,\qquad
 |E(G[I])|+|N_G(I)\setminus I|+
 \sum_i\binom{k_i-1}{2}\le |P_h|-h+2\ell.          \tag{JEN+}
$$

The second formula is obtained from the input quantities ≤d+F and μ−d=∑binom(k_i−1,2). It is a direct consequence of the previous proof; it should not be mistakenly assumed that the input quantities refer to F, leading to the use of the incorrect budget “input quantity +μ ”. The program first filters the inputs according to μ−d, which is divided based on the kernel, and then checks for the overlap between the merged pairs and the forced later-layer edges, as well as μ+F. The same necessary condition applies in both cases of generation order.
The control check for the complete small automaton successfully passed for 77376 actual letter instances, — short-pair graph layer instances, and 3648 non-empty entrance instance instances. In the case of twelve-state positive control, 1984 mappings were initially selected, and then 1459 of them were rejected; the remaining mappings were merged into 290 signatures. Both methods produced the same result, and both the original letters and state arrows were retained. The original domain without layer filtering remained unchanged.

## Verification sources

- [low_cover_actions.cpp](../scripts/problem4/low_cover_actions.cpp)
