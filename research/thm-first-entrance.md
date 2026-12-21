---
id: T-FIRST-ENTRANCE
status: computer-assisted
statement: "For the strongly connected synchronizing (13,9,1) delay-12 candidate over any finite alphabet the first external entrance B has size at most two."
requires: [L-THIRD-CORES, L-INTEGRAL-FLAG]
---

# Excluding a three-point first entrance over arbitrary alphabets

[Route](main-entrances.md) · Uses [L-THIRD-CORES](lem-third-cores.md), [L-INTEGRAL-FLAG](lem-integral-flag.md)

<a id="problem4-three-entrance-p3-reduction"></a>

**Paper-based reduction and the computational assistance in ruling out three finite cores; 2026-10-12.** Here, we take the target parameters $n=13$ and $|S|=9$, and assume the existence of $\operatorname{ac}(S,\{a\})=12$. We also retain [first entrance](lem-entry-fibre.md#problem4-entry-fiber-flag) and [second entrance](lem-second-fibre.md#problem4-second-entrance-fiber): for each letter pair, the image with respect to $a$ is either $\{a\}$ or the common set $B$; the image with respect to $B$ is one of $\{a\},B,C$.
$B,C$ Do not contain each other, and neither contains $a$. For each actual image at a depth of at most ten, exactly one point from $B$ is chosen; for each actual image at a depth of at most nine, exactly one point from $C$ is chosen.

First, prove an entrance lemma that holds for any finite alphabet:

$$
|B|=3,\quad P_1=\binom B2
\quad\Longrightarrow\quad C\text{ is a two-set disjoint from }B.       \tag{EF3}
$$

**Exclude the single points $C$ and $|C\setminus B|=1$.** In these cases, the unique $B$ point of the actual image is sufficient to determine the next $B$ point. If the previous image is $B$, the transformation is carried out according to the effect of the letter on $B$.
If it is $\{a\}$, the value transitions to a constant; if it is $C=\{c\}$, the value also transitions to a constant.
If $C=U\cup\{c\}$, where $\varnothing\ne U\subsetneq B$, then when $V=B\setminus U$, the pre-image letter of $C$- adopts $p\ell$ in $p\in U$ and $c\ell$ in $p\in V$.
This defines the three-state quotient of genuine short orbits, but it is only used within the depth for which the aforementioned counting condition holds.

Strong connectivity ensures that all $B$ points appear within four steps from $S$, hence all three points in the quotient are reachable; moreover, simple paths reduce the number of steps required to reach their first occurrence in the quotient to two. The affine space $\mathcal A_2$ corresponding to these actual images is precisely two-dimensional, and its projection onto the $B$ coordinate axis contains three unit vectors, making the projection onto $\mathcal A_2$ a bijection. This constraint on the affine span of the actual trajectories does not imply that all external coordinates of images in the second layer must be identical.

Select an $B$- entrance letter $M$, that is, $M^{-1}(a)=B$. It combines the entire $B$, induces a bijection on $Q\setminus B$, and its external image is not equal to $a$. In the current situation of $C$, $M^{-1}(B)$ must be some isolated vertex (either $\{a\}$ or the isolated vertex $C$ ); therefore, $SM$ is the same as $B$ for each $S\ell M$.
All these images lie within $\mathcal A_2$, hence they are equal. Based on the kernel structure of $M$, it can be concluded that

$$
S\setminus B=S\ell\setminus B=:R\qquad(\ell\in\Sigma).       \tag{EF4}
$$

Using $P_1=\binom B2$ now: any non-trivial kernel block of a letter lies within $B$.
If the preimage of a letter pair $B$ is a single point, it will omit at least two $B$ outputs, and its rank is at most $n-2$. Therefore, the entire $B$ must be merged, and the function remains injective externally.

If $C$ is a single point, then $a,c\in R$. The preimage letter of the single point maps each $R\cup\{p\}$, $p\in B$ into the same set as $S\ell$; the preimage letter of $B$- is such that (EF4) satisfies $R\ell=R$ and maps $B$ into $B$. As a result, the entire family of nine-point sets $\{R\cup\{p\}:p\in B\}$ remains unchanged, which contradicts the concept of synchronization.

Let $C=U\cup\{c\}$ and $V=B\setminus U$ be defined again. All initial points $B$ that have an image of length one under the given transformation belong to the same part $X\in\{U,V\}$, because (EF4) determines whether $c$ is included in $R$.
For the preimage letters of $C$-, if $|U|=1$ and at most two $B$ outputs are available, a collision must occur.
The only possible checks involve the two points of $V$, because $U$ is mapped into $B$ while $V$ is mapped into $B$.
Therefore, this letter takes a constant value on $V$; if $|V|=1$ is considered, the same property holds automatically.

If $X=U$, then $c\notin R$; since the preimages of (EF4), $B$- and the original letter of $C$- all maintain $R$.
When the single-point preimage letter merge $B$ is performed, the external part of this family of sets is also preserved. If $X=V$ is given, then for $c\in R$ and $C$-, the preimage letters remain constant on $V$, and from this part, a set identical to $S\ell$ can be generated.
The remaining letters also maintain the external part $R$. By induction along the shortest quotient path that first reaches the other part, it is evident that the external part of the actual image is always $R$. The length of the path is at most two, but the count of $C$ at the endpoint becomes either zero or two, which contradicts the requirement of selecting exactly one point within the nine layers. Both of these scenarios are therefore excluded.

Therefore, $|C\setminus B|\ge2$. $C$ is a clique of $P_2$, and $|P_2|\le5$ already contains three edges of $B$. If $|C|\ge3$ is added, at least two new points, together with any third point, would contribute at least three new edges outside the triangle $B$, which is impossible. Hence, $C$ must be the set of two points that does not intersect with $B$, and thus (EF3) is proved.

**A two-point coverage route does not have three entrances.** If $\tau(P_3)=2$ and $|B|=3$, then the two-point cover must consist of two points selected from triangle $B$. Given $\Delta(P_3)\le3$, each of these two points has at most one edge leading outside of $B$; therefore, $|P_3|\le5$ holds. Two additional strict edge additions result in $|P_1|\le3$, which in turn implies $P_1=\binom B2$. (EF3) identifies the edge $C$ in $P_2$ that does not intersect with the triangle, forcing the vertex cover number to be at least three—this constitutes a contradiction. Hence

$$
\boxed{\tau(P_3)=2\quad\Longrightarrow\quad |B|\le2.}       \tag{EF5}
$$

This excludes all three-point entrances along the two-point coverage path, and is applicable to any finite alphabet without relying on the binary assumption.
Next, we will address the three-point coverage route.

**After removing three points, only three five-point tight cores remain.** If $|B|=3$, then $P_1$ contains a triangle. Strict edge growth forces $|P_3|\ge5$. Of the twelve exhaustively checked graphs only the original IDs 0,2,4,5,10 contain a triangle and at least five edges. ID 0 is the excluded $K_4$. ID 10 consists of the triangle $B$ with a separate leaf attached to each vertex. It too has a direct analytic exclusion.

Let the isolated set be $J$. The largest independent set $(n-3)$- in this graph consists of exactly four elements: $J$ together with all the leaf nodes, or $J$ together with one triangular node and two non-adjacent leaf nodes. The protected state $a$ is isolated within $P_7$, hence $a\in J$. The kernel of the entrance letter $M$ consists of exactly three-element sets $B$; all other cases involve single elements. Here, the already-proven result $\operatorname{rank}(M)\ge n-2$ is applied.

The auxiliary set $R_0$ is taken to be the independent $(n-3)$- set of $P_6$. The depth of its two-orbit row rank is at least three, and all these images, as well as the image obtained after adding $M$, belong to the aforementioned four sets. Therefore, $M$ must include at least three different members from these sets within itself. The full-leaf set does not contain any point $B$; its image $M$ omits $a$ and thus does not belong to any set.
Therefore, the other three members of the family are all in a safe state. Their images are distinct from each other because $M$ is a bijection on $Q\setminus B$, and the leaf vertex pairs they choose are also different. The union of the three inputs is $Q$, so the union of their three images has a size of $n-2$. However, the union of any three different members of the family contains at least $n-1$ elements, which is a contradiction.

Therefore, the three entrances only need to handle the following three five-point kernels. The numbering follows that of the three-point cover twelve graph.

| original ID | core edge | number of maximal independent core two-point sets |
|---|---|---:|
| 2 | 03 12 14 24 34 | 5 |
| 4 | 04 12 13 23 24 34 | 4 |
| 5 | 03 04 12 14 23 34 | 4 |

## Complete single-letter reduction for the three cores

Let $H$ be the five-point tight core, and let $J=Q\setminus H$, $\mathcal F$ be the unions of these independent two-point sets with $J$. For each letter, at least three different members of $\mathcal F$ still map into $\mathcal F$, and this is precisely due to the aforementioned lower bound on the row rank of the auxiliary sets of depth two.

All $J$ inputs are single-point kernel blocks, and their images are distinct from each other. If $k$ of them are mapped into $H$, then for any member of a safe family, its image in $H$ consists of only two points; therefore, $0\le k\le2$.
The remaining $|J|-k$ isolated inputs form a bijection between the isolated outputs; precisely $k$ isolated outputs are not occupied by any of these inputs.
Whenever any core input is mapped onto an independent set, only these $k$ outputs can be used; otherwise, there will be a collision with the isolated input.

Thus, a single letter can be completely represented by a mapping that consists of five core inputs plus $k$ isolated inputs, and five core outputs plus $k$ isolated outputs. The isolated labels for the inputs and outputs can be renamed separately, and they must be used exclusively for this purpose.
**single-step signature** The obtained representative mapping cannot be regarded as an iteration of the actual automaton letters.
The core kernel blocks must form a clique of $P_3$, with a corank at most equal to two; all other kernel blocks consist of a single vertex. Enumerate all such kernel partitions and block-to-output bijections, ensuring that at least three members of the safe family are retained, thus covering all the actual letters.

For each signature record: the one-step image of all members of the row family (or the entrance), the one-step image of each kernel edge (whether it is a diagonal edge, a kernel edge, or a non-edge), as well as the mandatory distance condition imposed by the mapping from non-edge inputs to kernel edges.
Take the union of all state arrows representing the same signature. All isolated states are contracted into a single vertex $j$, which is then combined with $j\to j$. This results in a hypergraph of the actual state graph, which can be used for necessary checks to ensure strongly connectedness.

At least one compatible letter must merge all three edges of a core triangle and map it into the isolate class. The three merger records must occur in the same signature to give a single three-point kernel block. The arrow from that block into the isolate class must also come from the representative of this signature. Any core triangle and any isolate output are allowed, so the actual entrance letter $M$ is covered with no restriction on the other letters or the alphabet size.

## exact exit distance and merging distance

In a synchronizing automaton, for a family of independent sets $\mathcal I_s(P_h)$, $s\ge2$ of fixed size, and the set $T$ within them, it holds that

$$
c(T)=h+\operatorname{exit}_{\mathcal I_s(P_h)}(T).       \tag{EX}
$$

Proof: The set before the first exit is independent with respect to $P_h$; therefore, the last letter used in the exit process cannot compress this set.
After exit, it remains a set containing $s$- and also includes the edge $P_h$; the compression length is at most $h$. If it is less than $h$, moving the last letter to the front will result in the edge $P_h$ being included in the previous independent set, which is a contradiction. Therefore, the compression length of each image after the first exit is exactly $h$. The shortest compressed word must undergo the first exit process, and the reverse and forward boundary lengths must be equal.

In this calculation, for $h=3$, all maximal independent $(n-3)$- sets form a finite family $\mathcal F$.
Let $f=|\mathcal F|$, and its precise exit distance satisfy $1\le d_i\le f$: the shortest exit path must not contain any repeated members of the set. The compressed length of the auxiliary set $R_0$ is at least seven, hence $\max_i d_i\ge4$.
Each integer layer $1,\ldots,\max d_i$ appears on one of the shortest exit paths. The precise merging distance $e_b$ of core edges belongs to the category $\{1,2,3\}$.

For a common pool of compatible letters, the following requirements must be met simultaneously:

1. $d_i\le1+d_{\ell(i)}$, where the distance at the exit is zero; for each $i$, there must be a letter for which equality holds.
2. If a core edge is merged by a single letter, its distance becomes one; if it is mapped to another core edge $b'$, then the distance of $e_b\le1+e_{b'}$ becomes... Each edge must have a letter that reduces its distance by one.
3. If a non- $P_3$ input pair is mapped to the kernel edge $b$ in one step, then $e_b=3$ holds. Otherwise, the previous non-edges will merge within at most three steps.
4. The pool contains the aforementioned entrance letters, all of which are compatible with the state arrows of the signature and are strongly connected with respect to $H\cup\{j\}$.

