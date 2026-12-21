---
id: L-XOR-GUARDS
status: proved
statement: "For m pairs and common J with singleton fibres on J, the nonempty domain of binary transversals sent to full transversals with J is described by unary and binary XOR equations. Each output bit there is constant or a possibly complemented input bit."
requires: [D-AVOID-COMPRESS]
---

# Single-equation safety and extremal affine flags for matching transversals

[Route](main-transversals.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-matching-transversal-guards"></a>

**Analytic lemma; for any m.** Divide the naming core into m matching pairs, and the remaining states form the independent set J. Let y∈{0,1}^m denote the set of all possible combinations of one endpoint from each pair, together with all elements from J, resulting in the set T_y.
Fix the transformation f; assume that f is a surjection on J, and that the image of J does not coincide with the image of any other input.
Let H_f={y:T_y f still consist of matching cross-sections of the same size, together with all sets J}. A more general conclusion can be drawn first:
As long as H_f is non-empty, it can be completely described by unary and binary exclusive-or equations. In the case of H_f, each output matching coordinate is either a constant or one of the input coordinates together with its complement. If the codimension of H_f is equal to that of k, then f will at most cause the two endpoints of 2k input matching pairs to belong to different output groups.

**Tree and simple-cycle decomposition on the output set.** Remove all common inputs and their outputs that remain within J, and retain κ common inputs that cross into the tight core, as well as κ auxiliary outputs. The outputs are divided into m matching groups and κ auxiliary single-point groups; the safety condition ensures that the number of selected points in each group is exactly one. Input pairs whose endpoints belong to the same group always contribute one point, and are referred to as inactive pairs. Each other input pair corresponds to an edge that connects its two output groups, and is called an active edge; parallel edges are allowed, and self-loops are not permitted. Common inputs also contribute a fixed amount of one point to their respective output groups.

In a connected component of the active edge graph, there are v output groups and e edges, in addition to c fixed contributions. Any safe assignment satisfies e+c=v, and connectivity ensures e≥v−1.
Therefore, this component can only be a tree ( e=v−1, c=1 ) or a multi-graph with a single cycle ( e=v, c=0 ).
In a tree the unique fixed contribution specifies a root. Starting at that root, require each other group to receive exactly one point, edge by edge. This fixes every active variable uniquely. In a unicyclic component the attached tree edges are fixed in the same way. Exactly two orientations of the cycle are feasible, making every cycle variable equal to a single free bit or its complement.
Diagrams consisting of two cycles formed by two parallel edges are also included. For an output group without active edges, its fixed contribution must be exactly one; otherwise, H_f would be empty.

Therefore, the relaxed domain is indeed the solution set of the unary and binary exclusive-or equations. The unique contribution of each output group either comes from a fixed input or a complete inactive input pair, or from the free bit of the same cycle; thus, the output coordinates can also be represented as fixed constants or signed copies. Each tree component contributes to the codimension v−1, and each single-cycle component also contributes v−1; each component satisfies e≤2(v−1), hence the total number of active pairs is ≤2k.
These descriptions also indicate that the rational affine dimension is equal to the affine dimension of the binary field; not all affine sets over binary fields possess this property, and only the special cases of the one-variable and binary relationships mentioned above are considered here.

**A corollary of the codimension one theorem.** If the row rank of these safe source rows is at least m, then H_f must be exactly one of the following three values:

- the entire Boolean cube;
- The set of solutions of a univariate equation y_i=ε;
- The set of solutions to a binary equation y_i⊕y_j=ε.

On H_f, each matched coordinate output is either a constant, one of the input coordinates, or its complement.
Therefore, there exists a fixed signed copy mapping Φ_f:{0,1}^m→{0,1}^m that produces the correct output for the entire set H_f. This statement only guarantees matching safety and does not ensure the independence of additional cross-edges.

**Proof.** The common inputs and their outputs that remain within J upon deletion are retained, along with κ common inputs that enter the tight core and κ auxiliary outputs. The outputs are divided into m matching groups and κ auxiliary single-point groups, with the safety condition being that the number of selected points for the preimage of each group is exactly one. This approach ensures both injectivity and the preservation of all auxiliary outputs.
These counts are denoted as c+Vy=1, where the i th column corresponds to e_{group(f(i,1))}−e_{group(f(i,0))}. The affine dimension of the safe source family is at least m−1, hence rank V≤1. If V=0, then the non-emptyness ensures the safety of the entire cube.

If rank V=1, then all non-zero columns support the same two output groups A and B, with at most one sign difference between them. Let the number of such active input pairs be denoted as ℓ. Each active pair contributes one unit to A∪B, but since the total capacity of the two groups is only two, it follows that ℓ≤2. ℓ=1 yields a linear equation with one variable. When ℓ=2, if the equation allows only a single combined value for both coordinates, then the affine dimension can at most be m−2, which is a contradiction; therefore, the relationship between the coordinates must be either equal or opposite, that is, it represents a binary XOR equation.

For the output coordinates, the unique contribution of an inactive output group comes from either a fixed common input or a complete inactive input pair; therefore, it is either a constant or a single-coordinate function. When ℓ=1, the active variables are already fixed, and the conclusion remains the same. When ℓ=2, the two active variables are either equal or opposite, and neither of the active groups can accommodate any additional inputs; thus, their output bits are also single-coordinate functions of the same free bit. This proves the existence of Φ_f; its extension outside the safe domain does not claim to equal the actual image set.

**Common equation for extreme matching branches.** Let m≥2, n≥2m, |S|=n−m and the short-pair graph G=P_h satisfy τ(G)=m; their non-isolated supports are precisely the points in 2m, and also c(S)≥h+m+1.
Therefore, the actual image of depth ≤m is always the maximum independent set of G; its row rank is ≥m+1, and their union is Q.
[Full-rank Matching Lemma](thm-full-matching.md#problem4-full-rank-matching-cores) Applicable conditions: The core has a unique perfect match, all maximal sets are its intersections, and the row rank is exactly m+1. Each letter preserves a source image with a depth of ≤m−1; the row rank of the source family is ≥m. P₁⊆G Ensures that the function satisfies the properties of injectivity and uniqueness of the source image for inputs J.
Therefore, all letters possess the aforementioned H_f and Φ_f properties.

Let K_d denote all initial boolean assignments with word length ≤d such that each prefix matches a safe value.
K₀={0,1}^m, and also

$$
 K_{d+1}=\bigcap_{f\in\Sigma}
 \bigl(H_f\cap\Phi_f^{-1}(K_d)\bigr).\tag{MGF}
$$

It can be concluded by induction that each K_d is an affine set over a binary field and can be represented solely by unary and binary exclusive-or equations; the constant contradiction leads to the empty set. If K_d=K_{d+1} is non-empty, it maintains matching safety for each actual letter, so no reset word can compress the set of sizes n−m≥2 within it, which constitutes a contradiction. Therefore, before becoming empty, the inclusion relationship is strictly consistent at each step. The fact that the set S is slow ensures that K_m is non-empty; hence, it must

$$
 \boxed{\dim_{\mathbf F_2} K_d=m-d\ (0\le d\le m),
 \quad K_{m+1}=\varnothing.}\tag{MGF=}
$$

In particular, the codimension of K₁ is exactly one: at least one letter has a non-trivial safe equation, and the safe equations for all such letters are identical. Therefore, the ten-point tight core of m=5 can have only 2m+2\binom m2=30 possible common equations. This conclusion does not involve independently renaming the auxiliary outputs of different letters before combining them; both the matching safe domain and Φ_f are defined based on fixed actual core coordinates. It also does not exclude the seventeen-step candidate solely on this basis; the true short-pair distance must also be satisfied simultaneously.

**Complete small transformation control.**`matching_guard_control.cpp` Check all 763082 naming transformations for m=2, κ=0,1,2, m=3, and κ=0,1. Among them, 271832 of these transformations have non-empty relaxed domains. Verify individually their unary and binary equation representations, codimensions, upper bounds on active pairs, and output copy representations.
There are 24856 cases that satisfy the assumption of corank one for the source rank, among which the number of cases for the whole cube, linear equations with one variable, and linear equations with two variables is 1032, 17920, and 5904 respectively.
For every transformation the actual safe set coincides pointwise with the solution set. The test checks the constant or signed-copy representation at each output coordinate. It enumerates no automata and supplies no new extremal upper bound.

<a id="problem4-matching-common-activity-budget"></a>
## Common activity coordinate bounds for arbitrary remainders

The above tree and the proof based on the single cycle also establish constraints on non-extreme parameters. Under the assumptions of fixed matching and common input, for a synchronizing automaton, given n−m≥2, R≥1, and all word images of length ≤R for some T_y, they all match safely. Without the assumption of full rank for G, (MGF) still defines a descending affine set K_d described by unary and binary equations.
Synchronization rules out non-empty platforms; K_R is non-empty, therefore

$$
 R-d\le\dim K_d\le m-d\quad(0\le d\le R),
 \qquad\operatorname{codim}K_1\le m-R+1.\tag{MAB}
$$

Let k=codim K₁. Select k linearly independent linear or quadratic equations from all the safe equations involving letters as the basis. These equations involve at most 2k input coordinates, which are denoted as I. The remaining safe equations are linear combinations of these and cannot involve any coordinates other than I. In the decomposition of trees or cycles into components, each active variable appears in some non-trivial safe equation; therefore**When all letters are combined, at most 2k active input matching pairs can be obtained.** Rather than each letter having its own 2k exceptions.
For each external matching pair I, under any given letter, they either merge or join to form the same output matching pair.
The two different auxiliary outputs correspond to two single-point sets, so this second possibility does not apply.

For example, in the case of m=5 and h=11, the seventeen-step candidate set includes R=5; therefore, the number of common activity pairs is at most two. For the sixteen-step candidate set, R=4 is included, so the number of common activity pairs is at most four. This conclusion applies to all original letters, but it does not guarantee that their combinations will still have the same activity set. Nor does it provide separate upper bounds for the sixteen-step or fifteen-step cases.

## Verification sources

- [matching_guard_control.cpp](../scripts/problem4/matching_guard_control.cpp)
