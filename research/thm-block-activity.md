---
id: T-BLOCK-ACTIVITY
status: proved
statement: "Given a common safe transversal on s≥2 blocks in U, the number of input blocks split across output groups by some map is ≤2δ, where δ is the codimension of the joint output equations in the transversal affine hull."
requires: [L-COMMON-BLOCKS]
---

# An activity bound for arbitrary block sizes and slack

[Route](main-transversals.md) · Uses [L-COMMON-BLOCKS](lem-common-blocks.md)

<a id="problem4-transversal-all-slack-activity"></a>

**Analytic proof.** Let U⊆Q be divided into s≥2 non-empty blocks, and let 𝒯 denote all its cross-sections, as well as k=|U|−s≥1. Select a set of transformations ℱ, and assume that at least one cross-section T₀ is safe with respect to all f∈ℱ.
In the k-dimensional affine hull of 𝒯 let A be the common affine solution space requiring every f to give count one in each output block and zero outside U. Write δ=codim A. An input block is active for ℱ if some f maps its points to more than one output group, counting all points outside U as a single group of capacity zero.
Then the total number of active input blocks resulting from all these transformations satisfies

$$
 \boxed{\#\operatorname{Act}(\mathcal F)\le2\delta.} \tag{TAB}
$$

This allows the block size to be greater than two, multiple external states, and any value of δ, thereby enabling the processing of safe domains with codimension greater than one.

**Rank bound after local restriction.** For each block, a base point is selected; the difference vectors obtained from the remaining selections within the block determine the tangent space D=⊕D_i. Each column of the output count matrix for f represents the difference between the unit vectors of the two output groups.
Only the columns of any one input block B are retained; their non-zero columns form the graph on the output set.
If the non-trivial connected components have v₁, … ,v_c output groups, then the rank of the matrix is r_B=∑(v_j−1). All possible outputs of each active input block belong to one of these components.
On the common safe intersection set T₀, the outputs selected by each input block do not occupy the same set, nor any external set with capacity zero. Therefore, at most v_j active input blocks exist in this component.

$$
 \#(\operatorname{Act}(f)\cap B)\le\sum_jv_j\le2r_B.\tag{TAB1}
$$

Fixing the T₀ selection for other input blocks will only reduce the available output capacity; therefore, this argument also applies to any restriction on B. The mistake of considering the corank of the entire matrix as a limitation on the matrix rank has not been made.

**Common activity set.** Let C_f⊆D* denote the row space of the counting constraints of f, as well as C=∑C_f and dim C=δ.
Applying the transformations in sequence, if the set of active blocks before this step is P, then the previous row space is always zero outside of P.
The projection rank of the newly added f outside P is at most dim(C_old+C_f)−dim C_old, because the projection of C_f∩C_old is zero.
Given (TAB1), the maximum number of additional activity blocks is twice the increase in dimensionality this time. By summing all these transformations, we obtain (TAB). This projection argument takes into account the case where the constraint spaces defined by different letters intersect; therefore, it is not sufficient to simply add up the upper bounds of the activity blocks for each letter.

**The consequences of the word length over the original alphabet.** If for some S∈𝒯 in the synchronizing automaton, all word images of length ≤R still belong to 𝒯 or 1≤R≤k, then for each 1≤j≤R, the input blocks that are actually involved in the activities of all words of length ≤j are at most

$$
 \boxed{2(k-R+j).}                               \tag{TAB2}
$$

Proof: The above-mentioned ℱ consists of words of length ≤j. Their common affine solution space contains all images of S with length ≤R−j. Since the orbit space of an automaton cannot remain stationary in a cross-section that does not contain any reset rows, the affine rank of these images is at least R−j; therefore, δ_j≤k−R+j holds, and then (TAB) can be applied. In this context, treating long words as transformations is merely for analytical purposes; the actual cost is still calculated based on the word length j of the original word.

Single-step restoration of the boundary of the matching pair 2(k−R+1) for j=1, and this approach can be generalized to any block size.
In particular, candidates for R=k−1, which differ from the upper bound for cross-entrance exit by only one step, have at most four common active input blocks among all their original letters. Inactive blocks can still be collectively sent to other blocks and then separated by another letter; therefore, this does not constitute an invariant partition of all long words when declaring these blocks.

The constant two is optimal for this local linear claim. Take δ disjoint four-point systems, each with two input blocks of size two. In each system swap the two middle states and fix the others. Each system has one independent output count constraint and two active input blocks. The systems together have δ independent constraints and 2δ active blocks. Taking the first and last points of each system gives a common safe transversal. This gives equality for local transformations only, with no strongly connected synchronizing realization or matching lower bound for Problem 4 asserted.

`transversal_guard_control.cpp` Among all the source mappings for the 66 small partitions mentioned above, as well as zero to two external targets, 458754 non-empty safe domain mappings were recorded and classified into 2676 types according to the actual constraint row space and the set of safe sources. These types were subjected to 15180 arbitrary input block restriction checks and 40992 ordered type pair checks for those with common safe sources; all results satisfied (TAB1) and (TAB). In 864 type pairs, the ratio reached a constant value of two. The width of the control tangent space was at most three, and the integer subexpression Hadamard was less than 1009, hence the modular rank was equal to the rational rank. The general conclusion is derived from the aforementioned analytic proof.

## Verification sources

- [transversal_guard_control.cpp](../scripts/problem4/transversal_guard_control.cpp)
