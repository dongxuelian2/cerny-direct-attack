---
id: E-DELETION-SLOPES
status: proved
statement: "Let Q be k blocks of prime size p≥7. In block i two letters translate F_p by α_i and β_i respectively, with nonzero vectors (α_i,β_i) pairwise nonproportional. For any synchronizing extension, n=kp and rt≤(n−1)((2p−1)binom(k,2)+k binom(p,2)). For 2≤k≤p+1 there are strongly connected minimal ternary examples with a third letter of defect k(p−4)."
requires: [D-DELETION-KERNELS, T-PAIR-RETURN-COVER]
---

# Two different translations on each pair of blocks

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and [T-PAIR-RETURN-COVER](thm-pair-return-cover.md)

Write the two translations as $a,b$. A pair with points in distinct
blocks $i,j$ can be sent to any other pair in the same two blocks by
$a^u b^v$. For the two required displacements solve the linear system
with rows $(\alpha_i,\beta_i)$ and $(\alpha_j,\beta_j)$. The determinant
is nonzero. Choose $0\le u,v\le p-1$ to get a word of length at most
$2p-2$. Pay $2p-1$ for each such block pair and one for each individual
within-block pair. This proves the bound. In particular it is
$O(n^2(k+p))$, subcubic as both parameters grow.

Equivalently the two single-letter pair actions on a block pair give
two partitions into parallel lines. Opposite lines intersect in one
point. The [incidence argument](thm-pair-incidence.md) extends this
mechanism to noncommuting actions and singular transitions. Here the
explicit route saves a constant. Each translation preserves the blocks
and has at least $k$ cycles. Other letters may have arbitrary ranks.

## An indispensable third letter

Choose $k$ different directions in the projective line including
$(1,0)$ and $(0,1)$. Take $d$ to send $(i,0)$ to $(i+1,0)$ with
block indices modulo $k$, fix local positions $1,2$, and send all
remaining local positions to $3$ in the same block. Its image has
four points per block. At least one translation acts cyclically in
each block, and the exits give strong connectivity.

For points in distinct blocks send the first to position $0$ and
the second to $3$ as above. Apply $d$ and repeat until the blocks
agree. For a pair in one block a common shift can put both points
outside positions $0,1,2$ since at most six shifts are forbidden.
Then $d$ merges them. Removing $d$ leaves permutations. Removing
either translation leaves the two fixed positions in the block
where the remaining translation is trivial. Hence the alphabet is
minimal.

For the $k-2$ directions with both entries nonzero, every point outside
positions $1,2,3$ is moved by every letter. At such a point the
individual-letter [stabilizer](thm-pair-stabilizers.md) has $n-1$
singleton components. Thus the two-translation estimate and the
individual-letter stabilizer criterion test different structure.
