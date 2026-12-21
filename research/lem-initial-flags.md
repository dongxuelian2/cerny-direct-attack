---
id: L-INITIAL-FLAGS
status: proved
statement: "In the contracted m=4, q=13, ac≥12 model with two distinct external first entrances B,C, initial external row ranks are 11,10,9. The second layer has exactly three external one-count sets B,C,D with D⊈B∪C."
requires: [T-SLACK-COLLAPSE, L-SPARSE-ENTRANCES]
---

# Splitting in the first layer with one unit of slack

[Route](main-entrances.md) · Uses [T-SLACK-COLLAPSE](thm-slack-collapse.md), [L-SPARSE-ENTRANCES](lem-sparse-entrances.md)

<a id="problem4-slack-one-initial-flags"></a>

**Analytic proof based on necessary conditions, combined with finite exhaustive search and exclusion; it does not represent the new upper bound for extreme values of all parameters.** Continuing with m=4, q=13, L=12, consider the case where all letters have two different external protected entrances B,C.
This includes the entire J=2 category as well as a part of the J=1 category; the J=1 category, which has only one entrance, is not within the scope of this section, and therefore the possible delay in the increase of its additional dimensions still needs to be addressed.

Let the size of the protected set after contraction be denoted as r'∈{1,2}. Two different entrances result in dim H1=r'+2; from (PSC6), we obtain dim H_i=r'+i+1 and 1≤i≤11.
It is possible to select the actual pre-image after two steps D and the actual pre-image after three steps E, so that H2 and H3 add hD and hE respectively on the basis of the previous layer.
They cannot contain protected states: if a preimage of order one less contains a protected state and another point, reaching the other point in four steps would contradict the property of order one; moreover, a single protected state does not provide any new direction for further exploration.
Therefore, B,C,D,E are all subsets of U, and they correspond respectively to the clusters P1, P1, P2, and P3 (in the case of a single point, it should be treated as an isolated vertex as follows).

After removing the duplicate protected coordinates, the entire initial domain involves only**a set of nine points located at thirteen external coordinates** has nothing to do with r'=1 or 2. Definition

$$
\begin{aligned}
\mathcal T_1&=\{T\subset U:|T|=9,\ |T\cap B|=|T\cap C|=1\},\\
\mathcal T_2&=\{T\in\mathcal T_1:|T\cap D|=1\},\\
\mathcal T_3&=\{T\in\mathcal T_2:|T\cap E|=1,\ T\text{ in }P_3\text{ is independent }\}.
\end{aligned}
$$

The row ranks corresponding to its characteristic vectors must be 11, 10, 9 in sequence: the actual safe trajectories V10, V9, V8 provide a lower bound, while an independent counting column gives an equal upper bound.
**The first two families of sets do not require additional independence of P3.** After performing nine or ten image operations, followed by three more operations, the number of layers exceeds the safe range of eleven. Only the third family of sets is subject to this restriction.
Reaching the destination in four steps also requires $\bigcup\mathcal T_3=U$.

A non-isolated support for P3 can contain at most six points. If B,C,D,E contains a single point, it must lie outside of this support.
This point exists in at least the first eight layers, and its four-step reachability to any of its P3 neighboring points is in conflict with this fact.
Each newly added single-point direction can be normalized to become the next isolated vertex; a single point that has already appeared cannot increase the dimensionality of the dual space. This approach provides a complete, finite initial enumeration that does not require the maintenance of any inventory.
Use both |P1|≤4 and |P2|≤5 simultaneously to impose restrictions on the edge sets of the clusters formed by B∪C and those formed by B∪C∪D.

## In the second layer of the dual-export category, there are only three external one-count sets.

Let $\mathcal C_2$ be the set of points on U that intersect exactly with all $T\in\mathcal T_2$.
Since the row rank of $\mathcal T_2$ is ten, all points $9\chi_X-\mathbf1_U$ (including X∈C2 ) lie in three-dimensional space. Fixing a point T0∈T2 with nine coordinates, and applying the same argument as for (PSC5), it can be shown that these points X use at most three different intersection points when plotted on T0. Therefore, there must exist coordinates of some common omitted point T0.
Therefore, χX lies in an affine space at most of two dimensions, namely $|\mathcal C_2|\le4$.
For B,C,D, three different elements have been provided.

If a fourth F exists, the four zero-vectors must form a parallelogram: by selecting two coordinates for which the affine projection is injective, the four points thus obtained will project onto a square with zero vectors on its edges, and the sums of their diagonals will be equal.
Furthermore, since T3 covers all U, no two subsets of C2 can truly be contained within each other; otherwise, their difference sets would be omitted by all T2, and consequently by all T3.

In the case of J=2, B,C are disjoint, and |B|+|C|≤4 ...
In the relationship of parallelogram, $\chi_F=\chi_B+\chi_D-\chi_C$ would force C⊆D, and another similar relationship would force B⊆D; neither is allowed. Therefore, only one of these situations is possible.

$$
\chi_B+\chi_C=\chi_D+\chi_F.
$$

The non-inclusion condition forces D to truncate both B and C simultaneously, hence |B|,|C|≥2.
Therefore, the only possible scenario is that B,C consists of two non-intersecting point sets, D selects one point from each of these sets, and F consists of two complementary and intersecting point sets.
For example, when B={0,1}, C={2,3}, D={0,2} are involved, then F={1,3} follows.
For all the actual first nine layers, at point four, only {0,3} or {1,2} can be chosen; the reach in four steps is as follows:

$$
\{0,3\},\{1,2\}\notin P_7.
$$

Here, F is merely a set of Boolean one-counters in the zeroization space, and it is not necessarily the actual image after the two-step transformation.
It cannot be directly claimed to be a clique of P2. For the other three combinations of dual-output sizes, the set of counts on the outer layer of the second level is exactly B,C,D.

Finally, the case of two intersecting points is also excluded by the property of strongly connectedness. According to (PSC7), the actual preimage bases supporting the first six layers must increase layer by layer; in particular, D must contain new states that are not included in B∪C.
Furthermore, the intersection of two points D is completely contained within B∪C, which is contradictory.
It can also be directly observed that: if the count set in the second layer is B,C,D,F, and all these elements are contained within B∪C, then all pre-images of each letter pair A', B, C are included in A'∪B∪C. Therefore, their non-empty complements cannot belong to this proper subset, which violates the property of strongly connectedness. Hence, the entire J=2 category satisfies this condition.

$$
\boxed{\mathcal C_2=\{B,C,D\},\qquad D\not\subseteq B\cup C.}\tag{S1.1}
$$

The same support growth lemma also indicates that E⊄B∪C∪D must be included, and that for each new direction starting from the sixth layer onward, new states must be introduced.
