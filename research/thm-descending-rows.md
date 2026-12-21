---
id: T-DESCENDING-ROWS
status: proved
statement: "For a nonempty family of nonempty equal-size sets of rational row rank r<n in a strongly connected synchronizing DFA, rows surviving through j have rank ≤r−j whenever any survive, and every exit costs ≤r."
requires: [L-TRAJECTORY-RANK]
---

# Strict descent of the safe row spaces

[Route](main-transversals.md) · Uses [L-TRAJECTORY-RANK](lem-trajectory-rank.md)

<a id="problem4-descending-safe-row-spaces"></a>

**Analytic lemma; no restrictions on codimension or graph structure.** Suppose a strongly connected synchronizing automaton has n states, and ℱ is a non-empty family of independent sets of equal size. The rational row rank of W=span{χ_R:R∈ℱ} is r<n. Let d(R) denote the shortest word length at which the automaton exits ℱ for the first time; compression is also considered an exit. Then, for each j≥0, if ℱ_j={R∈ℱ:d(R)>j} is non-empty, it holds that

$$
 \boxed{\operatorname{rank}\mathcal F_j\le r-j,
 \qquad \max_{R\in\mathcal F}d(R)\le r.}\tag{DSR}
$$

The real ℱ here is a family of state sets; it is essential not to confuse the compressed zero-row with the linear image that carries multiplicity.
The size remains unchanged for the prefix that has not yet been exited, hence χ_R M_w=χ_{Rw}; only under this condition does the following linear reduction hold.

Define W₀=W recursively.
W_{j+1}=W∩⋂_{a∈Σ}{x:xM_a∈W_j}.
Thus, W_j is precisely composed of vectors in which all words of length ≤j are sent to W, representing a chain of descending subspaces. If W_i=W_{i+1} is considered, it remains unchanged for each letter. If it also includes vectors x with non-zero quality μ=∑x_q, then multiplying x by the reset word yields μe_p. Furthermore, utilizing the property of strongly connectedness, it is possible to proceed from p to each q, thereby deriving all e_q∈W_i, which leads to a contradiction with W_i⊆W and r<n.

If R∈ℱ_j, then χ_R∈W_j, and the quality |R|>0 is also satisfied. Therefore, the first j reductions are all strict, leading to dim W_j≤r−j and thus the first equation; by taking j=d(R)−1, we obtain the second equation. Exit can always occur:
Otherwise, all word images would lie within W, leading to the same contradiction regarding invariant subspaces mentioned above.

**To be used in conjunction with forward growth.** If d(S)≥D exists, then for all length ≤D−j−1 values of 0≤j<D and S, their images all belong to ℱ_j. The growth of the forward row space under strongly connected synchronization results in rank(ℱ_j)≥D−j. Therefore, if r=D is given, all the latter layers will necessarily have a rank of D−j.
This not only restricts the number of safe rows but also imposes constraints on their actual linear relationships.

**Complete small-domain control.**`exit_rank_control.cpp` Directly examine all 66281 binary automata with two to four states; among them, 18894 are strongly connected and synchronized. For all 1345548 non-empty families of sets of equal size with a corank less than n, calculate the shortest exit distance using the concept of actual set images. In all (DSR) cases, there are 177948 layers where the equality holds for the coranks. This finite control mechanism only serves to verify the implementation; any conclusions regarding n are derived from the subspaces discussed above.

## Verification sources

- [exit_rank_control.cpp](../scripts/problem4/exit_rank_control.cpp)
