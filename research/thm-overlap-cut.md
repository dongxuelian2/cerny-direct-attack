---
id: T-OVERLAP-CUT
status: computer-assisted
statement: "For the (13,9,1) delay-12 candidate two intersecting two-point entrances force τ(P₃)=2."
requires: [T-SECOND-ENTRANCE, L-INTEGRAL-FLAG]
---

# Short-preimage flags for overlapping two-point entrances

[Route](main-entrances.md) · Uses [T-SECOND-ENTRANCE](thm-second-entrance.md), [L-INTEGRAL-FLAG](lem-integral-flag.md)

<a id="problem4-small-entrance-overlap"></a>

**Paper-based derivation and a complete exhaustive search to rule out all finite branches; 2026-10-13.** Throughout this section, it is assumed that the synchronizing automaton is strongly connected, and that $n=13$, $|S|=9$, $\operatorname{ac}(S,\{a\})=12$ are arbitrary finite sets. The alphabet used can also be any finite set.
Continue to use the common entrance $B,C$ described in points 1 and 2 of the previous section. The newly added complete branch conclusion is

$$
\boxed{|B|=|C|=2,\ B\cap C\ne\varnothing
       \quad\Longrightarrow\quad \tau(P_3)=2
       \text{ and }P_3\text{ is triangle-free }.}                 \tag{SF1}
$$

For the three-point coverage, a complete single-step domain and independent distance are used for verification; for the two-point coverage, an analytic proof is provided.
First, we will derive the restrictions that must be satisfied by all four combinations of entrances, and then specify the exact exclusion domain for (SF1).

## dual flag formed by the pre-images of all short words

For any word $w$, denote it as $F_w=w^{-1}(\{a\})$, and define the column space within $\mathbb Q^{13}$.

$$
h_w=9\chi_{F_w}-\mathbf1,\qquad
H_i=\operatorname{span}_{\mathbb Q}\{h_w:|w|\le i\}.
$$

Let $V_j$ denote the linear span of the actual trajectory rows $\chi_SD_u$ whose depth is at most $j$. Then

$$
\boxed{H_i=V_{11-i}^{\perp},\quad \dim H_i=i+1
       \quad(0\le i\le11),\qquad H_{12}=\mathbb Q^{13}.} \tag{SF2}
$$

Proof: When $|u|+|w|\le11$, $Suw$ is uncompressed and contains $a$, therefore $\chi_SD_u h_w=9-9=0$. Marked by the equality symbol $\dim V_{11-i}=12-i$, it follows that $H_i\subseteq V_{11-i}^{\perp}$ and $\dim H_i\le i+1$ also hold.
If $H_i=H_{i+1}$, then each letter matrix preserves this column space, because of $D_\ell h_w=h_{\ell w}$. As a result, it contains all $h_w$ of various lengths.
However, a strongly connected synchronizing automaton that resets to $a$ will result in values for $F_w=Q$, $h_w=8\mathbf1$, and $H_i\subseteq\chi_S^{\perp}$ that are contradictory to each other. Therefore, all values of $i=0,\ldots,11$ must increase strictly.
Starting from one dimension, we obtain (SF2) exactly. Here, the rational number field is used; it should be noted that the formula for vectors in the same column does not hold for characteristic three, as the coefficient 9 would degenerate in this case.

What it restricts is**all** The presence of a short-word image does not imply that each layer contains only one new boolean image.
After the third layer, there may be multiple linearly related entrances; it is not permissible to simply select one of them and discard all the remaining image elements.

## A set of counts, common neighbors, and states that occur simultaneously

For $|w|\le7$, every image with a depth of at most four intersects $F_w$ in exactly one point:

$$
|Su\cap F_w|=1\qquad(|u|\le4).                       \tag{SF3}
$$

Every state can be reached from $S$ within at most four steps. Therefore, these non-empty images form a counterchain:
If $F_v\subsetneq F_w$, then the states in the difference set can never appear in the aforementioned short image, which is a contradiction.
The pre-image of a single point is necessarily a point of depth four, and thus it is isolated in $P_7$.

If one of its pre-images is the set $\{x,y\}$ consisting of two points, then

$$
N_{P_7}(x)\cap N_{P_7}(y)=\varnothing.                \tag{SF4}
$$

Otherwise, the prefix of at most four steps that leads to the common neighbor $z$ will have an image that exactly contains one of the points in $x,y$; by combining these two points in at most seven steps, $S$ can be compressed within eleven steps. In particular, no edge connecting two points in the entrance row family can belong to the triangle formed by $P_7$. This conclusion also holds for $B$, $C$, and any other prefix of two points with a length of at most seven steps.

