---
id: L-DOUBLE-ANCHORS
status: proved
statement: "For strongly connected synchronizing P_h=(K₅−ab)⊔J with h≥2, |J|≥2, if the full next-layer family consists of B,X_a and two or three other X_u with u≠a,b, and Jf⊆J∪{a,b} for every letter, then c(S)≤h+4 for |S|=|J|+1."
requires: [T-ISOLATE-DELETION, L-PREFIX-TARGET, L-ROW-SEPARATION]
---

# Two actual second-layer anchors and compatibility across letters

[Route](main-short-pairs.md) · Uses [T-ISOLATE-DELETION](thm-isolate-deletion.md), [L-PREFIX-TARGET](lem-prefix-target.md), [L-ROW-SEPARATION](lem-row-separation.md)

<a id="problem4-doubleton-actual-anchors"></a>

**Paper-based closure lemma.** Let a strongly connected synchronous automaton satisfy conditions G=P_h=(K₅−ab)⊔J, h≥2, |J|≥2, z∈J, and s=|J|+1. Denote I=J\{z}, M=J∪{a,b}, B=Y_z=M\{z}, and X_x=J∪{x} as such. Let the set of complete independent s subsets of P_(h+1) be denoted as

$$
 \mathcal F=\{B,X_a\}\cup\{X_t:t\in T\},\qquad
 T\subseteq U=V(G\J)\setminus\{a,b\},\quad 2\le|T|\le3.
                                                               \tag{DTA-family}
$$

Assume further that each original letter only satisfies the weaker condition (DTR-core-entry), that is, Jf⊆M.
It is allowed for two isolated vertices to enter a and b simultaneously. In this case, for each set s contained in S,

$$
 \boxed{c(S)\le h+4.}                                  \tag{DTA-bound}
$$

When h≥7 holds, under the assumption that c(S)≥h+5 is false, this weaker assumption about the entrance has already been derived from four safe rows in the previous section. Therefore, both cases of (DTA-family) have an upper bound h+4 that does not require any additional assumptions about the entrance.

**Pin B and X_a onto the actual second layer at the same time.** Assume c(S)≥h+5, and let R_i represent the cumulative actual image family of length ≤i. Before compression, the strictly increasing sequences |R₁|≥2, |R₂|≥3 are obtained, and it can be verified that R₃⊆F, R₁f⊆R₂, R₂f⊆R₃ hold true for all original letters.

First, consider the case where the J image of a certain letter f simultaneously contains a and b. R₂ must contain at least one row of X; its f image must include a and b, and in F, it can only be B, hence Jf⊆B. When S is in the X row, Sf=B is involved; moreover, B∈R₁ is already present in S=B.
M is independent within G, and f is a surjection on M. If=Jf\{zf} still contains at least one of a and b; the safety property of Bf forces af and bf to be the two isolated vertices in M that are not used by Jf. Therefore, Mf=M.
Bf=M\{zf}∈R₂, and zf∈Jf⊆B results in zf≠z; when the row containing M of F is deleted, only B and X_a remain, thus giving rise to Bf=X_a∈R₂. As a result, the dual entrance now provides two actual anchor points.
The original argument based on the single-entry anchor point is only necessary when there are no dual entrances; in this case, the non-trivial J image should be written as follows
Jf=J-q+e, q∈J, e∈{a,b}.

If B∉R₂, then take C=F\{B}, resulting in R₂⊆C. Strong connectivity determines the letter for a certain shift J.
The entrance of b makes (Cf)∩C empty; the entrance of a results in (Cf)∩C⊆{X_a}.
It can be inferred from the single-object entrance that the latter forces X_a∈R₁, and all a entrances maintain X_a.
Maintain letter g of J, and also include X_ag∈{X_a,X_b}; in reality, X_a∈R₁ and X_b∉F force the occurrence of X_ag=X_a.
As a result, all letters remain in X_a, which violates the principle of synchronization and leads to B∈R₂.

