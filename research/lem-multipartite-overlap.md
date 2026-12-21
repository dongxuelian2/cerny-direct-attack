---
id: L-MULTIPARTITE-OVERLAP
status: proved
statement: "In a synchronizing DFA with incomplete P_h equal to a complete multipartite core plus isolates J, h≥1, the parts cannot all admit intersecting-connected covers by nonempty sets R with R∪J independent in P_{h+1}."
requires: [L-LAYER-ENTRY]
---

# Intersecting covers on complete multipartite cores

[Route](main-five.md) · Uses [L-LAYER-ENTRY](lem-layer-entry.md)

**Later result.** See [the exact codimension-five theorem](thm-five-exact.md) for the final bound. The domain below is an intermediate step.

<a id="problem4-multipartite-overlap-exclusion"></a>
Let the complete P_h ( h≥1 ) of the synchronizing automaton consist of a complete multipartite graph on V together with its remaining isolated vertex J=Q\V, where the parts are V₁, … ,V_t, t≥2, and P_h is not a complete graph on Q. For each part V_i, assume that there exists a non-empty family of subsets ℛ_i that satisfy:

1. The union of ℛ_i is equal to V_i.
2. The graph with ℛ_i as the vertex and edges formed when the two sets intersect is connected;
3. Each R∪J ( R∈ℛ_i ) is an independent set of P_(h+1).

Therefore, the aforementioned situation is impossible. This conclusion holds regardless of the number of letters, states, or codimension, and it does not require that S be reachable, nor does it depend on strongly connectedness.

**Proof.** Fix any one of the letters f. Since P_h and non-edges cannot be merged in a single step, it follows that f is a one-to-one function on J, and Jf does not intersect with Vf; similarly, f is also a one-to-one function on each V_i. According to the third point, all (R∪J)f form an independent set with respect to P_h.

If Jf⊆J, then due to finiteness, it follows that Jf=J, and consequently Vf⊆V. Every Rf must belong to some particular part.
The intersecting R and R′ have intersecting images, so their images belong to the same class. Due to the connectivity and coverage properties of the intersecting graph, each V_if as a whole also belongs to the same class. Therefore, the images of point pairs within the same class are still non-edges, and the images of point pairs involving J are also non-edges.

If Jf∩V≠∅, then take one of its points, v∈V_j. Each (R∪J)f is independent and contains v, hence Rf∩V⊆V_j; according to the coverage properties of each family, it follows that Vf⊆V_j∪J and also Jf⊆V_j∪J.
The image of any G non-edge remains a non-edge, and it has been ensured by P₁⊆P_h that its endpoints do not merge.
In both cases, F_G(f)=∅ must hold. This holds true for all letters, which contradicts the necessary condition for the entrance in the previous section. Proof completed.

**The survivors core=447 and domain=0 reported have been excluded.** In the specification of the early layer numbering for 5..10, the graphs corresponding to mask=4185720 and named=8 are K_(4,4), while those corresponding to {0,1,2,3} and {4,5,6,7} are... The four rows (omitting all common isolated vertices J ) are as follows:

$$
 D=\{\{0,1,2\},\{0,1,3\},\{4,5,6\},\{4,5,7\}\}.
$$

Each set is exactly covered by two intersecting triples; therefore, the aforementioned analytic proof can be applied directly to h=9.
These rows belong to the independent set of P₁₁ within the candidate set, and are also independent with respect to P₁₀, thus satisfying the required safety assumptions. Therefore, they do not represent the actual fifteen-step construction process, but rather are false positives that previously needed to be relaxed.
Reconstructing the old model independently yielded the row exit distance (4,1,3,2) and five compatible signatures, confirming that the previous relaxation settings were indeed sufficient; `joint=1` represents the number of indicator values, not the total number of models.

**Complete single-domain finite check.** Both complete generation methods in this domain produced 1768 signatures each, with a total of forced=0. The first method involved paired generation; the second method prioritized independent target generation, while disabling early budgeting and certain square pruning techniques. After carefully verifying each complete signature and the directions of the quotient graphs, the process concluded successfully.
The latter reaches 11184 mappings and performs 11136 independent square identity checks. This computation only verifies this one domain; it does not increase the complete coverage of the other domains, nor does it serve as a substitute for the aforementioned analytic proof.
The abstract union of the new conditions SAT ensures that when checking the 100686 inputs individually, the results match those obtained through direct exhaustive search Bellman, among which 3570 are positive examples. Even when the domain-specific control based on the new conditions is disabled, all tests still pass, and the number of positive examples remains 8240. It should be noted that these abstract positive examples do not claim to be implementable as an automaton.
The formal driver checked this domain individually using `--core-index 447 --domain-index 0` and the process completed successfully for `selected_dynamic=1` and `joint=0`; however, its static global classification was not considered as part of the dynamic exclusion process for other domains.
The new entrance condition has been enabled at path `--joint-sat` of the fifteen-step driver. For the completed old binary representations across all domains, the old relaxation rules still apply, and the conclusions derived at UNSAT remain valid. The exclusion of the only surviving domain is based on the aforementioned analytic proof; therefore, there is no need to rerun all domains to combine these conclusions.
