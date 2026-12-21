---
id: C-SEVENTEEN-CORES
status: computer-assisted
statement: "In the strongly connected synchronizing defect-five reduction at n≥11, delay ≥17 requires τ(P₁₁)=5, core size 6–10, at least eleven edges and maximum degree ≤5. At size ten the maximum-row rank is six."
requires: [T-FOUR-EXACT, T-FULL-MATCHING, L-TRAJECTORY-RANK]
---

# Static graph domain and dynamic constraints for seventeen steps

[Route](main-five.md) · Uses [T-FOUR-EXACT](thm-four-exact.md), [T-FULL-MATCHING](thm-full-matching.md), [L-TRAJECTORY-RANK](lem-trajectory-rank.md)

**Later result.** See [the exact codimension-five theorem](thm-five-exact.md) for the final bound. The domain below is an intermediate step.

<a id="problem4-five-seventeen-candidate-cores"></a>

Suppose n≥11, |S|=n−5, c(S)≥17, C₄≤11 are given, and τ(P₁₁)=5 is derived from them; the actual image of depth ≤5 is the largest independent set, with a row rank of at least six, and it coincides with Q. The tight exchange support bound provides 6≤N≤10, while the strict increase in the short-pair graph layer results in |E|≥11, with a maximum degree of at most five. In the case of N=10, the row rank must be at most six and actually equals six; therefore, the unique matching in this section applies, as does (FM11).

geng Generate 1249939 inputs on all non-isomorphic graphs within the degree range from six to ten; C++ Verify the independent set size, vertex cover number, and row rank one by one, and obtain:

| N | isomorphism classes satisfying the seventeen-step candidate static conditions |
|---:|---:|
| 6 | 1 |
| 7 | 57 |
| 8 | 685 |
| 9 | 995 |
| 10 | 256 |
| total amount | 1994 |

The maximum number of independent sets in any class is at most eleven, and the number of edges is at most fifteen. The existence, uniqueness, enumeration, and leaf recursion properties of matchings in graphs with ten vertices are directly verified again during construction; the row rank modulo 1009 remains accurate.
For a perfect match to hold, it is necessary that the true rank of ≤6 be guaranteed, and the order of the relevant zero-one submatrices be at most six for Hadamard and ≤6³<1009.
This does not erroneously extend the subterm estimation with nine variables and a row weight of four to the case of ten variables.

Each actual letter retains at least a row family with a rank of five; the corank remains at most three. The rank of the row that preserves the image is at least two, hence at least two different maximum output sets will appear. The common input images that lead to these outputs simultaneously belong to the two core maximum sets of size N−5, consequently, the number of such transitions is at most N−6≤4.
The tracking of holes in the full image is exact through five powers. (RD1) requires corank at most three in the first two powers and stable corank at most four. For the earlier eighteen-step candidates the first three powers had to have corank at most three. Here a length-three word of corank four gives only an upper bound of seventeen, consistent with the present hypothesis.

Before checking joint distances, take the union of the core arrows of all permitted letters. If a vertex has no path out of the core in this union, every subalphabet violates strong connectivity. This immediately excludes the core, which is proper since N≤10<n. Such early exclusions do not count as enumeration of every distance vector.
The remaining cores continued to perform joint inspections, with the row exit distance being at least six and the point-to-point distance reaching eleven layers.
In the case of partial assignment of row distances or point-to-point distances, the compatible letter pool will continue to shrink, hence the same necessary condition for exit from a core can also be applied in advance; both types of point-to-point search independently perform this check. When the early exit filtering is enabled, the reported joint vector count already includes this necessary condition and cannot be directly compared with the unfiltered count.
The true row rank r≤N<n of each kernel; the common coordinate column is obtained by dividing the kernel coordinates by N−5, without increasing the row rank. Therefore, (DSR) can also be used to specify the rank ≤r−j of the safe tail family after the j th layer, which can be combined with the existing lower bound max(0,6−j). Kernels with a rank of six must have their rank decrease by exactly one at each layer.

The comparison of two complete one-letter generators covered all 1,994 types in 346.744 seconds. All signatures and core arrow unions agreed entry by entry. The control over all injections of actual output identities with at most two crossings also passed over the full domain in 182.633 seconds. Joint-distance exclusion is a separate step.
The ten branches can also be divided into thirty common safe equation domains using (MGF=); `--guard` before merging the letter signatures, each transformation is applied individually to calculate the matching cross-section safe domains, retaining only those transformations that make the entire cube safe or that exactly satisfy the specified equations. Arrows representing different equation domains cannot be used interchangeably.
