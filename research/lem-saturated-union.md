---
id: L-SATURATED-UNION
status: proved
statement: "In a strongly connected DFA let ∅≠S⊆U⊊Q and k=|U|−|S|≥1. If U contains Sw through k letters, the union through each i≤k has size |S|+i and only the last new state can leave U."
requires: [D-AVOID-COMPRESS]
---

# Entrances into a saturated reachable union

[Route](main-transversals.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-saturated-reachable-union"></a>

**Analytic proof; no requirement for cross-cutting partitioning or synchronization.** In a strongly connected automaton, assume S⊆U⊊Q and k=|U|−|S|≥1 are non-empty. If all image pairs of S with length ≤k are contained within U, then there exist distinct states z₁, … ,z_k such that the reachable states at depth i satisfy the given condition.

$$
 R_i=\bigcup_{|w|\le i}Sw=S\cup\{z_1,\ldots,z_i\}
 \quad(0\le i\le k),\qquad R_k=U.                \tag{SRU}
$$

For each i≥1, all transitions of original letters leaving R_i originate from z_i; there exists at least one such transition. Therefore, all outward transitions from U share the same source z_k, and the shortest distances to z_k and U are precisely k and k+1, respectively. For i<k, the target of any such outward transition can only be z_(i+1).

Proof: Strong connectivity ensures that each element that is truly reachable increases in size by a fixed amount in each step. Starting from |S|, the first k steps are all confined within an U of size |S|+k, so the size increases by exactly one unit at each step. If x∈R_(i−1), then any xf must already be contained within R_i; therefore, the only source from which R_i can emerge is the new element z_i. The same principle applies to the last layer, and the fact that U is a proper subset ensures that there is indeed an exit. This argument relies solely on state reachability; it makes no assumptions about the fixed behavior of common vertices under the action of the letter transformation, nor does it treat the new elements added at each step as complete sets in the sense of an image.

**Necessary reachability test for families of sets.** Let the family of sets ℱ of equal size contain these short images; their union is denoted as U.
Starting from some S∈ℱ, repeatedly perform the following operation: if a certain row T∈ℱ contains exactly one point outside the current union, add that point to the current union. A genuine saturated orbit will ensure that this process ultimately results in U.
This greedy closure is completely equivalent to the statement “there exists a point-by-point addition order”: no permitted addition will render other additions invalid; conversely, each addition is accompanied by corresponding rows that serve as evidence. It also satisfies rank(ℱ)≥|U|−|S|+1, because the initial row is linearly independent of every row that introduces a new column for the first time.
However, passing this test does not guarantee the existence of a common transition function, let alone the successful implementation of the synchronizing automaton.

This unique external derivation extends the conclusion to any family of safe sets. The cross-section assumption in the next section still serves an additional purpose:
It can describe the safe domain of all letters and cannot be derived solely from (SRU).
