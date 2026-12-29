---
id: L-DELETION-RANK-TIES
status: proved
statement: "In a minimal synchronizing alphabet on n states let B⊊Σ have minimum rank r≥2, and T be a nonempty subset of the missing letters with deletion rank r. For W(B) the span of minimum-image indicators, |T|+r−2≤n−dim W(B), with equality only if some G_a for a∈T is complete multipartite. When r=2 all missing letters qualify. No rootedness is required."
requires: [D-DELETION-KERNELS, L-ROOTED-CLIQUES, T-MINIMAL-ALPHABET, T-DELETION-FOREST]
---

# Deletions of the same minimum rank

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-ROOTED-CLIQUES](lem-rooted-cliques.md),
[T-MINIMAL-ALPHABET](thm-minimal-alphabet.md) and
[T-DELETION-FOREST](thm-deletion-forest.md)

Every minimum image of $B$ is also a minimum image after deleting
any $a\in T$, by equality of the ranks. Thus all the kernel
class-difference spaces $D_a=D(B_a)$ lie in $W(B)^\perp$. Their
sum excludes the constant column $\mathbf1$, even for a $B$ with
many sinks. The removal argument of the alphabet theorem gives

$$
 |T|-1+\min_{a\in T}\dim D_a
 \le \dim\sum_{a\in T}D_a\le n-\dim W(B).
$$

Each $\dim D_a$ is at least $r-1$. If this minimum is attained,
pick one minimum kernel $P$ of that deletion. Its class differences
already span $D_a$ and are constant on every part of $P$. The
differences of indicators for any other minimum kernel must also be
constant there. They distinguish its parts, so it is coarser than
$P$ and hence equal by the common part count. The partition test
in the forest theorem gives the required complete multipartite graph.

For $r=2$ every missing deletion has rank between two and $r$.
Thus if two letters together have rank two and $|\Sigma|=n+1$,
the span for those two letters is a line and at least one other
letter has a complete bipartite deletion graph. This is used for
[alphabets of ranks at most three](thm-rank-three-alphabet.md).
The [two-cut argument](thm-rank-two-support.md) now rules out
that equality for arbitrary generator ranks.
