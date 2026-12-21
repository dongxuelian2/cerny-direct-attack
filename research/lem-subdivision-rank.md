---
id: L-SUBDIVISION-RANK
status: proved
statement: "In an all-odd K₄ subdivision on N vertices with edge lengths 2ℓ_ij+1, maximum rows avoiding x have rank ≤N−1−∑_{w≠β(x)}ℓ_{β(x)w}, assigning even internal positions to the starting branch and odd ones to the ending branch."
requires: []
---

# Missing outputs in fully odd subdivisions of K₄

[Route](main-cover.md)

<a id="problem4-odd-subdivision-missing-output"></a>

**Lemma of Paper Diagram.** Let H be a completely odd subdivision of K4, with the four branch points being 0, 1, 2, and 3. The edge ij is replaced by a path of length 2l_ij+1. Let L=∑l_ij, N=2L+4, and L_v=∑_(w≠v)l_vw be defined as such. The independent set of H has size L+1. Assign each vertex x to a branch point β(x) as follows: a branch point is assigned to itself; for the path from i to j, the internal points at odd positions are assigned to j, while those at even positions are assigned to i. Each branch point v has exactly 1+L_v assigned vertices.

For all the maximum independent sets that avoid x, their characteristic row ranks satisfy

$$
 \boxed{\operatorname{rank}\{\chi_I:I\in\mathcal I_{\max}(H),\ x\notin I\}
       \le N-1-L_{\beta(x)}.}\tag{K4D}
$$

**Proof.** First, decompose the independent set according to the selected set of branch points B. If both ends of a subdivided path are selected, at most l_ij−1 points can be chosen within that path; otherwise, at most l_ij points can be selected. Thus, the total number of selected points is at most L+|B|−binom(|B|,2)≤L+1, and the equality holds in either case |B|=1 or 2, ensuring that each path respects its respective upper limit. Selecting any branch point always guarantees that L+1 points can be chosen. For edges that have not been subdivided, it is not allowed to select both ends of such an edge at the same time; this does not affect the validity of the above argument.

If x=v is a branching point, on each path that ends at v, the internal points can be paired into l_vw adjacent pairs in sequence. For any maximum independent set that avoids v, exactly one pair is selected from each such pair: when neither end is selected, this is a necessary condition for an even-length path to achieve the independence number; when one end is selected, the other end is chosen alternately in a unique manner, and this condition is still satisfied. In total, there are L_v disjoint tight pairs.

If x is the 2p−1 -th internal point on the path from i to v, then the fact that x is not selected forces v∈B⇒i∈B to choose only v and not i; in this case, the unique maximum internal choice along the path will include x.
Therefore, the two ends of other v associated paths will not be selected simultaneously, and there will still be l_vw short-pair graphs.
On the special path that contains x, use the following l_iv pairs that do not intersect with each other: the inner point pairs on the left side of x, namely ( ’s 1, 2), …, ( and 2p−3, 2p−2); and the point pairs on the right side, namely ( ’s 2p, 2p+1), …, ( and 2l_iv, v). For each pair B and i, v, the choices (0,0), (1,0), (1,1) are all taken one by one.
By swapping the two ends in the case of even-indexed positions, L_v mutually disjoint short-pair graphs are obtained, all of which avoid x.

Therefore, these rows satisfy the condition that the x coordinate is zero, and the sum of the coordinates of each pair of adjacent rows equals the total coordinate sum divided by L+1. The subsequent L_v equations are homogeneous linear equations. Together with x=0, there are L_v+1 independent equations in total: adjacent rows do not intersect, and there is still another uncovered branch point. By examining the coefficients of this point and then those of each pair of adjacent rows, it can be concluded that the coefficients of any zero-linear combination must all be zero.
Therefore, the row rank is at most N−L_v−1, which proves (K4D).

**Consequences for the unexplored branches of the automaton.** Let m≥9 satisfy the near-extremum assumption from the previous section.
Fix any one of the elements at position 2m−2 in P_h to generate a full set of odd K4 subdivisions H; at this point, L=m−3. Each such odd element results in a rank reduction of one in (SDE2). If it fails to produce the desired output x, the rank of the resulting row will be at least 2m−4=N−2; since the largest rows in the original image are also the largest rows in H, this mechanism ensures that (K4D) is compelled to function as intended.

$$
 \boxed{L_{\beta(x)}\le1.}\tag{K4D2}
$$

The output of isolated vertices must not be omitted. There must exist at least one L_v≤1, which means that the three associated paths at a certain branching point together contain at most two internal vertices. At most two branching points can satisfy L_v≤1; if there are three such branching points, then each original K4 edge would connect to one of them, resulting in L≤3, which contradicts m≥9.
Since each assignment class is disjoint from the others and has a size of 1+L_v,**The total number of omitted outputs for all singular letters is confined to the same set, which contains at most four points.**.

This four-set need not be closed under the letters. The restriction on missing outputs alone gives no contradiction to strong connectivity. Common letter actions and distance supply on these subdivisions and their supergraphs remain to be addressed at this step.
