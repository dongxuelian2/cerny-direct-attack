---
id: L-ROOTED-CLIQUES
status: proved
statement: "For B⊆C⊆Σ with B rooted, let W(B) be the real span of indicators of I(B) and D(B) the span of differences of two class indicators from a common P∈P(B). Then W(B)⊆W(C), D(C)⊆W(B)⊥, and each class of every C-minimum partition meets each B-minimum image in exactly r(B)/r(C) points. In particular r(C) divides r(B). Both inclusions involving W(B) hold simultaneously for every extension C."
requires: [D-DELETION-KERNELS, L-DELETION-GRAPHS]
---

# A transitive action inside every rooted restriction

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and [L-DELETION-GRAPHS](lem-deletion-graphs.md)

Let $R=r(B)$, $s=r(C)$ and $I\in\mathcal I(B)$. Choose $u\in B^*$
with $Qu=I$. Write $\mathbf1_I$ for the indicator row and use column
indicators in $D(B)$. Every minimum image meets every minimum kernel
class of the **same** semigroup in exactly one point. Applying the
kernel map to that image has to preserve minimum rank. Thus
$W(C)\perp D(C)$.

## The local permutation group

First $I$ lies in the unique sink $K$ of $B$. To see this, send the
whole set into $K$ by routing one exterior state at a time. Following
that word by $u$ gives a subset of $I\cap K$ of size at least $R$.
For any $v\in B^*$ the restriction of $vu$ to $I$ is a permutation by
minimality of $R$. All these permutations form a group $H$. They are
closed under products, and finiteness supplies identity and inverses.
Given $x,y\in I$, choose $z\in I$ with $zu=y$ since $u$ permutes $I$.
There is a $B$-path from $x$ to $z$ inside $K$. Following it by $u$
takes $x$ to $y$. This proves transitivity even when $K\ne Q$.

## Nested spans and integer ratios

Take $J\in\mathcal I(C)$. The set $Ju$ has $s$ elements inside $I$,
and $(Ju)h$ belongs to $\mathcal I(C)$ for every $h\in H$, by using
a representative $vu$. Each point of $I$ occurs equally often in this
list, by transitivity. Counting incidences gives the identity

$$
 \sum_{h\in H}\mathbf1_{(Ju)h}
       =\frac{|H|s}{R}\mathbf1_I .
$$

It proves the span inclusion. For any class $F$ of any
$P\in\mathcal P(C)$, each summand has exactly one point in $F$.
Testing the identity on $F$ gives $|I\cap F|=R/s$. This proves
divisibility and the simultaneous orthogonality. In particular along
any increasing chain starting with rooted $B$ there are at most
$\lfloor\log_2 R\rfloor$ strict decreases of minimum rank. Every
intermediate alphabet is rooted since the original paths persist.

For $B$ a transitive permutation alphabet this recovers equal sizes of
minimum kernel classes on $Q$, as in
[Araújo, Cameron and Steinberg, Theorem 3.5 and Corollary 3.7](https://arxiv.org/abs/1511.03184).
In general the equality is on **each**
$I\in\mathcal I(B)$. The group argument counts elements in a finite
group. Lengths of representatives enter separately in
[the distance bounds](thm-pair-return-cover.md).

## Joint restrictions

For $T\subseteq\Sigma$ with $B=\Sigma\setminus T$ rooted, the least
common multiple of the $r_a$ for $a\in T$ divides $r(B)$. Moreover each
$P\in\mathcal P(B_a)$ restricts to a balanced partition of $I$, and
the family of restrictions for that $a$ is invariant under $H$. Indeed
pullback by a representative $vu$ stays in $\mathcal P(B_a)$ and acts
on $I$ as the designated group element.

If each of these families has one global partition, their joint tuple
partition $P_T$ is permuted by $B$. The induced action is transitive on
the realized tuples, since rootedness gives a common reachable tuple
and each map is a permutation. The map $u$ hits every tuple. The group
$H$ permutes the tuple classes on $I$ transitively, so $|P_T|$ itself
divides $R$. See the [forest bound](thm-deletion-forest.md).

For the role of rootedness take $B=\varnothing$ on three points and
adjoin a single idempotent with image of size two. The minimum ranks
are $3$ and $2$. The span of the all-ones row and the span of the
two-point image row are distinct lines.