It is also possible to represent all such pre-images of two points in the form of a graph. Since each edge spans the interval between $S$ and $Q\setminus S$, this graph is bipartite. For paths of even length, the indicated coordinates at both ends are equal within each depth-four image.
If the two ends are different, they can appear simultaneously, so they cannot belong to $P_7$; the merging distance is at least eight.
for example

$$
B=\{u,v\},\quad C=\{v,w\}
\quad\Longrightarrow\quad
\chi_{Sv'}(u)=\chi_{Sv'}(w),\quad d(u,w)\ge8,          \tag{SF5}
$$

Here, the equality holds for all prefixes $v'$ with a word length of at most nine, and only four of these steps are used in the calculation of the lower bound.

(SF4) also directly restricts the combinations of other entrances. Among the thirteen kernels in two-point coverage, each edge of the T0 triangle and the T2 diamond belongs to a triangle. Therefore, as long as at least one of $B,C$ is a two-point set, these two kernels are not allowed. If $B,C$ consists of non-overlapping two-point sets, the kernel that contains a triangle can only be T5, and $B,C$ must consist of exactly two edge vertices; for other kernels containing triangles, such as T1, there is only one edge that does not belong to a triangle. All these are merely analytical screenings of the complete list of candidates, and the remaining kernels are not considered as feasible instances.

## Single-point entrance absorption and upper limit on chain length

Definition $J_4=\bigcap_{|w|\le4}Sw$. There exists a bound that does not require the additional assumption of short-pair graph coverage:

$$
|J_4|\le7.                                           \tag{SF6}
$$

Suppose there are eight such points, $A_8$. All automata of depth three are of the form $A_8$ plus an additional point; due to $\dim V_3=4$, at least four different external points must appear. Fix any given letter and any $p\in A_8$; its preimage must intersect each of these automata of depth three at exactly one point. If the preimage contains a point from $A_8$, it can only be that single point. $A_8$ is isolated in $P_7$ and cannot participate in any collisions within the letter kernel. If the preimage does not contain $A_8$, it must include all four external points, which would result in a corank of at least three—contradicting the fact that the rank of the letter is at least eleven. Therefore, the preimage of each protected output must be a different single point from $A_8$, and all letters must be permuted to $A_8$. This contradicts the property of strongly connectedness.

If the protected set $A$ satisfies $\operatorname{ac}(S,A)=13-|A|$ and their common first entrance is the single point $\{b\}$, then $b$ can be merged into the protected set. The original flag ensures that $A\cup\{b\}$ must be contained within depth $11-|A|$; therefore, this conclusion follows from the general upper bound.

$$
\operatorname{ac}(S,A\cup\{b\})=12-|A|.              \tag{SF7}
$$

For the current four combinations, $(1,1)$ thus leads to the equality problem involving three protected states $\operatorname{ac}(S,\{a,b,c\})=10$; $(1,2)$ presents an equality problem involving two protected states, where its first external entrance is the original set of two points $C$.

More generally, let $\ell$ represent the length at which the non-isolated letter $F_w$ first appears; then

$$
1\le\ell\le7.                                        \tag{SF8}
$$

If all elements at the seventh layer are still isolated vertices, then (SF2) requires at least eight different pre-images of isolated vertices; all of them must appear at depth four, which violates (SF6). Before the first non-isolated vertex appears, the sequence of isolated vertices forms independent vectors, so there are exactly $\ell$ different protected states. The set $A_\ell$ satisfies $\operatorname{ac}(S,A_\ell)=13-\ell$. The first non-isolated vertex is the pre-image of a letter in some protected output, so there can be at most three such vertices; when $\ell\le5$ is satisfied, (SE3) further ensures that there are exactly two such vertices.
It is not possible to unconditionally extend (SE3) to $\ell=6,7$; the sizes of these two protected sets still need to be derived separately.

The single point $C=\{c\}$ in $(2,1)$ ensures that it is included at depth nine. For now, we can only deduce $10\le\operatorname{ac}(S,\{a,c\})\le11$ from this, and cannot treat it directly as another equality holds problem.

## Elimination of three-point covers with overlapping two-point entrances

