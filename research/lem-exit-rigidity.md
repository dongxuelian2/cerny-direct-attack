---
id: L-EXIT-RIGIDITY
status: proved
statement: "For the odd-cycle family with k≥2 in a synchronizing DFA, if some first exit takes ≥k+3, the distances are k−1 copies of one and one each of 2,…,k+3."
requires: [L-CYCLE-PRESERVATION]
---

# A single chain at maximal exit distance

[Route](main-odd-cycles.md) · Uses [L-CYCLE-PRESERVATION](lem-cycle-preservation.md)

<a id="problem4-odd-cycle-exit-rigidity"></a>

**Generally, these are the necessary analytic conditions for k≥2.** For the synchronizing automaton and F mentioned above, let d_i denote the shortest length for each member to leave F for the first time. Since all members of F have a size of at least two, synchronization ensures that these distances are finite. If there exists an d_i≥k+3, then

$$
 \max_i d_i=k+3,\qquad
 \{d_i:i=1,\ldots,2k+1\}_{\rm multiset}
 =\{\underbrace{1,\ldots,1}_{k-1},2,3,\ldots,k+3\}.\tag{OC-D}
$$

Proof: The synchronizing alphabet must contain at least one strange letter f. Each member of d_i≥2 must be mapped back to F by f, and the sharp example of odd cycles restricts the number of such members to at most k+2. The longest shortest exit path must necessarily pass through elements with distances max d_i, … ,2,1, so there must be at least max d_i−1 members with a distance of at least two. Therefore, max d_i≤k+3. When this bound is reached, there must be exactly one member for each distance in the range 2, … ,k+3, and all the other k−1 members must have a distance of one.

Thus, the support sets for each singular letter are exactly the same: they consist of those k+2 elements whose distances from each other are at least two. This derivation holds for any k and does not rely on finite cases for C7 or C9; it has not yet been proven that such distance layers are impossible for all k≥3. Below, we only consider the case where equality holds for two complete cycle lengths.