If X_a∉R₂, then B in R₂ is an isolated row, and the remaining rows form the group Johnson.
The connected propagation results in a stronger B∈R₁; in R₁, there is at least one X_t (or t∈T ).
For any entrance f, the corresponding X_t image can only be X_e or Y_q. Since the former is not in R₂, we have q=z.
If zf≠e, then If still contains e. Independence of Bf and avoidance of Jf by the images of a,b force {af,bf}={z,ē}, hence Mf=M and Bf=M\{zf}. Since B∈R₁ implies Bf∈R₂ and the only deletion row of M in R₂ is B, we get zf=z∉Jf, a contradiction.
Therefore, zf=e, If=I. For the letters g, Bg=Y_(zg)∈R₂ that maintain J, they also force zg=z, Ig=I.
The non-empty proper subset I is closed under all letter permutations, which violates the property of strongly connectedness.
Up to this point

$$
                 B,X_a\in R_2.                       \tag{DTA-anchors}
$$

**Leaf neighbors are unified at the entrance b according to whether they enter or not.** The difference between B and X_a lies in the fact that G is not an edge zb; therefore, any letter will cause these two lines to be directed to different adjacent rows in Johnson. In F, B has only X_a as its neighbor.
For the letter g that only enters a, if Jg=J-q+a is written, then X_ag∈F can only be X_a or Y_q.
If the latter occurs, then q=z and X_ag=B must be present; the leaf adjacency imposes Bg=X_a, and consequently Mg=M and zg=b as well. However, b∉Jg leads to a contradiction.
Therefore, every letter that only enters a remains in X_a, and the same holds for letters that remain in J.
The remaining letters are precisely those in the image of J that contain b, including those that simultaneously belong to a and b.
For any such f and X_af that contain b, in F, it can only be B; the leaf neighbors are then assigned to Bf=X_a and Mf=M, and bf=z and zf=b are obtained by reading from the deletion holes. In R₂, the f images of each row X also contain b and can only be B.
Synchronization requires that there must be at least one such letter; otherwise, all letters would remain fixed at X_a.
Therefore, when S=B occurs, B is already present in R₁; when S corresponds to row X, Sf=B is also assigned to B∈R₁.
At the same time, for each X_t∈R₂, t∈T, tf=af, and so on

$$
 B\in R_1,\qquad at\in P_1\quad(X_t\in R_2,\ t\in T).
                                                               \tag{DTA-kernel}
$$

**Two-target folding results in direct closure.** Selected f: Swap B and X_a on R₂, and move all the remaining rows to B.
Their union M is independent within P_h, and h≥2 … By applying the common folding inference to A=X_a and d=2, it can be immediately concluded that: for any fixed original letter X_a, the corresponding fixed letter B is also determined. Since each J image containing the letter b also involves the swapping of these two rows, {B,X_a} remains unchanged among all letters. This contradicts the synchronization property implied by (SUP), thus proving the correctness of (DTA-bound).
The key exclusion remains that |gf|=2≤h corresponding to Bgf=X_agf in practice is determined solely by comparing fibres at the row level, without the need to classify each element individually to determine how the maximum set can be obtained. (DTA-kernel) is retained as a secondary conclusion regarding the entrance.

**The necessary condition for the old single entrance is now a consequence of the reasoning.** The original assumption (DTR-single-entry) is that h≥7, as well as the above four conditions B, X_a, X_u, and X_v, are all P_(h+1) safe, and furthermore c(S)≥h+5; the conclusion is

$$
 Jf=J\quad\hbox{ or }\quad Jf=(J\setminus\{q\})\cup\{e\},
 \qquad q\in J,\ e\in\{a,b\}.                         \tag{DTR-single-entry}
$$

When |J|=1 holds, this conclusion immediately follows from (DTR-core-entry). When |J|≥2 is true, as already discussed in the previous section, from the original four conditions
The safe row assumption implies that the configuration takes the form of a four-row or five-row shape with (DTA-family). Since (DTR-core-entry), together with the just-proven (DTA-bound), rules out c(S)≥h+5, the original necessary condition still holds.
The dependency order is such that weak entrance → is actually an anchor point, while folding → and upper bound → are old necessary conditions; however, the old conclusion is not reinserted into the premises.
The arguments regarding the matching kernel with two entrances, the last-layer binary star structure, and the fixed point r were all removed from the main proof.

**Related checks.** [check_doubleton_anchors.cpp](../scripts/problem4/check_doubleton_anchors.cpp)