The pool must contain every actual letter. Allowing different letters to witness different descents and adding every compatible signature can only enlarge the domain. Exhaustive infeasibility therefore excludes actual automata. A feasible vector by itself supplies no realization.

`problem4_p3_entry.cpp` Complete the enumeration of kernel partitioning within the aforementioned domains, and independently perform exhaustive search for all $5^5+6^6+7^7=873324$ complete mappings for each core. In the subsequent exhaustive search, directly check for collisions, rank, safe sets, and arrows; do not generate new kernel partitions. Allow mappings to be retained, as well as all signatures and the arrows associated with each signature, ensuring consistency in each item.

| original ID | kernel domain mapping number | a mapping that is safe for at least three sets | number of signatures | joint distance vector including the entrance | strongly connected survival |
|---|---:|---:|---:|---:|---:|
| 2 | 26520 | 1236 | 690 | 0 | 0 |
| 4 | 32760 | 746 | 438 | 2 | 0 |
| 5 | 32760 | 522 | 354 | 0 | 0 |

The family order of ID 4 is $01,02,03,14$ (both with $J$ added), and the edge order is $04,12,13,23,24,34$. The two combined vectors are respectively

$$
\begin{aligned}
d&=(4,3,2,1),& e&=(3,1,1,1,2,1),\\
d&=(4,2,3,1),& e&=(3,1,1,1,1,2).
\end{aligned}
$$

