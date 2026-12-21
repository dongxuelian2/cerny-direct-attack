---
id: T-SINGLE-EXIT
status: proved
statement: "Under saturated reachability through k=|U|−s≥1 in a strongly connected synchronizing DFA, if Sw remains a transversal of s≥2 blocks in U⊊Q then all exits originate at one z and all nonfull single-letter safe domains forbid exactly z."
requires: [T-FORBIDDEN-ACTIVITY, L-SATURATED-UNION]
---

# The unique exit state of a transversal family with proper support

[Route](main-transversals.md) · Uses [T-FORBIDDEN-ACTIVITY](thm-forbidden-activity.md), [L-SATURATED-UNION](lem-saturated-union.md)

<a id="problem4-proper-transversal-single-exit"></a>

**Analytic proof; applicable for any block size and any number of external states.** Suppose U⊊Q is divided into s≥2 non-empty blocks, and 𝒯 represents the union of all cross-sections of these blocks, namely k=|U|−s≥1. If for some S∈𝒯 in a strongly connected synchronizing automaton, all word images of length ≤k still belong to 𝒯, then there exists a unique state z∈U that satisfies the following condition:

* Every transfer from U to Q\U using the original letter has z as the source;
* All non-trivial single-letter safe domains are precisely {T∈𝒯:z∉T};
* Among all the input blocks, only the one containing z is capable of spanning multiple output blocks; for all other input blocks, each letter corresponds to an entire output block within U.
* The shortest state path from S to z is precisely k, and the shortest path leading outside U is precisely k+1.

The second item here states that “unique” refers to the common source for all outgoing transitions, and does not require that there be a unique outgoing letter or a unique external target. The block containing z contains at least two points.

**Proof.** Add a group Q\U with a capacity of zero to the output set; the capacities of all other groups are set to one.
The proof using affine coordinates from the previous section remains applicable: when rank(H_f)≥k, the rank of the output difference matrix is at most one, and non-zero columns involve only two groups. If an active group is outside U, the total capacity of these two groups is only one, so at most one input block can be active; the relaxed domain must exactly disable one of these states. If no source state is mapped outside U, then the situation reverts to the three cases discussed in the previous section. In particular, for any letter in rank(H_f)≥k that has an outgoing transition, there is exactly one state in U that corresponds to this transition.

In the full state space, take W={x:s blocks such that they are equal; for the remaining U blocks, set their external coordinates to zero and set } and dim W=k+1 accordingly.
It still contains no reset vector. The descending-space and forward-growth argument therefore gives dim W₁=k, rank at least k for every H_f, and equality of all nontrivial H_f. Since U⊊Q, strong connectivity supplies a letter with an outgoing transition. Its safe domain forbids one point z. All other nontrivial safe domains must forbid this same z, so none has two active blocks. Any letter leaving U can do so only from z. A letter safe on the whole family cannot leave. This proves the first three assertions.

Choose a letter taking z outside U. Reaching z from S in fewer than k steps and appending that letter would leave U within k steps, contradicting the slow-transversal hypothesis. Conversely, a shortest state path from S to z cannot first leave U, since the first exit must already pass through z. After its initial vertex this path can use at most the k points of U\S. Thus the shortest arrival time at z is k and appending the exit letter gives k+1. Indeed, the reachable unions at depths 0,…,k stay in U and grow by at least one point per step, ending at U. Each of those k steps adds exactly one state and the last adds z.