Take $B,C$ from (SF5) for now and assume $\tau(P_3)=3$. Among the twelve complete cores, $K_4$ has already been excluded through analytic proof. For the remaining eleven cores $H$, by exhaustive enumeration of all ordered edge pairs $(B,C)$, it is required that these pairs intersect at exactly one point, and that neither of the two non-common endpoints is an edge of $P_3$. There are a total of 86 such possibilities.
In this exhaustive search, the entrance edges in the triangle are not further removed using (SF4), so a slightly larger necessary domain is being examined.

Fix the common protected state $a$, which is an isolated vertex of $P_7$. Let $J'=Q\setminus(H\cup\{a\})$ be
Each letter satisfies

$$
\ell^{-1}(a)\in\{\{a\},B\},\qquad
\ell^{-1}(B)\in\{\{a\},B,C\}.                        \tag{SF9}
$$

In addition, $d(a,q)\ge8$ ( $q\ne a$ ) and (SF5) force

$$
\{a\ell,q\ell\},\ \{u\ell,w\ell\}
\text{ are off the diagonal and are not }P_3\text{ edges }.                \tag{SF10}
$$

In fact, at least seven steps are required to merge two true image pairs, but here only the necessary restriction that the number of steps must be greater than three is retained.

The complete single-step domain still originates from the largest family of independent ten-point sets $\mathcal F$: each member of this family is $J'\cup\{a\}$ augmented by a tight core independent set $(h-3)$-; moreover, each letter must ensure that at least three different members of the family remain within it.
$J'$ inputs cannot be mapped onto $a$, and both are single-point kernel blocks. Suppose $k$ of them are mapped into the kernel; the security property is ensured for $0\le k\le h-3$. The remaining inputs are injectively mapped onto $J'$, leaving $k$ unused $J'$ outputs.
Therefore, for each $k$, using $h+1+k$ inputs and outputs is sufficient to completely represent a single letter.
The core, the fixed $a$, and $k$ anonymous isolated vertices for input and output.
Only the names of the inputs and outputs corresponding to these isolated vertices need to be changed; it is not allowed to use iterative representative mappings to replace the actual letters.

