---
id: T-FORBIDDEN-ACTIVITY
status: proved
statement: "For the same system, if the actual common safe transversals have affine codimension c and e input states ever leave U, at most 2c−e blocks are active."
requires: [T-BLOCK-ACTIVITY]
---

# Forbidden states and all saturated safe layers

[Route](main-transversals.md) · Uses [T-BLOCK-ACTIVITY](thm-block-activity.md)

<a id="problem4-proper-support-guard-tower"></a>

**Analytic proof.** Adopt the partitioning U, as well as the cross-section families 𝒯 and k=|U|−s from (TAB).
For any family of transformations ℱ that share a common safe intersection set, let 𝓗⊆𝒯 denote the actual common safe set, c=codim aff(𝓗), and let E represent the union of all input states that are sent from at least one f∈ℱ to U, e=|E|. Then

$$
 \boxed{\#\operatorname{Act}(\mathcal F)\le2c-e.} \tag{FTA}
$$

Here, c refers to**affine span of the actual safe intersection set** Its codimension cannot be replaced by the codimension δ defined solely by real-valued counting equations in (TAB); the non-negative coordinate constraints will also cause the two to differ.
For example, blocks {b₀,b₁,b₂} and {x}, with b₀ and x remaining unchanged, b₁ and b₂ are both sent outside U.
The counting equation contains only y₁+y₂=0, hence δ=1; the actual relaxed domain only allows b₀, therefore c=e=2, and there indeed exists an active block. Incorrectly using 2δ−e will result in a value of zero.
Proof: Each block contains at least one common safe choice that can serve as a starting point. For each state in E, setting the value to zero on all rows in 𝓗 results in e independent coordinate constraints, thus satisfying e≤c. After removing these choices, the dimension of the input tangent space becomes k−e; the joint rank of all output count constraints in this space is at most c−e, since they still contain aff(𝓗). The output blocks remain the same as the original U blocks, and the removed input states are not mistakenly considered as prohibited from being output. Reapplying the (TAB1) output group association graph and common projection proof to these reduced input blocks yields at most 2(c−e) active blocks. By restoring E, at most e new input blocks can be activated, resulting in (FTA). More precisely, if E encounters b_E blocks, the upper bound is
2(c−e)+b_E.

This local coefficient equality holds for any 0≤e≤c: among the e two-point input blocks, each one has one option to be sent outside while the other remains in a safe state; the remaining c−e groups are constructed by exchanging two two-point blocks from (TAB). All components are mutually disjoint, with a codimension of c for the relaxed domain, e for the outgoing states, and 2c−e for the active blocks. Fixed single-point blocks can be added when necessary to ensure compliance with s≥2. This is a local transformation equality and cannot be used as a lower bound for matching the extreme values of the original automaton.

**Enhancement based on the original word length.** Assume now that the automaton is strongly connected. For U⊊Q, S∈𝒯, and all words of length ≤R, their image under the function still forms a cross-set, namely 1≤R≤k. For 1≤j≤R, let ℱ_j represent all actual words of length ≤j, and define

$$
 E_j=\{q\in U:\exists |w|\le j,\ qw\notin U\}.
$$

here**synchronization is not required** It is strongly connected, and U is a proper subset, ensuring that the reachability levels 0, … ,R−j increase strictly at each step; at each level, an actual image containing new states is selected, resulting in rows that successively have new non-zero columns. Therefore, the linear rank is at least R−j+1, and the affine rank is at least R−j. All these images are safe with respect to ℱ_j, hence c_j≤k−R+j. On the other hand, performing a reverse reachability analysis starting from the non-empty set Q\U results in an increase of at least one state at each step; during the first R steps, S is never added, thus e_j=|E_j|≥j. Therefore

$$
 \boxed{\#\operatorname{Act}(\Sigma^{\le j})
       \le2(k-R+j)-e_j\le2(k-R)+j.}              \tag{FTA2}
$$

In this case, the set of active elements consists of the union of all word over the original alphabet with word length ≤j, including compound words and those auxiliary states that have not been independently renamed. The single-step boundary decreases from 2(k−R+1) to 2(k−R)+1; for example, at time R=k−1, at most three common active input blocks are present. Such an enhancement requires true support and strongly connected properties and cannot be applied to U=Q.

**All saturated safe layers.** If R=k, then for every j≤k, there exists c_j=e_j=j.
Thus, the affine span of the actual safe family is exactly equal to the entire coordinate plane after removing the selection of E_j.
All counting equations hold consistently on this surface; therefore

$$
 \boxed{\mathcal H_j=\{T\in\mathcal T:T\cap E_j=\varnothing\},
 \quad |E_j|=j.}                                \tag{SGT}
$$

and the input blocks in which all words of length ≤j act together**precisely those blocks that encounter E_j**.
On the faces where E_j is removed, the rank of the counting constraint is zero, so the other blocks are inactive; conversely, if a member of E_j is sent out of U by a short word, while a member of S within the same block remains in U, then that block is indeed active.
Expressed using the sequentially added points z₁,, … ,z_k in the next section (SRU), it can also be obtained that…

$$
 E_j=\{z_{k-j+1},\ldots,z_k\}.
$$

Since none of the reachable points in the previous k−j layer can leave within the j step, their complement exactly consists of the j points.
Therefore, the single disabled state of j=1 corresponds only to the first layer of the entire safe layer chain; the safe family of j=k is precisely {S}. This does not extend the true support intersection hypothesis to any family of maximum independent sets.

**Short words share the same set of block permutations.** It is agreed that E₀=∅. When R=k is saturated, for each word w of length j≤k, there exists a unique block permutation π_w such that

$$
 (B_i\setminus E_j)w\subseteq B_{\pi_w(i)}.
$$

Since each reduced input block in (SGT) is still non-empty, and selecting points one by one always results in a safe outcome, changing the selection of a particular block while keeping other blocks unchanged does not affect the total number of output blocks. Therefore, each reduced block will only be included in one output block; the output blocks corresponding to different input blocks must be distinct. This also indicates that using any larger j≤k to define the permutation of the same word will yield the same result.
If |u|+|v|≤k, then π_uv=π_v∘π_u: For any x∈B_i\E_(|u|+|v|), there exists xu∈U\E_|v|; otherwise, a suffix of length ≤|v| would cause x to be excluded from U, which contradicts the definition. The block inclusion relationship between these two terms can be used in this order. Therefore, the block behavior of these short terms is determined by the same set of permutations of the original letters; it is not possible to select mutually incompatible permutations for each term individually.
This merely asserts the common effect within the specified range of word lengths; it does not claim that U closes under words of arbitrary length, nor does it serve as a theorem for the quotient or complete implementation of a full-state automaton.

**The actual equality construction for each k≥2.** Take U={0, … ,2k−1}, the external point v=2k, the partition {i,i+k} ( 0≤i<k ), S={0, … ,k−1}, z=2k−1. Let a alternate with U while keeping v fixed; for b, keep all other points fixed except zb=v and vb=z−1. This binary automaton is strongly connected:
a Rotate all U elements, and connect b to z→v→z−1. For b² on U, only merge z into z−1, and also consider Qb²=U\{z}. Use direct recursion to obtain the reset word and the resulting word.

$$
 Qb^2(ab^2)^{k-1}a^{k+1}=S,\qquad
 Qb^2(ab^2)^{2k-2}=\{z-1\}.
$$

Specifically, for 0≤t≤2k−2, we have Qb²(ab²)^t={t,t+1, … ,2k−2}: The initial state is obtained by the unique merging of b². Each time, a shifts the interval to the right first, and then b² moves the end point z back to z−1. This recursive process also proves that the above rule is valid for all k.

The first occurrence of z requires k times a; previously, b was always equal to the current set. Therefore, all S images of length ≤k are intersection sets, and the shortest exit word a^k b has a length of k+1. After adding b for the first compression, we obtain c(S)=k+2. Among words of length ≤j, a^t b (and 0≤t<j ) activate j different blocks respectively, matching the upper bound of j given by (FTA2). Thus, at R=k, the common active set indeed equality holds for all k with respect to the original automaton over the binary original alphabet, strongly connected, and safe family. However, its compression value is only k+2.**It is not the construction of matching extreme values for the unsolved region Problem 4.**.

The synchronization assumption can indeed be omitted; it is not implicitly derived from the other conditions. Maintaining the same U, partitioning, and S, we use a letter rotation sequence Q={0, … ,2k} instead. This is a strongly connected permutation automaton, so synchronization is impossible; however, the first k images of S are still subsets of U, E_j remains the last j element of U, all safe layers still satisfy (SGT), and there are j blocks that are simultaneously active. It does not constitute a lower bound for Problem 4 that can reach the initial state, because a permutation automaton cannot traverse from Q to this state S.

`transversal_guard_control.cpp` Verify (FTA) on the aforementioned 458754 non-empty safe mappings, and also check all 40992 pairs of common safe types; among them, 34644 pairs have an external disabled state, while 4236 pairs achieve equality holds that include e>0. Mappings with the same type but different external states should be combined first, as they have the same safe set and constraint space, making the joint verification still valid.
`proper_guard_tower_control.cpp` Verify the strong connectivity of k=2, … ,20, the actual arrival times and reset values mentioned above, the accurate exit length k+1, as well as the compression length k+2. Compose all 7122 character mappings in a total of at most min(k,8) steps, and perform 90112 security checks on all intersections of k≤12.
These letter mappings were also carefully verified to ensure the common output blocks of the reduced blocks and the step-by-step composition of letter permutations were correct.
Additionally, check the number of active blocks in the non-synchronous single-cycle constructions k=2, … ,20, and perform 90112 safety layer verifications on all cross-sections of k≤12. The general k conclusion regarding the construction is derived through the aforementioned analytic proof.

## Verification sources

- [transversal_guard_control.cpp](../scripts/problem4/transversal_guard_control.cpp)
- [proper_guard_tower_control.cpp](../scripts/problem4/proper_guard_tower_control.cpp)