Of the two,**all** All compatible letters fix the core vertex $4$; this is determined by examining all the arrows representing the corresponding mappings, rather than just one selected letter. The closure of the single-point $\{4\}$ violates the property of strongly connectedness.

A separate full Cartesian-product enumeration checks the distances without the layer recursion or its pruning rules. For the respective $5^5,4^4,4^4$ exit-distance vectors, filter signatures directly and recompute all set-exit distances by reverse BFS. Then enumerate the $3^{|E|}$ edge-distance vectors, recompute set and pair distances by reverse BFS in the common pool and test strong connectivity by forward BFS from each quotient vertex. Both algorithms give $0,2,0$ entrance-compatible joint vectors, zero strongly connected survivors and the two closed singletons above.
The program also actually performed the forward and reverse control of the manual distance, as well as the true/false control based on the entrance requirements.

Therefore, a three-point coverage path also does not have three entrances. By combining the necessary conditions in (EF5) and the original $|B|\le3$, the following conclusion is drawn in this round:

$$
\boxed{\operatorname{ac}(S,\{a\})=12,\ n=13,\ |S|=9
       \quad\Longrightarrow\quad |B|\in\{1,2\}.}          \tag{EF6}
$$

This conclusion holds for binary and any finite alphabet. The two-point cover property, the entrance lemma, and the exclusion of three-leaf triangles are all proved analytically; the final step in the case of the three five-point kernels involves a computational aid to prove the result for complete finite fields.
In addition, $C$ is a clique of $P_2$, and also of $|P_2|\le5$; therefore, the second entrance must also contain $|C|\le3$.
The remaining single-point and two-point entrances have not been closed yet; therefore, $F_{\rm bin}(13,9,1)$ and $F(13,9,1)$ are still equivalent to $[11,12]$, and it has not been claimed that an upper bound of eleven can be obtained, nor has the entire process of Open Problem 4 been completed.

Re-calculation is only required for the source code:

```sh
python3 run.py script scripts/problem4/upper_bound/problem4_p3_shapes.py
python3 run.py script scripts/problem4/upper_bound/problem4_p3_entry.cpp --threads 3
```

## Verification sources

- [problem4_p3_entry.cpp](../scripts/problem4/upper_bound/problem4_p3_entry.cpp)
- [problem4_p3_shapes.py](../scripts/problem4/upper_bound/problem4_p3_shapes.py)