Enumerate all one-to-one mappings from the partition of core clusters, the corank being at most two, and the blocks to the output; filter out the safety conditions related to (SF9), (SF10), and at least three sets. Each signature retains the complete set image, the core edge image, the distance restrictions for non-edge transitions to short edges, as well as all the arrows actually represented on $H\cup\{a,j'\}$.
In the common letter pool, there must be an entrance provider whose preimage of $a$- is $B$, and another provider whose preimage of $B$- is $C$; it is not required that these two providers correspond to the same letter.
Check both the exit distance and the edge distance simultaneously using (EX). For $1\le d_i\le|\mathcal F|$, $\max d_i\ge4$, and $e_b\in\{1,2,3\}$, each distance must have a descending supplier in the common pool.

| Original three-point cover ID | ordered entrance selection | filtered mapping | At least three safe episodes | signature | joint distance vector | strongly connected survival |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 6 | 5700 | 582 | 446 | 2 | 0 |
| 3 | 10 | 12400 | 1320 | 1120 | 20 | 0 |
| 4 | 8 | 8420 | 468 | 336 | 0 | 0 |
| 5 | 12 | 13510 | 658 | 534 | 6 | 0 |
| 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | 4 | 83280 | 3128 | 772 | 0 | 0 |
| 8 | 10 | 203184 | 4236 | 1296 | 0 | 0 |
| 9 | 8 | 205344 | 1992 | 566 | 0 | 0 |
| 10 | 12 | 275616 | 3420 | 936 | 0 | 0 |
| 11 | 16 | 367776 | 3320 | 1178 | 0 | 0 |

The counts in the table are obtained by summing all ordered selections for the same tight core; no deduplication is performed on the representative mappings of different selections.
All 28 joint vectors possess non-empty true closed sets: 24 of them preserve the five-point tight core along with $a$, while the remaining four preserve $\{0,2,3,4,a\}$, $\{0,1,3,4,a\}$, $\{0,1,2,4,a\}$, and $\{0,1,2,3,a\}$ respectively. These closed sets are derived from**all** Arrows with compatible signatures can be concatenated, so the actual set of available letters cannot be separated from them; doing so would violate the property of strongly connectedness.

For independent mapping verification, first fix the two and three exact preimages of (SF9), then input and assign values one by one. Directly check the corank, collisions, safe family, and (SF10); do not generate any kernel partitions. The count of domains for each selection, the safe count, each signature, entrance markers, and arrows must all be consistent with those of the main generator. Exhaustively search through all possible Cartesian products, recalculate the distances using the inverse of BFS, and check the strongly connected property for each quotient vertex starting from BFS. Once all 86 domains have been checked and the results of both methods are consistent, no timeouts are used as a basis for exclusion.

The program also retains manual control over the direction of the distance. For the specific control of (SF10), ID 2 and $B=14,C=34,a=5$ are selected; for the six-point representative domain, $f=(0,2,2,1,1,5)$ is chosen.
It satisfies the conditions of exact preimage, rank, and at least three independent sets ensuring safety, yet it maps the non-common endpoint $1,3$ to the kernel edge $2,1$; therefore, it must be rejected by (SF10). Removing this temporary restriction increases the safe mapping number of ID 2 from 582 to 768. Formal commands always enforce this necessary condition.

```sh
python3 run.py script scripts/problem4/upper_bound/problem4_p3_entry.cpp --overlap-two-two --threads 4
```

## Two-point cover reduction for overlapping entrance of two points

If $\tau(P_3)=2$ and (SF4) prevent triangles from containing $B$ or $C$, then (SF5) prohibits the edge $uw$.
Suppose $P_3$ also contains a triangle. It meets $\{u,v,w\}$ in at most one point since a two-point intersection would contain a forbidden edge. At $v$ the additional neighbors $u,w$ force degree at least four, contradicting $\Delta(P_3)\le3$. At $u$ or $w$ it takes two points to cover the triangle and a third for the other path edge. A disjoint triangle also requires at least three vertices in a cover of the union.
In all cases, there are contradictions; therefore, $P_3$ does not contain any triangles.

Thus, only... remains in the thirteen-shape table.

$$
\boxed{\mathrm{T3,T4,T6,T7,T8,T9,T10,T11,T12}.}        \tag{SF11}
$$

For every letter, $D_\ell=\ell^{-1}(C)$ is a clique of $P_3$ because $C$ merges in two steps. It meets every image through depth eight exactly once. In this branch each $D_\ell$ therefore has one or two points. A singleton must be isolated in $P_7$. A pair still satisfies (SF4), and the graph of distinct two-point preimages still obeys the bipartiteness and co-occurrence restrictions above. Uniqueness of a common third entrance does not follow.

## Calculation prototype for the third entrance of the two-point structure with a nine-tight core

**Historically bounded exploration; replaced by the complete reduction in the next section.** For the prototype `scripts/problem4/experimental/tau2_third_pair_profiles.cpp`, fix the overlapping part $B,C$, and then select a core edge $D$ that is different from both of them. The program only checks domains where the third entrance is a binary edge, and does not consider cases where the third entrance is an isolated single point.

Given the binary entrance graph of $B,C,D$, the prototype allows $C$ to have as its pre-images $\{a\}$ or the cross-component core edges within the same connected component. It also retains the restriction that state pairs that appear in multiple components must be preserved, as well as the first two types of pre-images for (SF9).
Use one-step representatives to test core matching kernels, corank at most two, core edge distances and common suppliers for the letters. Check strong connectivity of the quotient graph on the union of compatible arrows. The largest exact edge distance must be three to exclude stagnation vectors with $P_3=P_2$. The maximum independent ten-set family of the three-cover branch does not carry over to this two-cover branch.

All $(B,C,D)$ selections out of 202 have been completed. By manually entering the assignment values and comparing them item by item with those generated by the independent matching kernel, it has been verified that the mapping domains, signatures, entrance markers, and arrows are all consistent. However, 28 relaxation schemes remain unmodified:
T7 four, T8 twenty-four; the remaining seven tight cores do not have any strongly connected survivors within this restricted domain.
Different $D$ selections may result in the reuse of the same distance vector; no cross-domain deduplication is performed here.
These schemes are not thirteen-state automata, nor do they provide any examples with a length of twelve.

```sh
python3 run.py script scripts/problem4/experimental/tau2_third_pair_profiles.cpp --threads 4
```

The exploratory program returns exit code three when a relaxed survivor exists, which the launcher reports. The prototype has then failed to exclude its restricted domain. The third-entrance classification and fourth-layer test follow below. Exclusion of the nine cores does not rely on the prototype alone.

## Verification sources

- [problem4_p3_entry.cpp](../scripts/problem4/upper_bound/problem4_p3_entry.cpp)
- [tau2_third_pair_profiles.cpp](../scripts/problem4/experimental/tau2_third_pair_profiles.cpp)
