---
id: L-COMMON-NEIGHBOURS
status: proved
statement: "Let a family D of s-sets with proper union U and intersection I contain Sw through k=|U|−s≥1, g=s−|I|≥2. Under strong connectivity and c(S)≥h+k+2, h≥1, each direct exit target has ≤min(k,g−1) P_h-neighbours in I."
requires: [L-SATURATED-UNION]
---

# Common neighbours of a saturated reachable union without a transversal partition

[Route](main-transversals.md) · Uses [L-SATURATED-UNION](lem-saturated-union.md)

<a id="problem4-saturated-exit-common-neighbors"></a>

**General Parameter Analytic Proof** Suppose that for a strongly connected automaton, the union of the families of sets D of equal size is a true subset U, their intersection is I, and the size of each row is s; let k=|U|−s≥1 and g=s−|I|≥2 be defined as
All images of a certain S∈D of length ≤k belong to D. Take h≥1 and c(S)≥h+k+2. Then the exit z∈U uniquely determined by (SRU) satisfies the following condition: for each transition zf=v∉U of the original letter,

$$
 \boxed{|N_{P_h}(v)\cap I|\le\min\{k,g-1\}.}       \tag{SEN}
$$

Synchronization is not an additional premise for this local argument; the actual short-pair layer and the given compression distance are simply used here.
The conclusion does not impose any restrictions on the number of letters, external states, or common states, nor does it require that D be the largest independent set family.

**Proof.** (SRU) gives a reachable set of depth k−1 that is precisely equal to U\{z}. Take a word w of length k such that T=Sw contains z; T contains I, therefore z∉I; it has g points outside of I.
Tf contains the edge v but does not contain the edge P_h; otherwise, compress S in step k+1+h. Thus, for each y∈N_(P_h)(v)∩I, the fibre C_y=f⁻¹(y)∩U does not intersect with T, and therefore does not intersect with I either.
The actual image R of each length ≤k−1 satisfies Rf∈D; therefore, R must encounter C_y exactly once.
These C_y sets are non-empty, pairwise disjoint, and contained within U\T; therefore, their number must be at most k.

If there are at least g common adjacent points, then select g such fibre pairs. For each R, there are only g points outside of I; in order to encounter all these fibre pairs one by one, (R\I)∩(T\I)=∅ must be sufficient. However, the union of these R sets results in U\{z}, which contains g−1≥1 points of T\(I∪{z}), leading to a contradiction. Therefore, the maximum number of common adjacent points is g−1, thus proving (SEN). When considering g=1, the last set in this sequence becomes empty, and it is not appropriate to arbitrarily assume an upper bound of zero in this case.

**It can be used for fibre inspection at any arbitrary external point number.** More precisely, for some z, v, and T∈D containing z, it must be possible to find |N_(P_h)(v)∩I| non-empty P_h clusters C_y in U\(T∪I) that are pairwise disjoint. Such row families in D that avoid z and encounter each of these clusters exactly once should be able to cover U\{z} starting from any one row according to the point-by-point addition rule of (SRU). The actual fibre corresponds to the P₁ clusters, and the aforementioned row families include all the actual images at depth ≤k−1; therefore, this is indeed a necessary condition.
It is allowed for v to traverse all external points; as long as a pair z, v passes the verification, it should be retained. It is not required that each external point directly receives the transition from U. `saturated_exit_possible` currently implements this version with an arbitrary number of external points; the old behavior for single external points remains unchanged. Before use, it is necessary to ensure that the safety depth is at least k; saturation checking should not be invoked just because one or two points are missing from the family.

**The equational relationship in graph theory can be combined with dynamic constraints.** (INR) implies the following local equality property: If d>0 holds and there exists no isolated vertex in the independent set J that satisfies |J|=(d+1)|N(J)|, then each point in N(J) has exactly d+1 neighbors in J, and these neighborhoods are pairwise disjoint. The proof follows from (INR): If there does not exist a matching that saturates N(J), deleting Hall would cause the equality to strictly violate (INR), which is impossible. Therefore, by taking the largest independent set containing J, we obtain the nearly largest exchange set Y_x that covers N(J), and it satisfies
|N_J(Y_x)|≤|Y_x|+d. If there exists an Y_x with a size of at least two, select it first and then use it to cover the remaining points.
The required number of sets is at most |N(J)|−1; the same submodular induction procedure can be applied to obtain the result.
|J|≤|N(J)|+d(|N(J)|−1), which contradicts the equality holds. Therefore, each Y_x is a single point; when summed together, this results in
Each neighborhood has exactly d+1 points and they are pairwise disjoint. This self-contained equality argument makes no claim of priority.

