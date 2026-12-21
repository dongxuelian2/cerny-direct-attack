---
id: T-OVERLAP-NINE
status: computer-assisted
statement: "For the (13,9,1) delay-12 candidate, first and second entrances of size two must be disjoint."
requires: [T-OVERLAP-CUT]
---

# Excluding overlap on all nine triangle-free cores

[Route](main-entrances.md) · Uses [T-OVERLAP-CUT](thm-overlap-cut.md)

<a id="problem4-overlap-nine-cores"></a>

**Paper-based reduction and computation over complete finite fields; 2026-10-13.** It is still assumed that the synchronizing automaton is strongly connected, and $n=13$, $|S|=9$, $\operatorname{ac}(S,\{a\})=12$ are arbitrary finite sets. The alphabet can be any finite set.
This section covers all nine core components of (SF11), including the single-point third entrance that was omitted in the original prototype. The conclusion is as follows:

$$
\boxed{|B|=|C|=2\quad\Longrightarrow\quad B\cap C=\varnothing.} \tag{NC1}
$$

Here, the three-point cover elimination process $\tau(P_3)=3$ completed in the previous section is applied; next, process $\tau(P_3)=2$ is carried out. This is a branch theorem.**not equal to** The upper bound for all parameter points is eleven.

## Complete classification of preimages in the third layer

Write $B=\{u,v\},C=\{v,w\}$. Given (SF2), $H_2$, the basis of which is $h_a,h_B,h_C$, and also $\dim H_3=4$. Since all pre-images of letter pairs $a,B$ already belong to this space, there must exist a letter $f$ such that

$$
D=f^{-1}(C),\qquad h_D\notin H_2.                  \tag{NC2}
$$

$D$ is a clique of $P_3$; since none of the nine graphs contain triangles, $D$ must be either a single point or a kernel edge. The single point must be isolated within $P_7$, so it can be represented as a new isolated vertex $j\ne a$; the pair of points $D$ is different from $B,C$.
It cannot be assumed that $D$ is the only third entrance just because it exists.

Once a specific $D$ is fixed, $h_a,h_B,h_C,h_D$ becomes the basis for $H_3$.
Any actual preimage $F$ at the third layer contains only one or two points. Apart from the points supported by these four sets, the coordinates of $h_F$ are identical; there are at least seven additional points outside this support set, so $F$ cannot include them.
By comparing the external coordinates, it is obtained that

$$
\chi_F=\lambda_a\chi_{\{a\}}+\lambda_B\chi_B+
       \lambda_C\chi_C+\lambda_D\chi_D,\qquad
\lambda_a+\lambda_B+\lambda_C+\lambda_D=1.          \tag{NC3}
$$

If $D=\{j\}$, then there are only four possible combinations for the Boolean property and the sum of coordinates: $\{a\},\{j\},B,C$.
If $D$ is an edge, then $B,C,D$ forms a binary forest: each four-image at depth four intersects exactly with each edge, excluding any isolated cycles. The edges of a binary connected component determine a column that generates a space in which the coordinates of the two parts of the component are equal.
Combining (NC3), all possible pairs of two points $F$ are precisely the cross-border point pairs within the same connected component; in fact, the pre-image of the third layer must also be an edge of $P_3$. The only single-point option is $\{a\}$.

Therefore, the complete third entrance domain consists of all ordered pairs of intersecting edges $(B,C)$, together with either an edge belonging to a different tight core $D$ or a fixed isolated vertex $D=\{j\}$. There are a total of 202 two-point choices and 74 single-point choices available.
Apply the above method for each selection.**all** Possible pre-images: If one pre-image is not selected, the remaining pre-images are discarded.

## Single-step domain, short-image rank, and precise distance

The fixed core $H$, the protected state $a$, and $j$ which is fixed at the third single-point entrance.
Let the explicit point numbers be $m$ (respectively $h+1$ or $h+2$ ). The letter images of the remaining isolated vertices cannot fall into $a$ or $B\cup C$, and each of them constitutes a single-point kernel block. If exactly $k$ of them are included in the explicit point set, then

$$
0\le k\le m-4.                                    \tag{NC4}
$$

The remaining isolated vertices are injectively mapped in the anonymous output process, resulting in $k$ anonymous outputs remaining unoccupied. After renaming the anonymous inputs and outputs respectively, a single letter can be completely represented by the mappings on $m+k$ inputs and outputs.
Given that there can be at most two instances of non-triangularity or corank, the kernel can only take the values zero, one, or two non-intersecting kernel edges; in all other cases, it consists of a single point.
In the original automaton, all letters share the same explicit state identity; however, anonymous renaming is only effective for one letter at a time and cannot be applied iteratively.

Requirement for retaining the complete and exact pre-image

