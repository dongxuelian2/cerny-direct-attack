---
id: L-SPARSE-ENTRANCES
status: proved
statement: "Under slack collapse with |P₁|≤4 and |P₂|≤5, the distinct external protected preimage columns are linearly independent over ℝ and number ≤q−L+1."
requires: [T-SLACK-COLLAPSE]
---

# Independent first-layer entrances in sparse graphs and linear slack

[Route](main-protection.md) · Uses [T-SLACK-COLLAPSE](thm-slack-collapse.md)

<a id="problem4-slack-two-four-entrance-exclusion"></a>
<a id="problem4-sparse-pair-entrance-independence"></a>

**An analytic proof, which does not rely on exhaustive search.** Let the original automaton be strongly connected and synchronized. Assume that A⊊S, $m=n-|S|$ are non-empty sets, and also assume the existence of ac(S,A)≥L≥m+3, |P₁|≤4, |P₂|≤5.
Still let q=n−|A| and k=q−L be as defined, and denote $\mathcal B$ as the set of all different external protected images of the original letter.
The indication columns for these entrances are linearly independent over the real number field, and moreover

$$
\boxed{|\mathcal B|\le k+1=q-L+1.}\tag{SEI1}
$$

Any finite alphabet and any |A|≥1 are allowed; there is no requirement that S be reachable.
This involves changing the exponential bound of (PSC5) to a linear bound. For [unify the upper and lower bounds on the short-pair edge number](lem-peeling.md#problem4-problem4-short-pair-peeling--2-uniform-short-pair-edge-cap), and for the non-empty candidate sets of m≥3 and $L\ge\binom{m+2}{2}-3$, the above two conditions regarding the number of edges are automatically satisfied: the pure compression upper bound applies to L≤T=binom(m+2,2), while for the two-layer structure of b=T+h−L, the number of edges is at most four and five in each case, thus falling within the scope of this theorem.
It holds specifically when m=4 and L≥12 are satisfied, and at most three entrances exist when q=14 and L=12 are met.
**The extreme values of this parameter or general parameters have not been determined.**.

All B∈ℬ intersect each Sw ( |w|≤L−2 ) in exactly one point and form a clique of P₁. Different B cannot contain each other: if B⊊C, then taking x∈C\B, the strongly connected property implies that x belongs to some Sw of |w|≤m, whereas the intersection numbers of B, C, and Sw are all one, which contradicts the inclusion relationship. The dense set reach property used here is
$\bigcup_{|w|\le m}Sw=Q$.

First, prove that ℬ cannot contain all four edges of some four-cycle C; if it does, then add an isolated vertex to P₁=C.

The vertices of the four cycles are denoted as 0,1,2,3. Since the safe image intersects each of the four edges in exactly one point, the Sw corresponding to each |w|≤L−2 takes exactly one of the two subsets {0,2} or {1,3} on C.
Fix any arbitrary actual letter f and denote it as $X_i=f^{-1}(i)$. If Xi is empty, then for each |w|≤L−3, its corresponding Swf will omit i, and consequently also omit its corresponding point i+2 (mod 4).
Due to L−3≥m, the union of these Sw results in Q, and Xi+2 is also empty. None of the four fibres can be empty, because Sf must contain at least one binary part. Therefore, if any fibre is empty, all outputs that fall into C will belong to the same binary part, and the edges in C will not cross the preimages of different outputs.

If all four Xi are non-empty, the pre-images of these four cycle edges form a complete four-cycle expansion graph with Xi as the four groups, and all these edges belong to P₂. Any |Xi|≥2 will result in at least six edges, which is contradictory to |P₂|≤5.
Therefore, the four Xi are all isolated vertices, and the pre-images of their edges form another cycle C′ consisting of four vertices. P₂ contains C∪C′.
Two different quadrangles can have at most two edges in common, because any three edges of a quadrangle already form a path that determines the fourth edge. Therefore, |P₂|≤5 imposes a constraint on C′=C.

In summary, for each letter, the set of pre-images of P₁ under different outputs all belong to P₁.
Since the instantaneous collision originally occurs at P₁, the short-pair recursion yields P₂=P₁, and consequently P_h=P₁ holds for all h≥1. This contradicts the fact that in a synchronizing automaton, every pair of states can eventually be merged, thus ruling out the possibility that all four entrances could appear simultaneously.

Now, check the linear independence of the entrance indication columns. Since |P₁|≤4, each entrance is associated with at most three points.
A single-point entrance does not belong to any other entrance, and its exclusive coordinates can be used to eliminate it in column relationships.
If there exists a triple entrance B, then at least three P₁ edges have been used to form the three cycles associated with this entrance; no other triple entrance can exist. Any binary entrance cannot be contained within B, so there can be at most one such entrance, and it must have unique coordinates that are not shared with B. Therefore, all columns are independent.

Otherwise, all the remaining entrances would consist of sets of two elements, that is, they would represent the columns indicating the edges of a graph with at most four edges.
By successively eliminating the edge vertices from the linear relationships using their coordinate values, the non-trivial part of the remaining graph can only consist of three or four cycles.
The unsigned vertex-edge incidence matrix of a triangle is invertible over the reals. A four-cycle would require all four cycle edges, already excluded by the obstruction for the actual letters. Therefore all entrance indicator columns are linearly independent.
By the proof of (PSC5) their affine hull has dimension at most k. For t linearly independent vectors that dimension is t−1, hence t≤k+1, proving (SEI1).

In addition, the total support limitations for the entrances and exits can be determined. Different binary entrances each use a different P₁ edge;
If it has three entrance points, it uses three edges, and these three edges cannot serve as separate entrance points.
Therefore, $\sum_{B\in\mathcal B}(|B|-1)\le4$, and thus
$|\bigcup\mathcal B|\le|\mathcal B|+4\le k+5$.
This restriction applies only to the support of the outer entrance at the first layer of all letters, and does not affect the support of the preimage of subsequent words.

The four-cycle exclusion in the proof actually presents a local dynamic obstacle: as long as P₁ consists of four cycles along with an isolated vertex,
For |P₂|≤5, and any actual image of length at most m+1, a binary partition is chosen for each cycle.
strong connectivity rules out synchronization. This obstruction uses the fibers and images of actual letters and never composes arbitrarily chosen isomorphic isolate representatives. `check_rank_descent.py` independently checks the preimage closure claim on all maps for n=4,5,6 and retains a permutation control where it fails if six edges are allowed.
This is merely limited control; the conclusion regarding any number of states follows from the above proof.

**Generalize this to the actual short-preimage layer.** Take any 1≤h≤L−m−2; assume
|P_h|≤4, |P_(h+1)|≤5. Let ℱ_h contain all the different external elements of |u|≤h and p∈A.
The pre-image u⁻¹(p)⊆U does not include any protected single points. Therefore, these indicator columns are linearly independent, and

$$
\boxed{h\le|\mathcal F_h|\le k+h,\qquad
\left|\bigcup\mathcal F_h\right|\le k+h+4.}\tag{SEI3}
$$

Here are the actual pre-images of short words generated from the same alphabet, not arbitrary boolean zeroized columns.
Every preimage is nonempty. If it contained both a protected point and another point, reaching the latter within m steps would contradict the safe one-count condition. Thus it is a protected singleton or an entirely exterior set.
Each element of ℱ_h is a clique of P_h; they do not contain each other, and each of them intersects precisely with one point of Sw in each |w|≤L−1−h. Due to L−2−h≥m, the dynamic exclusion rule mentioned above applies word by word to these four cycles:
If all four cycle edges are actual pre-images, then the pre-image of each letter pair with respect to the P_h edge is contained within P_h. This leads to P_(h+1)=P_h, and thereafter the short-pair graph will never grow any further. The same argument for identical leaf vertices and triangles thus proves that all χF are linearly independent.

To verify the quantity bounds, it can be shown that after removing the protected coordinates, the row rank of the safe orbit V_(L−1−h) is at least L−h. Therefore, its null space has at most k+h dimensions and contains all elements belonging to the set dχF−1_U.
Let T=S\A. If these F have k+h+1 distinct non-zero intersection points with T, then the corresponding columns become linearly independent when restricted to T. However, this contradicts the fact that k+h+1≤d−1 implies a zero-dimensional space, which is impossible.
Therefore, z∈T does not belong to any F. The coefficient sum in the column relationship checked by the z coordinates is zero. Furthermore, due to the independence of χF, it can be concluded that all centered columns are also independent, thus proving the case for |ℱ_h|≤k+h.
They form a basis in the dual space H_h modulo H₀; this dual space increases in dimension by at least one in each step within the safe range, hence |ℱ_h|≥h. The total support bound is still determined by the count of the four edge components.

In particular, for the non-empty candidate domains of m≥3, 1≤h≤4, and $L\ge\binom{m+2}{2}+h-4$, the required restrictions on the number of edges in the two layers are automatically determined based on the uniform short-pair edge count bound, and thus the above conclusion holds.
When the number of edges in a certain layer exceeds the assumed value, this assertion of independence can no longer be applied.

**The three entrance branches of q=14.** Take m=4, L=12, and |ℬ|=3 again.
In the contraction model of (PSC1), let the size of the protected set be denoted as r'.
The three centered entrance columns are independent. The proof of (PSC5) supplies an initial exterior coordinate omitted by all three. Evaluating a column relation there forces the coefficients to sum to zero. Independence of the uncentered entrance indicators then forces them all to vanish.
Therefore, dim H₁=r'+3, the first layer has already exhausted the additional growth provided by k=2.
[dual space constraint](thm-slack-collapse.md#problem4-protected-slack-collapse) Thus, it is given that

$$
\dim H_i=r'+i+2\quad(1\le i\le11),\qquad
\dim V_j=j+1\quad(0\le j\le10),\qquad
H_i=V_{11-i}^{\perp}\quad(1\le i\le11).\tag{SEI2}
$$

Each subsequent safe layer must add exactly one additional direction. This conclusion does not apply to the cases of one-entry and two-entry branches.
They may still consume the remaining codimension at later layers.

Under the new labeling scheme, the three sets of the first layer exhibit only eleven static configurations, as listed below. The single-point entrance is always located outside of all other entrances.
A triangle has three entrances, while a line segment has two entrances.

| The sizes of the three entrances | Relative position of non-single-point entrances | shape number |
|---|---|---:|
| (1,1,1) | It is nothing but a single entrance point. | 1 |
| (1,1,2) | an edge | 1 |
| (1,1,3) | a triangle | 1 |
| (1,2,2) | Neither side intersects the other, or they share a common endpoint. | 2 |
| (1,2,3) | The edge either does not intersect the triangle or shares a common vertex with it. | 2 |
| (2,2,2) | Three independent edges: P₃⊔K₂, P₄, K₁,₃ | 4 |

Proving completeness: The contrainclusion and the exclusion of four P₁ edges rule out all other combinations of sizes; three two-point entrances cannot form a triangle, because the three one-counting equations would force each vertex to assume the value one-half.
The four graphs in the table are exactly the forests with three edges, up to isolates. The union of the three entrances therefore has at most six points.
If [Ten-layer common intersection boundary (PD2)](lem-protected-delay.md#problem4-universal-protected-delay) is used again, (1,1,1) is also excluded: all three single points, together with A, belong to J₁₀. Thus, it follows that
|J₁₀|≥r+3=n−11>n−12.**This final step relies on the existing complete computational assistance to rule out such possibilities.**,
Therefore, “the remaining ten types” should be referred to separately from the previous pure-paper-based classification of eleven shapes.

If the same letter supplies three entrances at the same time, these entrances must also be pairwise disjoint. Given [letter rank bound](lem-peeling.md#problem4-problem4-short-pair-peeling--3-a-word-rank-bound-and-its-letter-consequence), the total corank is at most two; therefore, $\sum_{B\in\mathcal B}(|B|-1)\le2$.
Taking (PD2) into account, only three cases remain: (1,1,2), (1,1,3), and (1,2,2), which do not intersect with each other.
These are necessary conditions; it has not been ruled out that the remaining cases in the table can be satisfied by different letters, nor has it been proven that any of these remaining configurations can be realized by a strongly connected synchronizing automaton.

## Construction and Character-by-Character Security

Retain all U, and replace A with r' new protected states. For each original letter f, retain all transitions in U that map to U; map the aforementioned j entrances Bi to j different new protected outputs respectively.
arbitrarily select j new protected inputs and bijection them onto Z; bijection the remaining r'−j protected inputs onto the unprotected protected outputs. This is feasible because of j≤r'.

For each newly selected letter in this way, all its conjugates under any possible re-labeling at the new protected state are also added.
This only involves a limited addition of letters; the differences between external actions and between each entrance Bi remain unchanged.

For any external set containing |T|=d, the original set A∪T becomes safe after applying f if and only if:
Each Bi intersects with T at exactly one point; f is a surjection on T\(∪Bi), and its image does not intersect with Z.
Any conjugate of the new set A'∪T with respect to f satisfies exactly the same conditions.
When safe, the new external sets on both sides are also the same, namely
$Z\cup f(T\setminus\bigcup_i B_i)$.
Induct letter by letter up to the first unsafe step. Every new word projects to an original word of the same length and every original word has a lift of equal length. Safe images correspond and the first success occurs at the same time, proving (PSC1).

In fact,**The length of the first individual avoidance is also preserved.**. Allow T of any size and drop the one-step noncompression requirement. When the current set contains the entire protected block, the next image still contains that block exactly when each Bi meets T. The condition is identical in the original and new models. Whenever the block survives, the exterior images still coincide. Induct over all words up to the first avoidance.
The original model can reach outside of A after synchronization, so it must avoid words of limited length for the first time; the new model also necessarily contains words that avoid A'.
This does not claim synchronization of the new model, but it is sufficient to rule out the premature convergence of the following dual spaces.

Each letter provides all the protected outputs, and the sets of external outputs on both sides are the same.
The original total rank and the new total rank are r and r' respectively, plus this external output number; thus, (PSC2) can be proved.

## Strongly connected graphs and short-pair graphs

When the new protection blocks are compressed together into a single graph vertex, the resulting directed graph is precisely the graph obtained after compressing the original letter graph by A, hence it is strongly connected. In the new model, it is possible to reach any protected state from any external point.
Since all conjugates that preserve the re-labeling are included, the last edge entering the protected block can be modified to reach any specified protected state; similarly, any protected state can be exited through a corresponding conjugate.
Paths that are entirely contained within U remain unchanged. Therefore, the new model itself is strongly connected.

The codimension of the new model remains m. Given its strongly connected nature and (PSC1), it can be further demonstrated using m that the new protected state is also isolated within P_(L−m−1).
Suppose that a pair of points in U can be merged in h≤L−m−1. Before the final collision occurs, the trajectory must not touch any protected blocks; otherwise, the remaining suffixes would merge a pair of states that involve protected points.
The transitions in both directions within U are the same, and the final step, when entering the protected block, also results in a collision within the same Bi. The original letters correspond one-to-one with their respective types, so the conditions hold in both directions, resulting in (PSC3).

## Verification sources

- [check_rank_descent.py](../scripts/problem4/check_rank_descent.py)
