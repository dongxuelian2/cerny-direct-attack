---
id: L-COMMON-BLOCKS
status: proved
statement: "For a partition into s≥2 blocks, m=n−s≥1, if transversals preserved by a map have row rank ≥m, the domain is full, excludes one input state, or imposes exactly one two-block exclusive choice."
requires: [D-AVOID-COMPRESS]
---

# Common active blocks for transversals of a partition

[Route](main-transversals.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-transversal-common-blocks"></a>

**Extension to the paper-based case; the block size is not limited to two.** Divide the n states into s≥2 non-empty blocks, and let m=n−s≥1 and 𝒯 represent the sets of all intersections that contain exactly one point from each block. The row space W={x: is formed by the coordinates of these blocks, and the dimension of } is equal to m+1. For any transformation f, let H_f denote the family of source intersections that are still fed into 𝒯. If rank(H_f)≥m, then H_f must be one of the following three cases:

1. the entire 𝒯;
2. It is prohibited to select a certain input state, while all other selections are allowed freely.
3. Each of the two input blocks is divided into two non-empty parts. It is required that exactly one selected point from a specified part be chosen for these two parts, while the selection for the other parts can be arbitrary.

**Proof.** Select a base point for each input block, and use the zero-one indicator values of the remaining options as the affine coordinates of the simplex corresponding to that block. The number of output blocks is c+Vy; each column still represents the difference between the unit vectors of the two output groups. The affine dimension of a safe source is at least m−1, hence rank V≤1. If V=0, the existence of a single safe source ensures the safety of all intersection sets. Otherwise, all non-zero columns involve the same two output groups.
As long as an input block contains a non-zero column, all its options fall into these two groups; each such active block contributes exactly one point, and since the total capacity of the two output groups is only two, at most two active blocks are possible.
With one active block the safety condition restricts its choices to a subset. Source rank at least m permits deletion of at most one vertex and nontriviality forces exactly one. With two active blocks the fixed contribution must vanish and exactly one of the two blocks supplies a point to the first output group. This is the third form.
This is an accurate description of the intersection set of all inputs, rather than a linear approximation of the image at a single step.

**Common block conclusion.** If for all word images of length ≤m in a certain cross-section of the synchronizing automaton, these images still belong to 𝒯, then among all the original letters, the non-trivial H_f values must be identical; moreover, there exists exactly one set of input blocks, consisting of at most two blocks, such that for each letter, the remaining input blocks collectively map into a single output block.
To prove the use of the descending subspace of (DSR): Even without assuming strongly connectedness, it is impossible for an invariant subspace with non-zero mass to be contained within W, because the blocks of the reset vectors are not equal.
The slow intersection set ensures that W_m contains rows with positive mass; the strict dimensionality reduction forces dim W₁=m to be such that for each letter, the safe subspace {x∈W:xM_f∈W} contains W₁, meaning it is either W or exactly W₁.
The actual cross-sections at depth ≤m−1 are all contained within W₁, and their forward space cannot remain stationary within the proper subset W. Therefore, the rank of these safe source rows is at least m; this verifies the assumption about the rank of the source in the previous lemma.
Furthermore, for genuine cross-sectional inputs, the fact that the block count is always equal to one precisely means that the image remains a cross-sectional set; therefore, all non-trivial H_f are equal to 𝒯∩W₁. In a non-trivial affine equation, whether the coefficients remain constant within a particular input block does not change depending on the choice of base points within that block or the scaling of the equation. Hence, the aforementioned at most two active input blocks are common to all letters.

In particular, if P_h can be divided into s=n−m clusters, and c(S)≥h+m+1, then the images of S with depth ≤m are all cross-sections of these cluster divisions, and the common block conclusion holds. It is not assumed that all short-pair graphs have such cluster divisions; the lack of this property remains a weakness of this method.

`transversal_guard_control.cpp` Perform a complete check on all 66 valid label partitions and all 159659 transformations of n=2, … ,5. 45062 of these satisfy the source rank assumption, including 5650 cases with entire row families in the safe domain, 26500 cases with individual disabled state domains, and 12912 cases with two-choice domains; all source cross-sections are verified point by point to ensure consistency. This verification includes scenarios where the block size is greater than two; the conclusions for any block size are still derived from the aforementioned analytic proof.

## Verification sources

- [transversal_guard_control.cpp](../scripts/problem4/transversal_guard_control.cpp)
