---
id: L-ROOTED-RATE
status: proved
statement: "In a synchronizing n-state DFA let B be rooted, C the intersection of its minimum images, |C|≥2 and s=n−|C|. Suppose K≥max(1,8s) full merging lengths on pairs in C have gaps at least 8n. There is an absolute c>0 such that for every real row y on C of variance sum E=∑(y(x)−mean(y))², some B-word g with 1≤|g|≤n satisfies ∑_{x∈C,xg∈C}|y(xg)−y(x)|²≥c |g| E (K/n)²/(n(√n+s))."
requires: [D-DELETION-KERNELS, L-ROOTED-CLIQUES, T-PAIR-RETURN-COVER, L-ROOTED-BANDS, L-ROW-INTERVALS]
---

# Displacing entries that both start and finish in the common set

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-ROOTED-CLIQUES](lem-rooted-cliques.md),
[T-PAIR-RETURN-COVER](thm-pair-return-cover.md),
[L-ROOTED-BANDS](lem-rooted-bands.md) and
[L-ROW-INTERVALS](lem-row-intervals.md)

A constant row satisfies the conclusion for any letter of $B$.
Otherwise center and scale to $E=1$. Let $A$ be the maximum of
the displayed sum divided by $|g|$ for $1\le|g|\le n$. Then
$\Delta\le nA$ in the bands lemma. Put $M=|C|$ and
$q=\lceil 13100n/K\rceil$. Since $K\le n$ by spacing and the
elementary bound on pair distances, $q=O(n/K)$.

Use the radii of the bands lemma and give points in its exceptional
set $U$ radius equal to the entire range of $y$. The sum of
reciprocal ball sizes is at most $196M/K+1$. Hence the interval
lemma gives at most $q$ centres and the following tail bound
for the distances $d_x$ from $y(x)$ to a nearest centre.

$$
 |\{x:d_x\ge t\}|\le 3|U|+64S/t^2,\qquad
 |U|\le256Ms/K,\qquad S\le 256MnA/K.                      \tag{1}
$$

Only the squared radii outside $U$ are charged in $S$. For
$K\le n$ the centre count follows from $66\cdot197<13100$.

Divide the range of $y$, of length at least $1/\sqrt n$, into
$2q$ equal intervals of length $\ell$. At least $q$ have no
centre in their interiors. In their open middle halves the
distance to every centre is at least $\ell/4$. By (1) one of
these halves contains at most

$$
 (3|U|+1024 S/\ell^2)/q=O(s+n^2q^2 A)
$$

entries. Write $(a,b)$ for that half. The two subsets of $C$
with values at most $a$ and at least $b$ belong to the same
sink. A shortest $B$-path from the first to the second has
distinct internal vertices, all in the indicated middle half
or among the $s$ states outside $C$. Thus its length is at most
$n$ and at most $O(1+s+n^2q^2 A)$. Its endpoints are in $C$.
The initial point alone contributes at least $\ell^2/4$ to
the displacement sum for its word.

It follows that $v=nq^2 A$ satisfies
$v(1+s+nv)\ge c_0$ for some absolute $c_0>0$. Either
$v(1+s)\ge c_0/2$ or $nv^2\ge c_0/2$, so
$v\ge c_1/(\sqrt n+s)$ with absolute $c_1>0$. Substitution
and rescaling prove the claim. This argument permits every
internal vertex of the path to lie outside $C$.
