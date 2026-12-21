---
id: L-DOUBLE-ENTRY
status: proved
statement: "Under the K₅−ab hypotheses h≥7, with B,X_a and X_u,X_v for distinct other core vertices independent through h+1, delay ≥h+5 for any (|J|+1)-set forces Jf⊆J∪{a,b} for every letter."
requires: [T-ISOLATE-DELETION, L-ROW-SEPARATION]
---

# Entry into the two-point core with both endpoints retained

[Route](main-short-pairs.md) · Uses [T-ISOLATE-DELETION](thm-isolate-deletion.md), [L-ROW-SEPARATION](lem-row-separation.md)

<a id="problem4-doubleton-double-entry"></a>

**Necessary and sufficient condition for the unification of the remaining two row families in terms of analytic proof.** Let it be assumed that the strongly connected synchronizing automaton satisfies G=P_h=(K₅−ab)⊔J, h≥7, z∈J, I=J\{z}, U={u,v,r}, and s=|J|+1. Further, assume that the four rows B=I∪{a,b}, X_a, X_u, and X_v are all independent within P_(h+1).
It is not required that they form a complete safe family here; therefore, the situation in the fifth row where X_r is present is also included.
If a set s of S satisfies c(S)≥h+5, then for each original letter f, it holds that

$$
                         \boxed{Jf\subseteq M=J\cup\{a,b\}.}
                                                               \tag{DTR-core-entry}
$$

This condition is weaker than the original necessary condition for a single entrance: it allows two different inputs of J to enter a and b simultaneously.
In the next section, this type of entrance will be processed directly using the actual prefix folding method, without excluding it first.
The original conclusion in (DTR-single-entry) is retained in the following section as a corollary establishing an upper bound, but it is not used as a premise for the proof.

**Proof: First, complete the safe family.** Unique maximum: In graph G, the independent set M satisfies c(M)=h+1.
The security properties of B and X_a precisely constrain P_(h+1)[M] to lie on the side of zb.
When classified by independent s sets, the complete safe family F consists only of two cases: {B,X_a,X_u,X_v} or in addition X_r; no additional assumptions are made regarding its completeness.
Assume for contradiction that (RD1) reduces the corank of each original letter by at most two, and also that R₃⊆F, |R₂|≥3, and |R₁|≥2 satisfy certain conditions.

The four display rows are W=Q\{r} in common, and their intersection is I.
If If contains w∈U, then |C_G(If)|≤|J|+1=n−4; however, (IC-cap) requires at least
|W|−2=n−3 available outputs, which is contradictory.
Assume that Jf still enters w∈U, and in this case, only zf=w, Jf=J−q+w, and q∈J are possible;
The images of the three rows represented by X are all equal to X_w, therefore {a,u,v}f={q}.
If there exists another X_r safe case, then it would result in a four-point kernel with a corank of at least three, which is contradictory.

Only four row families remain. Write T={a,u,v} and O={b,r}. The image of J∪T has lost two points; (IC-eq) ensures that bf and rf are distinct core points and avoid w.
R₁ contains at least one row X, and its image f still lies within F; therefore, w∈{u,v}⊆T holds.
(RSP-entry) Take g=f, and use the original word ff to prohibit Of from entering T; therefore, f should replace O.
At this point, Bf=X_(bf)∉F, the actual prefix forces B∉R₂ to do so, thereby

$$
             R_2=\{X_a,X_u,X_v\},\qquad X_w=Sf\in R_1.
                                                            \tag{DTR-U-return}
$$

Now, consider any original letter g one by one. If Jg=J, then actually X_w∈R₁ imposes wg∈T on (RSP-ordinary), and fgf forces Og⊆O.
Otherwise, Sg∈R₁⊆R₂ will force Jg=J−p+e, p∈J, and e∈T.
By (RSP-entry) and one-step protection of nonedges between J and O, Og⊆O∪{p}.
If e∈{u,v}, then all three T points are mapped to p; since corank two has been prohibited, O is no longer allowed to enter p.

If e=a, then for the three actual X rows under g, there are only two possible targets: X_a or B.
Using the single-objectivity entrance inference rule for C=R₂, it can be concluded that X_a∈R₁ and X_ag=X_a hold; therefore, ag=p also holds.
In practice, X_w∈R₁ is given to wg=p. Since G is not an edge and ab prohibits bg=p, then bg∈O holds.
If rg=p, the three points {a,w,r} already occupy a corank of two; therefore, t∈T\{a,w} can only correspond to b, and bg must be different from tg=b. Thus, bg=r ... If we take j₁∈J so that j₁g=a, then j₁gg=bgg=p, and the word over the original alphabet gg results in a non-edge j₁b after the two-step combination of G, which leads to a contradiction.
Therefore, each original letter remains in O. Since (SUP) violates the property of strongly connectedness, and U at the entrance cannot be considered, it follows that (DTR-core-entry) satisfies the requirement.
After achieving a corank of two, at most three steps of protection were required, and no point pairs from the initial or final layer were used to adjust the budget.

**The original joint layer budget is merely provided for informational purposes.** Let μ(f) denote the logarithm of the number of point pairs that can be immediately merged in f, and let T(f) denote the different G target edges that have non-edge pre-images in G.
By directly using the μ+F bound in the existing proof of [actual short-term combined budget](lem-joint-entry.md#problem4-joint-short-word-entry), and taking the word length of the word over the original alphabet and |E(G)|=9, we obtain

$$
 |P_1|\le10-h\le3,\qquad
 \mu(f)+|T(f)|\le |P_1|+|P_h\setminus P_{h-1}|
                \le11-h\le4.                         \tag{DTR-budget}
$$

The original triangular kernel and the last-layer binary star together consist of five elements, which exceeds this bound. This represents another way to exclude the U entrance.
However, (DTR-core-entry), (DTR-one), the folding in the following section, and the upper bound for the integral kernel no longer depend on it.

**Actual reset support control.** On the same 35,294,830 labeled maps, `check_doubleton_anchors.cpp` also tests the domain without prefiltering U-entrances. One-step protection of G-nonedges, row safety and corank at most two leave 7,470 maps and 324 U-entrances (none for the five-row family). The 972 strict prefix candidates yield 1,512 U-entrance witnesses, 1,368 excluded by ff. Of the remaining 41,836 cross-letter comparisons, 12,328 preserve {b,r}.
12956, 16432, and 120 were each merged with one original non-edge G by fgf, gf, and gg respectively.
The budgets for the first and last layers were not utilized. Although there are three explicit single-step safe letters that do provide the actual prefix for row 2/3/4, the combination of gg and zb is not actually an edge. Therefore, to ensure the correct exit from the isolated vertex, it is not sufficient to rely solely on the single-step prefix.
It is not claimed that these controls actually achieve the specified P_h; the number of any isolated vertices is handled by the above letter-by-letter proof.

**Retained independent control.**`check_doubleton_remainder.cpp` It is still necessary to verify the original matching kernel and the local conditions for the binary stars in the last layer: 80 out of the dual-entrances satisfy the old derivation conditions; 258 out of the mappings that meet the specified kernel and the conditions of the last layer remain unchanged; r the three types of movement r with reverse control are excluded. These old controls no longer form the basis for proving the lower bound of the next section’s anchor points or the overall kernel; nor are they considered as actual P₇ automata in the context of local mappings.

## Verification sources

- [check_doubleton_anchors.cpp](../scripts/problem4/check_doubleton_anchors.cpp)
- [check_doubleton_remainder.cpp](../scripts/problem4/check_doubleton_remainder.cpp)
