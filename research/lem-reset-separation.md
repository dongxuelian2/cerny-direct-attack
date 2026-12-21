---
id: L-RESET-SEPARATION
status: proved
statement: "For a graph with independence number n−m≥2 and n≥2m, the span of maximum independent rows contains no coordinate vector."
requires: [L-SHORT-SPAN]
---

# Separating the reset row from maximum independent sets at half density

[Route](main-cover.md) · Uses [L-SHORT-SPAN](lem-short-span.md)

<a id="problem4-maximum-set-reset-separation"></a>

**Lemma of Paper Diagram.** Let α(G)=s=n−m≥2, n≥2m, and W be the characteristic row spaces of all the maximum independent sets. Then, for each vertex q, the standard basis row e_q does not belong to W.

Fix the maximum independent set I and its complement cover C, and retain U and B=N_I(U) from [tight exchange proof](lem-short-span.md#problem4-short-pair-span--2-rank-of-maximum-independent-sets), while ensuring that |B|≤|U|≤m is satisfied. The identity coordinate is J=I\B, the zero coordinate is Z=C\U, and the variable coordinates are V=U∪B.

If J is non-empty and each row in b=|B|>0, W satisfies x_z=0 ( z∈Z ) as well as x_j=(∑_(v∈V)x_v)/b (for each j∈J ), then these equations eliminate all possible values of e_q one by one.
If b=0, then there exists only one maximum independent set, whose size is s≥2. Moreover, its one-dimensional row space also does not contain any standard basis row.

Finally, if J is empty, then s=|B|≤|U|≤m is determined, and n≥2m provides the value of s≥m, thus leading to s=|B|=|U|=m. The tight exchange argument establishes a perfect matching between C and I; each maximum independent set selects exactly one endpoint from each matching edge. As a result, the coordinate sums of all endpoints of the matching edges in W are equal.
m=s≥2, which once again rules out any e_q, thus completing the proof.

**Orbit growth with sufficient synchronization.** In any synchronizing automaton, if all S images of length ≤ell are the aforementioned tight core, then the dimension of the space of its orbit rows is at least ell+1.
Otherwise, the adjacent layer platforms would make this space invariant with respect to all letters, thereby including some reset row s e_q, which contradicts the graph lemma. Since it is not required to reset to every state, strongly connectedness is not necessary here.

This conclusion can be applied to the proofs of the maximum independent set for n≥2m below. It does not allow the direct removal of strongly connected components from [general short-pair row space boundary](lem-short-span.md#problem4-short-pair-span--1-span-bound).
In such cases, where a non-maximal independent set is allowed, the row space may contain reset rows.
`check_rank_descent.py` On 71 applicable graphs with two to four vertices, the rank in rational numbers is used to check the 275 standard basis directions; in addition, the family of maximal independent sets with full rank, which amounts to C5, is used to demonstrate that the half-density assumption cannot be discarded.

## Verification sources

- [check_rank_descent.py](../scripts/problem4/check_rank_descent.py)
