---
id: T-DELETION-LIFT
status: proved
statement: "A strongly connected minimal synchronizing n-state alphabet Σ lifts to a strongly connected minimal (|Σ|+1)-letter alphabet on 2n states of idempotents of rank n with twice the reset threshold. Deleting the layer return leaves minimum rank n. Deleting a lifted a leaves rank r_a and two induced copies of G_a. This graph is complete multipartite exactly when G_a is complete multipartite and every remaining base letter maps each part into itself."
requires: [D-DELETION-KERNELS, L-DELETION-GRAPHS]
---

# Deletions in the Higgins construction

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and [L-DELETION-GRAPHS](lem-deletion-graphs.md)

The construction and the factor two are due to the Higgins construction
as applied by [Volkov, Lemma 1 and Theorem 2](https://arxiv.org/abs/1807.07048).
We compute the entire deletion family. Use copies $q^0,q^1$ of each
$q\in Q$. Take the following letters, all idempotent of rank $n$,

$$
 q^i d=q^0,\qquad q^0\widehat a=(qa)^1,\qquad
 q^1\widehat a=q^1.
$$

The action of $d\widehat a$ on layer one simulates $a$.
From either layer, $d$ reaches layer zero. Nonempty base paths reach
any prescribed base state by strong connectivity, including a positive
return path. Thus both layers are strongly connected together.

Starting with all states of layer one, each effective base action
requires a preceding $d$ since the previous action. Hence any reset
costs at least twice the base threshold, and replacing each letter
of a shortest base reset by $d\widehat a$ attains this.

## The deletion graphs

Deleting $d$ leaves layer one pointwise fixed, and any lifted letter
has image that layer. The rank is $n$. Within layer one every distinct
pair is an edge. Within layer zero the pair $q^0,r^0$ is an edge iff
$qa\ne ra$ for all $a\in\Sigma$. Across layers $q^0,r^1$ is an edge
iff $qa\ne r$ for all $a$. These tests follow by inspecting the first
letter. With at least two distinct base letters some $q^0$ is
nonadjacent to two points in the layer-one clique, ruling out a
complete multipartite graph.

Now delete $\widehat a$ and set $B=B_a$. The layer-one input alone
keeps rank at least $r_a$ by simulation. Applying $d$ and simulating
a minimum $B$-word attains $r_a$, including for $B=\varnothing$.
Within either layer the graph is $G_a$, by simulation from equal layers.
The cross test is

$$
 q^0r^1\text{ is an edge}
 \quad\Longleftrightarrow\quad
 qr\in E(G_a)\quad\text{and}\quad
 (qb)r\in E(G_a)\quad\text{for every }b\in B .
$$

The first letter puts the two inputs on one layer. It is either $d$,
leaving the original base pair, or $\widehat b$, changing just $q$.
All resulting equal-layer tests are exact.

In a complete multipartite deletion the copies of each point must
lie in the same part, since $d$ merges them. The layer-one restriction
gives the base partition. If some $qb$ lay in a different part from
$q$, use $r=qb$ in the cross test to contradict the partition. Conversely
if every remaining letter preserves each part individually, the cross
test is exactly the base test. In particular a rooted base deletion of
rank at least two always produces a nonmultipartite lifted deletion.

The ranks certify minimality. The ratios of threshold to the cube of
the order differ by a factor of four. Hence a uniform subcubic bound
even for these strongly connected minimal idempotent alphabets would
give the general one by the [sink reduction](lem-deletion-sink.md).
