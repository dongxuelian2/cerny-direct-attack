---
id: L-INTERLACING
status: proved
statement: "For k≥4 the residual maximal-exit reflection branch forces e_{k+1+j}>max(e_j,e_{j+1}) for 0≤j<k and is impossible."
requires: [L-REFLECTION-DOMAIN]
---

# Interlacing merge distances in the reflected case for k ≥ 4

[Route](main-odd-cycles.md) · Uses [L-REFLECTION-DOMAIN](lem-reflection-domain.md)

<a id="problem4-odd-cycle-reflection-interlacing"></a>

**Analytic proof.** In fact, the aforementioned remaining reflection branches are not feasible. All the common alphabet constraints would force each peripheral edge to satisfy certain conditions.

$$
 \boxed{e_{k+1+j}>\max(e_j,e_{j+1})
 \qquad(0\le j\le k-1).}\tag{OC-R3}
$$

Therefore, the distance h of any internal forced distance edge is in contradiction with the distance ≤h of some peripheral edge.
The derivations in this section hold for any k≥4, any number of isolated vertices, and any finite alphabet, without the need to enumerate the cycle lengths.

**Two row formulas for singular letters.** Given the kernels {E_0,E_1}⊆K⊆{E_0, … ,E_(k−1)} of each singular letter, denote them as c=|K|.
After contracting these kernel edges on I={M_0, … ,M_k}, connect R at the right end; the output interval is {M_a, … ,M_b}⊆I, where b−a=k−c+1. Thus, the row action of a letter serves one of the following purposes:

$$
 \begin{array}{ll}
 u(i)=a+i-C_i,\quad f(R)=M_b, &\text{ increasing case },\\ u(i)=b-i+C_i,\quad f(R)=M_a, &\text{ decreasing case },
 \end{array}
 \qquad
 C_i=|K\cap\{E_0,\ldots,E_{i-1}\}|.\tag{OC-R4}
$$

Since all relevant edges only use non-constant columns, the following formula also covers the actual letters that are exchanged with isolated vertices.
Denote the peripheral edges as H_j=E_(k+1+j)={2j,2j+1} and 0≤j≤k−1.
If H_j touches a two-point kernel block, then its image is not a kernel edge, or one of the non-cycle edge inputs of this kernel edge has an image that is not an edge; in this case, the distance to the latter target is h. Therefore, such an arrow cannot be the first step in the shortest merging process with length ≤h.

When the first step of both 1≤j≤k−2 and H_j indeed results in the shortest merging reduction, neither E_j nor E_(j+1) is contracted. According to the corresponding formulas in the same column, their image is another peripheral edge H_z; z=u(j) is used for incrementation and z=u(j)−2 for decrementation. Since the three adjacent rows M_j, M_(j+1), and M_(j+2) are all mapped to three adjacent rows within I, it is necessary that 0≤z≤k−2 exists.
At the same time, the images of the two internal edges E_j and E_(j+1) are precisely E_z and E_(z+1), and the order of these images may be reversed.

The last peripheral edge H_(k−1)={2k−2,2k−1} needs to be treated separately, because 2k−1 is a core point that only appears in R. If its supply decreases, then E_(k−1) will not contract.
When increasing, H_(k−1) is mapped to H_(b−2), and E_(k−1) is mapped to E_(b−2).
When decreasing, H_(k−1) is mapped to H_a, and E_(k−1) is mapped to E_(a+1).
These expressions are derived from the unique outputs of the single-point sequences “appearing only in R ” and “appearing in all except the last two projection rows”. Since E_(k−1) has not been contracted, the output interval contains at least three rows; therefore, the target parameters also lie within the range 0, … ,k−2. The distance associated with the other internal neighbor E_k is already equal to two.

**Induce by the merging distances on the periphery.** The basic edge H_0 satisfies e(H_0)=2 and e_0=e_1=1; therefore, (OC-R3) holds for j=0. For any j≥1, take one of the shortest merging words of H_j and classify them according to their first letter. The target merging distance is reduced by exactly one, so the inductive conclusion obtained for outer edges with smaller distances can be applied.

- If the first letter is the reflection ρ, then H_j is mapped to H_(k−j), and the internal neighbors E_j and E_(j+1) are mapped to E_(k+1−j) and E_(k−j), respectively. The inductive conclusion, together with these two one-step distance inequalities, thus follows.
  e(H_j)>max(e_j,e_(j+1)).
- If the first letter is singular and j≤k−2, the above formula maps both the outer edge and its two internal adjacent edges together into H_z as well as E_z and E_(z+1). Similarly,
  e(H_j)=1+e(H_z)>1+max(e_z,e_(z+1))≥max(e_j,e_(j+1)).
- If the first letter is singular and j=k−1, its target is H_z, while E_(k−1) is mapped to E_z or E_(z+1). The inductive conclusion implies that e(H_(k−1)) is strictly greater than e_(k−1).
  None of the peripheral edges are one-step kernel edges; therefore, e(H_z)≥2 holds, and consequently e(H_(k−1))≥3>e_k=2 also holds. This establishes the desired maximum value inequality.

The identity letter cannot provide the shortest descent path; other permutations or immediately adjacent peripheral edges have been excluded by the common structure. Thus, by inductively covering all peripheral edges, it can be proved that (OC-R3) holds.

The synchronizing alphabet must contain at least one singular letter that has a forced output edge E_p, 2≤p≤k−1, satisfying e_p=h. Taking j=p (including the case where j=k−1 is an endpoint), (OC-R3) determines e(H_p)>h, which contradicts the fact that P_h should include all the edges of the outer cycle.
Therefore, the reflection branch is empty.