$$
f^{-1}(a)\in\{\{a\},B\},\quad
f^{-1}(B)\in\{\{a\},B,C\},\quad
f^{-1}(C)\text{ satisfies (NC3) }.                        \tag{NC5}
$$

For pairs of states within the same binary part, as well as pairs of a common essential point and other states, the merging distance is at least eight.
Furthermore, according to (SF4), if a countable two-point set is $xy$ and $xz\in P_3$, then $yz\notin P_7$.
Any pair of these lines, with a distance of at least eight, cannot collide or enter $P_3$ after passing through any letter.
The program only applies this necessary single-step restriction.

Here, two rank conditions that were not used in the original prototype are added. Let $\mathcal F_{10}$ be an independent set of ten points from all $P_3$, and let $\mathcal F_9$ be an independent set of nine points from all $P_3$, which also contains $a$ and intersects precisely with $B,C,D$ at one point each. For a given letter $f$, denote $\mathcal F_t(f)=\{T\in\mathcal F_t:|Tf|=t,\ Tf\in\mathcal F_t\}$ as... The necessary conditions are

$$
\operatorname{rank}\{\chi_T:T\in\mathcal F_{10}(f)\}\ge3,\qquad
\operatorname{rank}\{\chi_T:T\in\mathcal F_9(f)\}\ge8. \tag{NC6}
$$

In the first case, take the independent set $R$ of size ten from $P_6$. Its depth-two image, as well as the image obtained by further applying $f$, both fall within $\mathcal F_{10}$. The row rank of its depth-two orbit is at least three: if a track row space of less than thirteen dimensions comes to a halt, it remains unchanged for all letters; strongly connected synchronization would result in words that reset to each state, thereby ensuring that this space contains all elements of $10e_q$, which is contradictory. In the second case, the depth-seven image of the actual $S$ is directly used, with a row rank of eight.
All these images, as well as the deep eight-images obtained by further connecting $f$, lie within $\mathcal F_9$.

Independent renaming of anonymous inputs and anonymous outputs preserves both complete families, so (NC6) can be evaluated on representatives. Completing the omitted part by the identity bijection chooses coordinates for one letter action and imposes no condition on powers of the actual letter. The three-cover family consisting only of all isolates plus a core independent set is insufficient here. This ten-set family also contains sets omitting one isolate and using three core vertices.

For each core edge, the precise merging distance $e_b\in\{1,2,3\}$ obtained must be no greater than three.
For each input pair of non-tight core edges that is mapped to the core edge $b$, $e_b=3$ must exist; otherwise, the input pair belongs to $P_3$. When the image of a core edge is a diagonal line, $e_b=1$ must be present; when the image is the core edge $c$, $e_b\le1+e_c$ must be present. Within the same compatible letter pool, each edge must have an equality holder that serves as a supplier, and there must exist $f^{-1}(a)=B$, $f^{-1}(B)=C$, as well as a new third-layer pre-image supplier for each edge.
Finally, check all compatible arrows and ensure that the resulting graph in which "an anonymous class is added to the explicit vertex" is strongly connected.
This approach relaxes the requirement that the actual alphabet used must be the same; different letters can be used by different suppliers as needed.

Before applying the general flag filtering and anonymous permutation normalization mentioned later in the text, the third phase yielded the following results.
The current program still covers these 276 initial selections, but first excludes 16 of them using the complete literal family;
For the remaining 260 options, the same four strongly connected configurations are retained, and then the same twenty fourth-layer domains are generated again.
The counting is performed by adding the values of ordered selections, without removing duplicates across different selections.

| kernel | number of choices | Among them, the single point $D$ | retain the representative mapping | signature | joint distance vector | strongly connected survival |
|---|---:|---:|---:|---:|---:|---:|
| T3 | 8 | 4 | 176 | 42 | 0 | 0 |
| T4 | 24 | 8 | 672 | 208 | 0 | 0 |
| T6 | 24 | 8 | 2700 | 258 | 0 | 0 |
| T7 | 48 | 12 | 3532 | 638 | 4 | 4 |
| T8 | 90 | 18 | 5976 | 876 | 0 | 0 |
| T9 | 18 | 6 | 1820 | 266 | 0 | 0 |
| T10 | 4 | 2 | 2180 | 56 | 0 | 0 |
| T11 | 48 | 12 | 8096 | 928 | 0 | 0 |
| T12 | 12 | 4 | 7768 | 464 | 0 | 0 |
| total amount | 276 | 74 | 32920 | 3736 | 4 | 4 |

## The fourth layer of T7 and the last twenty domains

T7 is equal to $01,02,03,14,24$. The four surviving ordered configurations are as follows:

$$
(B,C,D)=(01,14,03),(02,24,03),(14,01,03),(24,02,03).
$$

The distances corresponding to the order of core edges $01,02,03,14,24$ are respectively
$(1,2,3,2,1),(2,1,3,1,2),(2,1,3,1,1),(1,2,3,1,1)$.
They are still merely relaxed solutions.

