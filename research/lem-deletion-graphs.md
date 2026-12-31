---
id: L-DELETION-GRAPHS
status: proved
statement: "For every B⊆Σ, S(B)≤End G(B), ω(G(B))=χ(G(B))=r(B), and the graph retracts onto each minimum image, a complete core. Its edges are the pairs separated by every P∈P(B). In a minimal alphabet r_a≥2 and a∉End G_a. A word supported in B must preserve every G_a for a∉B. The rank of every endomorphism of their edge union is at least the chromatic number of the union."
requires: [D-DELETION-KERNELS, L-KERNEL-INTERSECTION]
---

# The compatible family of kernel graphs

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and [L-KERNEL-INTERSECTION](lem-kernel-intersection.md)

## One semigroup

The basic kernel-graph argument is classical. See
[Schaefer, Lemma 2.1 and Section 5](https://arxiv.org/abs/1601.04295)
and [Schaefer's thesis, Chapter 8](https://hdl.handle.net/10023/9912).

If a $B$-word took an edge to a mergeable pair or a singleton, appending
a merger would contradict the definition of the edge. A minimum image
$I$ is a clique, since a merger inside $I$ would decrease the minimum
rank. A minimum transformation maps into such a clique and its kernel
colours the graph with $r(B)$ colours. This gives both equalities.
A transformation with image $I$ permutes $I$, so a positive power fixes
$I$ pointwise. This retraction exhibits the complete core $K_{r(B)}$,
including the case $r(B)=1$.

Every merged pair is identified by a minimum transformation. Append
any minimum word to its merger. Thus

$$
  xy\in E(G(B))\quad\Longleftrightarrow\quad
  P(x)\ne P(y)\quad\text{for every }P\in\mathcal P(B),
$$

where $P(x)$ denotes a class, and $x\ne y$. In particular $G(B)$ is
a hull. Passing to its full endomorphism monoid keeps all edges and
still merges every nonedge.

## All deletions together

In a minimal alphabet every $G_a$ has an edge. All letters other than
$a$ preserve its edges. If $a$ did so too, a reset would preserve this
edge in a loopless graph. Thus $a\notin\operatorname{End}G_a$.
Conversely, in a synchronizing DFA, exhibiting any nonempty family of
edges for each $a$ closed under the other letters certifies minimality.
Here and below, preservation of an edge includes distinctness of its
endpoints after the map.

For $T\subseteq\Sigma$ put $H_T=\bigcup_{a\in T}G_a$ on $Q$, taking the
union of edge sets. Then

$$
 S(\Sigma\setminus T)
 \ \subseteq\ \bigcap_{a\in T}\operatorname{End}G_a
 \ \subseteq\ \operatorname{End} H_T,\qquad
 r(\Sigma\setminus T)\ge\chi(H_T)\ge\max_{a\in T}r_a
$$

for nonempty $T$. The rank bound follows by using output states as
colours. The same argument gives $\operatorname{rank}(b)\ge r_a$
for $b\ne a$. On the set of pairs write
$L(xy)=\{a:xy\in E(G_a)\}$ and set $L(xx)=\varnothing$. For any word,

$$
 L(xy)\setminus\operatorname{supp}(w)\subseteq L((xw)(yw)).
$$

This gives a lower bound $|L(xy)|$ on merging length and records
the particular letters required.

## Coordinates with changing partitions

Label each $P\in\mathcal P(B)$ by a surjective map
$c_P:Q\to [r(B)]$ with that kernel. For $s\in S(B)$, precomposition
sends $P$ to the partition $s^*P$ of $c_P\circ s$. Indeed, if $u$
realizes $P$ at minimum rank, then $su$ still has minimum rank.
Consequently there is a unique permutation $\sigma_{s,P}$ satisfying

$$
 c_P(xs)=\sigma_{s,P}(c_{s^*P}(x)).
$$

Use these coordinates simultaneously for every $B_a$ avoiding the
letter being applied. A letter may change the coordinate selected from
a family, with $(st)^*P=s^*(t^*P)$. Equality in **all** coordinates
for a given $B$ is the [stability congruence](lem-kernel-intersection.md)
for $B$. Two states satisfy it precisely when after every $B$-prefix
their images admit a $B$-merger.

An edge requires separation in **every** coordinate. A pair identified
in some coordinates and separated in others is exactly the obstruction
to replacing this description by one partition. See the
[examples](fail-deletion-partitions.md) and the
[single-partition case](thm-deletion-forest.md).
