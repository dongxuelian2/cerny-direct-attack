---
id: L-PERSISTENT-HOLES
status: proved
statement: "For synchronizing τ(P_h)=t, h≥1,C_t=h+1,n−t≥3, at most |B|+2|M| independent (n−t−1)-sets remain independent of that size under every letter, where M and B are the maximum and one-smaller maximal independent sets of the nonisolated core."
requires: [L-ADJACENT-DEFECT]
---

# Persistently omitted isolated vertices at equality of adjacent spectra

[Route](main-four.md) · Uses [L-ADJACENT-DEFECT](lem-adjacent-defect.md)

**Later result.** The [exact codimension-four theorem](thm-four-exact.md) gives the final bound. The reduction below has its own hypotheses.

<a id="problem4-low-cover-persistent-holes"></a>

**A propositional statement on paper, with any codimension.** In a synchronizing automaton, let τ(P_h)=t, C_t=h+1, h≥1, n−t≥3 be defined. Denote G=P_h, J as the set of its isolated vertices, ℳ as the family of largest independent sets within the kernel, and ℬ as the family of maximal independent sets in the kernel whose size is equal to α(G\J)−1, but which are not the largest such sets.
Let ℱ be the independent set in G whose elements all have word length n−t−1, and let D be the members of this set that remain in ℱ after passing through each letter. Then

$$
 \boxed{|D|\le |\mathcal B|+2|\mathcal M|.}\tag{LCS7}
$$

In addition, the total number of isolated vertices that members of D may omit is at most 2|ℳ|, and does not increase as |J| increases.
These isolated vertices must retain their original identities; this counting rule itself does not allow for renaming within compound words.

Proof: Each maximum independent set R=I∪J, I∈ℳ requires exactly h+1 steps of compression.
Take the first letter a of the shortest compressed word. It is a one-to-one function on R; Ra can be compressed within one step of h, and thus contains an edge G connecting uv. By using the argument based on the preimages of the same two endpoints as in the case of (LCS4), it can be shown that at most two elements from the subset |R|−1 of R, after passing through a, still belong to ℱ; therefore, at most two of them are also in D.

If any member of ℱ is not a maximal independent set, it is always possible to add one more point to it so that it becomes a member of R; the above count takes this case into account. If it is a maximal independent set, then it contains all isolated vertices, and its kernel part is exactly contained within ℬ.
The combination of these overlapping sets results in (LCS7); any overlap will only reduce the total number of elements. A set ℱ that misses a single isolated point z must necessarily consist of exactly I∪(J\{z}) elements, where I∈ℳ, hence the total number of labels for these isolated points is also governed by this same principle.
Synchronization also determines the distance ≤|D|+1 required to leave ℱ, such that for each S∈ℱ, there exists c(S)≤h+|ℬ|+2|ℳ|+1; however, this general counting bound is not necessarily superior to the original Frankl–Pin bound in all cases.

For the remaining thirteen branch steps, (G13b) exactly yields t=3, h=8, and C₃=9.
The actual S values for all depths ≤3 seem to belong to D; therefore, the omission of labels for their isolated vertices originates from the same fixed set, whose size is at most 2|ℳ|. After combining this with the eight-point tight core of (LCS6), both the graph kernel and these labels have finite bounds that are independent of the original n. It is still necessary to check the compatibility of the same set of actual letters, single-step outputs, and common distances; one cannot simply upgrade the limited number of labels to a complete exclusion.

On the six-, eight- and ten-state Černý automata and the earlier eight-state counterexample, `check_short_pair_core_bounds.py` independently checks seven admissible (t,h) choices using ordinary set families and actual transformations. These include cases with multiple maximum independent sets and genuinely omitted isolates. The program checks the two-deletion-row bound for each maximum set and verifies (LCS7). The proof above covers all parameters.

## Verification sources

- [check_short_pair_core_bounds.py](../scripts/problem4/check_short_pair_core_bounds.py)