First, take $(B,C,D)=(01,14,03)$. One of the countable boolean sets in $H_3$ is exactly $\{a\},01,14,03,34$; note that $34$ is a countable set obtained from linear relationships, and it cannot be directly claimed to be some kind of image over a three-letter set, nor can a upper bound on its merging distance of three be determined based on this.
Since $\dim H_4=5$, there must exist an actual letter such that

$$
E=f^{-1}(D),\qquad h_E\notin H_3.                  \tag{NC7}
$$

The program proceeds from the previous stage**Full compatibility actually implies the existence of a mapping.** Take each of these pre-images one by one, preserving their true input identities.
It is impossible for the single-point kernel preimage, the preimage that is properly contained within a set of counts that already exist, or the preimage that contains pairs with a known distance of at least eight. This is a direct consequence of the four-step approach, the inverse chain property, and the fact that $E$ forms a group with $P_4$.
In a complete domain, each remaining new preimage contains at most two points and at most one anonymous isolated vertex; these two conditions are verification assertions made after exhaustive enumeration, and they were not used as pruning criteria when generating the domain in advance.

After fixing this isolated vertex at $j$, the complete result is

| For $(B,C)$, all take the value of $D=03$. | All new items $E$ |
|---|---|
| $(01,14)$ | $24,\{j\},0j,1j,4j$ |
| $(02,24)$ | $14,\{j\},0j,2j,4j$ |
| $(14,01)$ | $02,\{j\},0j,3j,4j$ |
| $(24,02)$ | $01,\{j\},0j,3j,4j$ |

These twenty domains were automatically generated in the third phase; no manual selection was made to identify favorable fourth entrances.
In each domain, the basis of $H_4$ is $h_a,h_B,h_C,h_D,h_E$. Repeating the Boolean space derivation for (NC3), it follows that $f^{-1}(D)$ must be a countable Boolean set generated by these single-point and two-point combinations.
At least six external points are supported here, and the rank is at least eleven for $|f^{-1}(D)|\le4$. Therefore, there does not exist a branch of the complement set that “includes all external support points”. The graph generated by these two points is still a binary forest; all the cross-component point pairs in each connected component, as well as the single-point generators, list all possible boolean candidates.

Press (NC4) again to generate a single-letter step. At this time, $j$ must maintain the same identity among all letters.
For the letter preimage of each of these one-count sets, also require nonemptiness, any singleton to lie outside the core, no strict inclusion with an existing one-count set and no common $P_3$ neighbor for a two-point preimage. For**in practice** The pre-image generator $\{a\},B,C,D,E$ produces another pre-image that is still a merging group within five steps; therefore, it cannot contain pairs with a distance of at least eight.
This restriction on merging sets does not apply to Boolean sets that are obtained solely through linear combinations.

In the fourth phase, only these pre-image conditions and the same-core distance check are used; there is no longer any need for the rank filtering based on (NC6).
The letter pool must also include the actual provider of $f^{-1}(D)=E$. The joint distance vector for twenty complete domains
**all zero** Therefore, the last four configurations of T7 are all excluded, and (NC1) is proven.

## Independent verification and reproduction

The two-letter generators use either input-by-input assignment or the method of “matching kernel blocks and then mapping them one-to-one to the output”. In both cases, the domains are sorted before the process is initiated.**full actual representative mapping** Each signature, entrance marker, and arrow must be consistent with each other item by item.
For calculating the rank of the main generator, prime number 65521 is used; for the independent generators, row-by-row elimination of common factors through integer manipulation is employed.
All matrices are zero-one matrices with thirteen columns; for an automaton of order $r\le13$, the absolute value of any non-zero determinant is at most $(r+1)^{(r+1)/2}/2^r\le14^7/2^{13}<65521$. Therefore, the rank modulo this prime number is equal to its rational rank.

The descending supply conditions for each distance vector are compared item by item with the inverse BFS precise distances on the compatible pool.
Strong connectedness is verified simultaneously using the transitive closures starting from BFS and Floyd. Artificial three-edge chains, missing suppliers, incorrect distances, non-edge transitions from shorter edges to longer ones, identity mappings, and full merging mappings are used to provide both positive and negative controls.
All 276 third-layer domains and the 20 fourth-layer domains generated automatically have been completed; each domain is assigned to a thread without overlap, and there is no random sampling, timeout exclusion, or storage of result replays. The complete inspection using the four threads on this machine takes approximately three seconds (the first compilation may take additional time).

```sh
python3 run.py script scripts/problem4/upper_bound/full_fiber_flags.cpp --threads 4
```

## Verification sources

- [full_fiber_flags.cpp](../scripts/problem4/upper_bound/full_fiber_flags.cpp)