Therefore, if all the rows in D are independent within G=P_h, and each vertex in G belongs to an independent set of size at least α(G)−d, then for a=|Q\U| and p=|I∩V(G)|, within the ranges of 2≤g≤d+1 and d>0,

$$
 \boxed{p\le a(d+1)-1.}                           \tag{SEN2}
$$

Let (INR) determine p≤a(d+1). If the equality holds, then all a external points are adjacent to exactly d+1 non-isolated common points, forming the aforementioned private neighborhoods. Strong connectedness ensures that there exists at least one target for the first exit, but its d+1≥g common neighbors violate condition (SEN). This excludes entire classes of graphs with this particular equality structure, rather than just graphs with a fixed number of states in such a structure.

**Complete shape reduction with a codimension five, which is the highest level of naming support available.** For the fifteen-step candidates, h=9 and D are selected as the largest family of P₁₁. When the total number of names reaches eleven, B=U\I is recorded. Given a≤2,
|B|≤2(5−a), p≤2a, and 11=a+|B|+p, and can only be
(a,|B|,p)=(1,8,2), (2,5,4), (2,6,3). Intermediate cases include k=3 and g=2; all images of length ≤3 fall within D; (SEN2) excludes p=4. Therefore, these are the candidates for the eleven naming points.
**All of them have partial changes in semi-density matching.** Only (1,8,2) and (2,6,3) remain.
This includes cases with fewer than eleven early core vertices where omitted isolates bring the number of named points up to eleven.

In (2,6,3), (PED) can be further applied: the two external points can be labeled as v₁ and v₂, with one and two common neighbors respectively, and these three common neighbors are all distinct; the shortest distances from the exit z to these points are exactly one and two. All outward transitions from U can only lead to v₁, and there exists some original letter that can send v₁ to v₂. The reason is that there are three common neighbors, and the sum of the distances from (PED) to these neighbors is exactly three; therefore, all inequalities must equality hold. For (1,8,2), the safety depth is only three, while for k=4, the same argument based on a saturated and unique exit cannot be used.

For (2,6,3), stronger common exit constraints can be applied before each original transformation is combined into a signature.
Select a perfect match from the later-layer variation graph; the three matching edges and all single-point blocks sharing common points form a complete row family. For all possible z branches, check each original transformation individually to determine the eight complete cross-section choices. Their relaxed domains must either be the entire cube or exactly the half-cube that avoids the particular z. This directly follows from the theorem on truly supported row families in the next section; all letters must use the same z, and signature pools corresponding to different z values cannot be mixed. The auxiliary output is still retained in a step-by-step representation, listing only the eight inputs for the same original transformation, without any freely composite anonymous outputs. `--matching-branch` only checks the a=2 and |B|=6 branches.
For other shapes, further investigation is required.


**Finite computation and control.** Among the complete 3248981 static domains, only the saturated branches of a=2 are subject to the aforementioned necessary checks to rule out such possibilities.**37176 ones** wherein**18197 ones** It has already been directly excluded by the neighbor condition of (SEN); the remainder**3211805 ones** This does not yet rule it out.
In all 3595 domains where the early-layer kernel is at position 11, 864 elements are excluded respectively (of which 817 elements are excluded due to the neighborhood condition), leaving 2731 elements remaining. The classification of the entire domain also verifies the shape reduction of the aforementioned eleven named points. This result is not obtained through dynamic processing of the remaining domains, nor does it alter [14,15].

Independently control the traversal of all 66281 binary alphabets in two to four states, among which 21263 are strongly connected;
For 113382 saturated reachable instances, the unique exit was verified; for 5136 qualified short-pair layer instances, the generalized fibre test was performed; for 4848 intersection instances, the old neighborhood bound was checked. Additionally, 101 saturated short-pair layers of n≤11 were constructed in two separate cases, along with 75 instances with multiple external points and 30 actual exits that satisfied the equality holds for (SEN); all cases passed. The classification of (INR) local equality holds was further verified using all 33867 graphs with at most six vertices. Among them, 2000 non-empty independent sets satisfied the local equality holds, and all conclusions regarding private neighborhoods were confirmed to be correct.
For the remaining larger constructions, only reachable unions need to be calculated; there is no need to use the 64 bitmap mask to check short-pair graphs other than those with eleven elements. The general proof principles are given in the analytic proof above.
