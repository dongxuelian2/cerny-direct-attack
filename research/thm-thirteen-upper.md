---
id: T-THIRTEEN-UPPER
status: computer-assisted
statement: "For every r≥1, 11≤F_bin(r+13,r+9,r)≤F(r+13,r+9,r)≤12."
requires: [T-TWELVE-STRIP, T-SIXTH-LAYER]
---

# Second-layer structure and twelve steps on the q = 13 strip

[Route](main-entrances.md) · Uses [T-TWELVE-STRIP](thm-twelve-strip.md), [T-SIXTH-LAYER](thm-sixth-layer.md)

**Later result.** The [exact thirteen-state strip](thm-thirteen-strip.md) gives 11 for every stated parameter. The upper bound of twelve below is an intermediate result.

<a id="problem4-q13-second-layer"></a>

**Analytic proof; 2026-10-14.** The new derivation relies on the established [Sixth Layer 3-Point Cover Theorem](thm-sixth-layer.md#problem4-sixth-layer-three-cover), and therefore still inherits the computational auxiliary properties of that theorem. The single-point exclusion at the first entrance also makes use of [q=12 Edge Bounding Lemma](thm-twelve-strip.md#problem4-protected-collapse-strip).
The derivation from Q13-1 to Q13-4 represents a necessary structural step; Q13-5 further eliminates the possibility of fourteen-state flags, thereby reducing the upper bound of the entire q=13 boundary to twelve.
All conclusions allow the use of any finite alphabet, and the upper bound reduction does not require S to be an image of all reachable states.

## Q13-1: For a short-pair graph with at most four edges, the row rank of the largest independent set is at most four.

Let the simple graph G satisfy conditions |E(G)|≤4 and τ(G)=3. Define M(G) as the matrix composed of all the rows corresponding to the characteristics of the maximum independent sets, then

$$
\boxed{\operatorname{rank}_{\mathbb Q}M(G)\le4.}\tag{Q13.1}
$$

If G is binary, then according to the matching theorem of König, there exist three non-intersecting matching edges. Each minimum three-point cover must select one vertex from each of these three edges and cannot select any vertices outside the match. Therefore, each maximum independent set selects one vertex from each matching edge and includes all vertices outside the match. Its affine dimension is at most three, and its linear row rank is at most four. It is not required that all vertices must be included in the maximum independent set.

If G is not binary, at most four edges are required to make the only possible odd-cycle a triangle. If there is no fourth edge, or if the fourth edge touches this triangle, then two points are already sufficient to cover all edges, which violates τ(G)=3.
Therefore, G is precisely the disjoint union of K3 and K2, plus the isolated vertex. The largest independent set consists of one point chosen from the triangle, one point chosen from the single edge, and all the isolated vertices; its affine dimension is 2+1=3, and again, we obtain (Q13.1).

The threshold of four edges cannot be increased to five: The five characteristic rows of the largest independent sets of C5 form a full-rank five-dimensional matrix, and the same holds for τ(C5)=3. This also indicates that the same argument cannot be directly applied to |P2|≤5 in the case of target twelve.

## Q13-2: For any thirteen-step compression candidate, the second-layer vertex cover number is at most two.

Suppose the original automaton is strongly connected and synchronized, n≥8, |S|=n−4, and assume c(S)≥13 as well.
Given by L=13 as [short-pair graph boundary](lem-peeling.md#problem4-problem4-short-pair-peeling--2-uniform-short-pair-edge-cap)

$$
|P_h|\le h+2\quad(1\le h\le8),\qquad |P_2|\le4.
\tag{Q13.2}
$$

Given τ(P6)=3, take the independent set (n−3)- of P6 to form R. For each |w|≤4, Rw still contains the point n−3, which is independent within P2; otherwise, either w itself, or w followed by at most two steps of merging, would result in R being compressed within six steps. The original automaton is synchronizing and strongly connected, and its trajectory space

$$
W_i=\operatorname{span}_{\mathbb Q}\{\chi_RD_w:|w|\le i\}
$$

It cannot come to a halt before covering the entire space; hence dim W4≥5.
If τ(P2)=3, then all of the above Rw sets are the maximum independent set of P2. However, given (Q13.1) and also dim W4≤4, there is a contradiction. Moreover, P2⊆P6 has already provided τ(P2)≤3. Therefore

$$
\boxed{c(S)\ge13\quad\Longrightarrow\quad \tau(P_2)\le2.}
\tag{Q13.3}
$$

This conclusion does not require the existence of a protected set or the equality holds condition avoid-or-compress.
It should be noted that the four-step property of synchronization for W4 and the six-step incompressibility property of the auxiliary set R do not allow the direct substitution of the orbital rank of the original set S into the matrix representing the maximum independent set.

## Q13-3: The first entrance among the thirteen candidates for the equality holds must be point 2.

Now, let n=r+13, |S|=r+9, |A|=r≥1 be taken, and assume ac(S,A)=13 exists.
Denote it as U=Q\A. By the Lemma of Common Protected Pre-images, there exists a non-empty common first entrance B⊂U.
The complete pre-images of all protected outputs are either protected single letters or B, and at least one letter actually uses B.
Each image of depth at most eleven intersects B in exactly one point, and B is a clique of P1.
Given (PC6) and the rank bound, |B|∈{2,3} already existed in the first place.

To rule out these three possibilities, it is first necessary to clarify the applicability of the second entrance lemma in this parameter setting.
For any letters f and D=f⁻¹(B), they each appear exactly once in all images whose depth is at most ten.
If D contains the protected state p, then D={p}; otherwise, another point in D cannot be reached within four steps.
The same reason applies here: no external counting set can truly contain another in its entirety.
There must exist an external preimage C≠B; otherwise, the preimage of each letter pair A∪B would be contained within A∪B, and its non-empty complement would not be able to enter A∪B, violating the property of strongly connectedness.

By removing the safe rows with depth ten to protect the coordinates, the dimension of the row space on U becomes eleven, while the dimension of the null space remains two; this space is spanned by 9χ_B−1_U and 9χ_C−1_U.
Therefore, the indication vector for each external D is present within span{1_U,χ_B,χ_C}.
Each safe image has nine external points, but it intersects with B and C at one point each. Therefore, the complement grid U\(B∪C) contributes at least seven points. By checking the boolean vectors based on the four intersecting or three non-intersecting grids of B and C, it is found that only B and C remain as countable sets. Thus

$$
f^{-1}(B)\in\{\{p\}:p\in A\}\cup\{B,C\}.
\tag{Q13.4}
$$

If |B|=3, then P1 obtained from |P1|≤3 is indeed a triangle on B.
At this point, the proof for [Three-Point Entrance Lemma (EF3)](thm-first-entrance.md#problem4-three-entrance-p3-reduction) applies item by item:

- It only utilizes the counting property of the first and second entrances, the four-step process to reach the target state, and dim aff{Sw:|w|≤2}=2.
  The counting property mentioned here persists up to a depth of ten; the equality flag indicates the existence of the same two-dimensional affine space.
- For each letter at the entrance, merge B and inject it externally; for any protected isolated vertex, its image still lies within the three-state set B, and constant transitions are defined for these cases. All protected states belong to the fixed external part R of this proof.
- The actual path excluding either single point C or |C\B|=1 consists of at most two steps; the family of invariant sets {R∪{b}:b∈B} in the case of a single point cannot achieve synchronization, and this holds true for any |R|=s−1.

Therefore, the same proof leads to |C\B|≥2. C is a clique of P2, and P2 already contains three edges related to B.
|P2|≤4, therefore C can only be a set of two points that does not intersect with B. Thus, P2 contains K3⊔K2.
This forces τ(P2)≥3 to be in contradiction with (Q13.3). The three possible cases are ruled out, resulting in

$$
\boxed{\operatorname{ac}(S,A)=13\quad\Longrightarrow\quad |B|=2.}
\tag{Q13.5}
$$

It is not assumed here that the protected blocks remain synchronized after contraction; all contradictions regarding track rank, auxiliary sets, and synchronization are considered in the original automaton.

## Q13-4: The kernel blocks of all letters contain at most two points.

Write B={x,y}. If z is also a neighbor of x and y with respect to P8, then take the prefix u whose length is at most four and which leads to z.
Su contains exactly one of x and y, and also contains z; further merging it in at most eight steps allows us to compress S within twelve steps, which is contradictory.
therefore

$$
N_{P_8}(x)\cap N_{P_8}(y)=\varnothing.\tag{Q13.6}
$$

In particular, B is not contained in any triangle of P1. If P1 contains another triangle, then the union of this triangle and edge B must have at least four edges, which contradicts |P1|≤3. Therefore, P1 does not contain any triangles. Given that the corank of each letter is at most two, the non-trivial kernel blocks of each non-permutation letter can only consist of one two-point block or two non-intersecting two-point blocks.
This is a restriction that applies to all letters, not only those that use the safe entrance.

## Independent small graph check and the still-open range

run

```sh
python3 run.py script scripts/problem4/upper_bound/problem4_p2_rank.cpp
python3 run.py script scripts/problem4/upper_bound/problem4_p3_shapes.py
python3 run.py tau4 --threads 8
```

The first program enumerates all 34,099 labeled graphs with two to eight vertices and at most four edges. Of these, 969 graphs that have no isolated vertex and thus support connectivity are retained, and among them, 520 graphs with a vertex cover number of three all satisfy the condition that the row rank is at most four.
A non-isolated support with at most four edges cannot cover more than eight points, thus it completely covers the support domain of (Q13.1).
Adding an isolated vertex does not change the rank of that row, because its coordinates can always be reconstructed from those of the non-empty largest independent set.
The integer elimination process is identical to that of modulo 65537 elimination, and the accuracy of the latter is ensured by the eight-order zero-one submatrices of Hadamard.
The rank-four positive control of 3K2 and K3⊔K2, as well as the rank-five boundary countercontrol of C5, were all successfully established.
The second existing program once again obtained the original thirteen two-point cover kernels and twelve three-point cover kernels.
The third command reperformed the sixth-layer reduction that it depended on: It thoroughly checked 32,768 six-point graphs and 2,097,152 seven-point graphs, and once again identified two six-point cores and seven seven-point cores. The signatures and arrows generated by the two single-letter generators for these nine cores were completely consistent; in addition, all nine domains examined through the thorough distance and strongly connected checks survived without any issues.
Subsequently, thirteen-state two-flag routes were completely recalculated, as detailed below.

## Q13-5: Elimination of the complete necessary condition for fourteen states

**Computing an auxiliary upper bound for any finite alphabet.** For all r≥1, it holds that

$$
\boxed{11\le F_{\rm bin}(r+13,r+9,r)
\le F(r+13,r+9,r)\le12.}\tag{Q13.7}
$$

There is no definite choice between eleven and twelve here. Similarly, the upper bound does not require that the initial S be reachable.
Prove that assumption ac(S,A)=13, which can be contracted through PC1 and PC2 to a strongly connected model consisting of N=14, |S'|=10 and a single protected state *. Since the short-pair graph preserves properties precisely in the first eight layers, the original model’s τ(P6)=3, the complete P3 kernel classification, P1 classification, and the fact that the letter rank is at least n−2 all hold true for this model; moreover, its letter rank is at least twelve.

It is once again necessary to avoid directly applying synchronization to the contraction model. The following parametric argumentation completes the computational prerequisites:

1. The original safe trajectory removes duplicate protection coordinates, resulting in dim V_i=i+1 ( 0≤i≤12 ).
   V12 is equal to $(10e_*-\mathbf1)^\perp$. If it remains unchanged when applied to letters, then each letter maps $10e_*-\mathbf1$ to its own scalar multiple.
   This column only contains two values: 9 and −1, which forces the multiple to be 1; the presence of f⁻¹(*)={*} violates the property of strongly connectedness.
   Therefore, V13 represents the entire space. By applying the dual-space argument used for PC4, it can be concluded that
   $H_i=V_{12-i}^{\perp}$, dim H_i=i+1.
2. Take the independent set R of eleven elements from P6. If the rank of the track rows in its first two layers does not exceed two, there exists an invariant set {R,T}; being strongly connected forces R∪T to consist of all fourteen elements.
   If both are mapped to the same set of letters, the rank can at most be eleven, which contradicts the requirement that the rank must be at least twelve.
   Otherwise, for all letter permutations R,T, the non-empty eight-point intersection remains unchanged, which still leads to a contradiction.
   Therefore, the rank of the single-letter safe row in the auxiliary eleven-point family is at least three.
3. At layer i of the flag, the complete family of P3 independent ten-point, one-counting set families must have a row rank of exactly 13−i; for any letter, the rank of its subfamily of safe rows is at least 12−i.
   If the complete family consists exactly of 13−i rows, and all these rows are actual short images, they can be used to exclude mixed short words.
   These rank thresholds are obtained from V_(12−i) and V_(11−i), rather than using the values corresponding to the thirteen states.
4. Iterate a one-letter representative only once at least thirteen points have explicit labels. At most one anonymous point then remains, so the representative is the complete transformation. With more anonymous points use only one-step checks and the arrow-union relaxation.
   Reaching the pruning stage in four steps still requires only the use of the first seven layers; this is an effective but weaker condition.

First, the first and second entrances still enumerate all sizes from one to three points, while retaining the triangle and the K4 kernel.
Therefore, this exclusion is valid.**no dependency** Reducing the number of two-point entrances for Q13-3 is also of no use.
|P_h|≤h+2 The old kernel needs to be removed; in practice, what is calculated is a larger relaxed domain that includes all actual candidates.
At each layer the same compatible letter pool must supply each actual new preimage. All suppliers generate the full next working domain. Common supply, strong connectivity and bounded-depth mixed-word tests handle arbitrary finite alphabets without a binary or other size cap.

To implement `full_fiber_flags_q13.cpp`, use the same flag code for the fourteen-state parameters, while retaining the eleven-layer pre-images. The twelfth layer is not represented; this does not affect the negative result obtained, since all candidates were already excluded at the tenth or eleventh layer. If any branch survives until the eleventh layer, the program should return an inconclusive result; such an interruption cannot be considered a complete analytic proof of equality holds.
The complete running results are as follows. The cell contains “Total number of tasks at this layer / and number of survival distance vectors”:

| flag layer | τ(P3)=2 | τ(P3)=3 |
|---|---:|---:|
| 3 | 287 / 453 | 435 / 1108 |
| 4 | 133 / 465 | 144 / 1122 |
| 5 | 166 / 473 | 171 / 1142 |
| 6 | 180 / 481 | 201 / 1158 |
| 7 | 194 / 483 | 216 / 1170 |
| 8 | 261 / 56 | 250 / 83 |
| 9 | 168 / 23 | 101 / 12 |
| 10 | 96 / 0 | 115 / 19 |
| 11 | — | 316 / 0 |

The two initial routes have 1513 / 3036 original entrance options respectively. After kernel automorphism reduction, the number becomes 537 / 1060. After ranking and filtering the initial set families, the resulting value is 287 / 435 as listed in the table.
All tasks are completed at each stage, with no timeouts or unresolved branches; both complete executions return a value of zero.

The single-letter direct assignment and the independent kernel partition generator compare each work item one by one, retaining the mapping, distance signature, supply flag, and arrow. All of them must be consistent. Modulo 65521 elimination remains precise in fourteen dimensions:
For the Hadamard class of 14-order zero-one matrices, its bound is $15^{15/2}/2^{14}<40390<65521$; for matrices of lower orders, this bound is even smaller.
Independently perform integer elimination while verifying the rank conditions used.
The fourteen-state version is also controlled by all 32,768 six-point short-pair graphs and 512 small letter pools.
The latter checks the hybrid word by iterating through each sub-alphabet, the literal word tree, and the independent subset BFS.

As a parametrically modified regression, both complete routes for the thirteen states were reconstructed from scratch:
The number of tasks involved in the two-point coverage route at layer nine 87 is zero, and the same holds for the three-point coverage route at layer ten 283. The results obtained by counting layer by layer are consistent with the original proof.

```sh
python3 run.py script scripts/problem4/upper_bound/full_fiber_flags_q13.cpp --all-entrances --quotient --threads 8
python3 run.py script scripts/problem4/upper_bound/full_fiber_flags_q13.cpp --all-entrances --tau3 --quotient --threads 8
```

Since the domain of all necessary conditions is empty, there are no candidates for contraction, and therefore the original equality hold thirteen also does not hold.
The unified construction of two components t=3 and p=r+6 provides an eleven-term lower bound for binary automata that are strongly connected, synchronized, and S reachable, thus completing (Q13.7). This is a computational auxiliary proof; no formal Lean assertion has been made.

On the lower-bound side a restricted fourteen-state construction was checked in full. Fix a long seven-cycle and allow the exterior permutation to have any of the fifteen cycle partitions of seven. The other letter is an involution on eight points with one redirected arrow.
There are a total of 641,760 redirection transfers, 96,448 strongly connected synchronizing candidates, and 3,375,680 subset tests, with the highest value being eleven. This domain does not provide a twelve-step construction method; moreover, since it is not applicable to all automaton domains, it cannot be used to further reduce the upper bound of (Q13.7) to eleven.
For the optimal candidate for printing, the independent ordinary subset BFS results in the shortest reachable word length of fourteen and the shortest reset word length of seventy-nine for ac=11 and S respectively; however, this candidate does not improve the known lower bound.

## Verification sources

- [problem4_p2_rank.cpp](../scripts/problem4/upper_bound/problem4_p2_rank.cpp)
- [problem4_p3_shapes.py](../scripts/problem4/upper_bound/problem4_p3_shapes.py)
- [full_fiber_flags_q13.cpp](../scripts/problem4/upper_bound/full_fiber_flags_q13.cpp)
