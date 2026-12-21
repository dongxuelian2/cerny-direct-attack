---
id: T-TRIANGLE-CAPACITY
status: proved
statement: "In the strongly connected synchronizing triangle-hole case h≥7 with isolates and full next-layer family {A₀,C₀,C₁,C₂}, c(S)≤h+4 for all (n−4)-sets."
requires: [D-TRIANGLE-HOLES, L-JOHNSON-COMPONENT, L-PREFIX-TARGET, L-JOHNSON-PREFIX]
---

# Johnson components, fixed entrances and capacity with one deletion row

[Route](main-short-pairs.md) · Uses [D-TRIANGLE-HOLES](def-triangle-holes.md), [L-JOHNSON-COMPONENT](lem-johnson-component.md), [L-PREFIX-TARGET](lem-prefix-target.md), [L-JOHNSON-PREFIX](lem-johnson-prefix.md)

<a id="problem4-triangle-exchange-one-deletion"></a>

**Analytic proof.** For the triangular exchange hole graph, assume that h≥7 and J are non-empty, and the complete independent set s of P_(h+1) has the shape 1. Renumber it as F={A₀,C₀,C₁,C₂}. Then each set S within the family s satisfies

$$
                       \boxed{c(S)\le h+4.}             \tag{TEA-bound}
$$

It is not required that S be reachable, and there is no limit on the number of isolated vertices. Assume contrarily that for c(S)≥h+5≥12 and [rank reduction](lem-iterated-rank.md#problem4-general-rank-descent), the corank of each original letter is at most two.
The cumulative actual images are thus R₃=F, |R₂|=3, |R₁|=2, and so on.
Sf∈R₁, R₁f⊆R₂, R₂f⊆F.

**There can be at most one isolated vertex entrance, and it can only lead to point x.**ℱ supports Q, and their common intersection is J.
Take T=Jf\J, along with (IC-cap) and the corank ≤2, it is necessary to have |C_G(Jf)|≥n−2.
Direct interpretation of the diagram: T If it contains u_t, the capacity is at most |J|+2; T If it contains at least two x points, the capacity is at most |J|+3.
Therefore, when Jf≠J is true, only T={x_t} can be true, and Qf=C_G(Jf)=J∪{x₀,x₁,x₂,u_t} cannot be true.
The images of the core inputs all avoid Jf; therefore

$$
 Jf=(J-q)+x_t,\qquad
 \{yf:y\text{ is a core vertex }\}=\{q,u_t\}\cup\{x_r:r\ne t\}.
                                                               \tag{TEA-targets}
$$

All four targets on the right side must be used; the corank of these letters is exactly two. J, being a non-empty and proper subset, ensures that there is at least one such entrance letter due to its strongly connected nature.

**The component lemma ensures that the first two layers are effectively fixed.** The Johnson graph of F consists of an isolated row C₀ and a triple-connected block {A₀,C₁,C₂}. If R₂ is missing C₀, the latter would already be filled in, leading to a contradiction with (JCP).
R₂ If A₀ is missing, then three rows of C cover Q; however, the image of any three rows at an entrance can only lie within C₀ ( t=0 ) or {A₀,C_t} ( t=1,2 ), and the corank of the entire letter sequence is at most |J|+3=n−3, which also leads to a contradiction.
Therefore, it is written as

R₂={A₀,C₀,C_p}, {p,m}={1,2}. If R₁={A₀,C_p}, then it is also a complete Johnson component of R₂, which is excluded by (JCP). Therefore, C₀∈R₁.

**The entrance first closes within the row.** If we choose either entrance f or t=0, the union of R₂ and W=Q\{u_m} will completely map into C₀; however, adding the output of u_m still results in at most n−3 points, so this option is not feasible.
When t=p or m, the image of R₂ lies within {A₀,C_t}. Their union W contains the point n−1, while |A₀∪C_t|=n−3 and (IC-eq) provide Wf=A₀∪C_t, forcing the only external input u_m to enter the unique available target x₀ outside of this union.
M⊆W and f are injective on M; equivalence then holds for Mf=A₀∪C_t.

If t=m, (R₂f)∩R₂⊆{A₀}, the single-objective entrance inference applies to A₀∈R₁ and also to A₀f=A₀.
However, M⊆A₀∪C₀ and |M|=s+1, due to the separation of fibre in the protected rows, force C₀f≠A₀, that is, C₀f=C_m∉R₂, to be in contradiction with C₀∈R₁. Therefore, t=p.

Currently, Mf=A₀∪C_p holds; therefore, A₀f and C_pf cannot be equal. Otherwise, the word over the original alphabet ff would compress into the independent set M within graph G.
For two such images, only A₀ and C_p can be fixed or exchanged. If exchanged, the image of the row intersecting with J∪{x_p} remains J∪{x_p}, resulting in x_pf=q and x_mf=u_p; however, u_mf=x₀ causes C_mf to contain the edge x₀u_p of G, which is a contradiction.
Therefore, each of the two rows remains fixed. Moreover, since M⊆A₀∪C₀ implies C₀f≠A₀, it follows that

$$
 A_0f=A_0,\quad C_pf=C_p,\quad C_0f=C_p,\quad
                         Mf=A_0\cup C_p.               \tag{TEA-row-return}
$$

**The actual first layer and hybrid words exclude the shift center.** Fix an entrance f and take the letter g from Jg=J.
If A₀g=C_pg, then Mfg=(A₀∪C_p)g is a row of s. The word over the original alphabet fg compresses M, hence the two images are different.
(JMAP) As a result, they become different Johnson adjacent rows within F, and none of them is an isolated row C₀.
Assuming A₀g≠A₀ to be false, then A₀g=C_r, C_pg=A₀, and r∈{p,m} must also be false.
Share the points with x_pg=x_r, x_mg=u_r; C_mg contains J and u_r, and G has strong security requirements that force C_mg=C_r.

If r=m, then A₀gg=C_pgg=C_m. Given Mf=A₀∪C_p, the word over the original alphabet fgg can be compressed into M in three steps.
If r=p and g are exchanged with A₀ and C_p, and if R₁ is equal to {A₀,C₀}, then from Sf∈R₁ and C₀f=C_p, it can be deduced that S=A₀ holds; however, this leads to a contradiction with Sg=C_p∉R₁. Therefore, R₁={C₀,C_p} must be true. Furthermore, from C_pg=A₀∉R₁, it can be concluded that S=C₀ also holds.
Currently, C₀g∈R₁. The protected sets M⊆A₀∪C₀ and A₀g=C_p prohibit C₀g=C_p, hence C₀g=C₀.
Thus, A₀gf=C₀gf=C_p and the word over the original alphabet gf can both be compressed into M in just two steps.
In both cases, the requirement that M be independent within P_h is violated. The respective costs are 3 and 2, both of which do not exceed h.
Therefore, each letter that maintains J also fixes A₀; the entrance letter, being (TEA-row-return), also fixes A₀.
If all original letters remain in the same non-single-row configuration, it contradicts the concept of synchronization, thus proving (TEA-bound).
For this closure, the budget for the number of edges in the second layer is not utilized, and the two pre-excluded verification cases are not taken as input conditions.

**The retained entrance coordinates and layer information do not participate in the aforementioned closure process.** The intersection and difference of fixed rows are given directly.

$$
 \begin{gathered}
 Jf=(J-q)+x_p,\qquad x_0f=u_p,\quad x_pf=q,\quad x_mf=x_m,\\
 u_0f=q,\quad u_pf=u_p,\quad u_mf=x_0.
 \end{gathered}                                          \tag{TEA-entry}
$$

J The specific order within the target set is not restricted. x_pu₀ and x₀u_p should be merged immediately; x₀u_m and u_pu_m should be merged through ff.
The four different P₂ edges, together with the growth in subsequent layers, still satisfy the condition for 9≥4+(h−2), that is, h=7, and furthermore

$$
 P_2=\{x_pu_0,x_0u_p,x_0u_m,u_pu_m\},\qquad
               x_mu_p,\ x_pu_m\notin P_1.                \tag{TEA-P2}
$$

The old single-letter control indeed required two kernel constraints; it did not utilize either the actual R₁ or another entrance f.
The argument based on the aforementioned mixed terms shows that incorporating these actual identities absorbs the two kernel constraints without claiming that static countercontrol mechanisms fail in any way.

**Finite control and boundaries.**`check_triangle_one_deletion.cpp` Directly traverse all the actual uncompressed prefixes of the 66281 binary automata with two to four states each, and verify that the 93342 platforms with increasing depth of d≥1 and those with full capacity filling all 40368 criteria all satisfy the conclusion of (JCP); additionally, check for d=0 counterexamples in these four states.
In this case, the platform operates with asynchronous inputs, and no counterexample indicating synchronization slowdown has been identified based on this.
For the same complete automaton domain, check whether 18432 instances of the R₂ two-target folding operation, as well as 5520 instances of the two-row operation, are independent within P₂; among them, in 1248 instances, the R₂ operation results in more than two rows. Additionally, perform 2376 comparisons of the letters in A to ensure that all elements in B are fixed.
The two counterexamples in which only P₁ is protected at this depth have been directly verified through actual prefixes.

The program also enumerates all 17,600,759 labeled maps with one or two isolates. The G-kernel condition, one-step G-safety of four rows and corank at most two leave 2,076 local maps, without the initial and final layer budgets.
Among 4228 actual candidate combinations of prefixes, 1630 of them result in R₂ being closed, while in 774 cases, the three C -row R₂ structures have no entrance; 720 of these combinations cause R₁ to be closed. Of the remaining 90 entrance combinations, 30 satisfy the original condition of non-edge squares, and all of them meet requirement (TEA-entry). Upon verification, it is confirmed that the two actual examples ff match accordingly.
Among the 636 rows containing ordinary letters that were considered candidates, 396 of them moved by A₀ before the kernel restriction was applied; 96 of those that avoided the two candidates that would immediately form a pair were all fixed in their positions; A₀ of them remained unchanged.
If we do not impose any restrictions on corank, then when traversing all 46656 six-core mappings, 468 of them will ensure the safety of the source row G, and 244 of them will satisfy the image condition R₂; in addition, 32 candidate mappings that avoid the two prohibited pairs will all have the value A₀ fixed.
The 64 and 20 moving candidates only merge the first and second pairs of forbidden pairs, respectively. The expansion of the six explicit isolated vertices with values from zero to two still maintains a corank of two and satisfies the square safety condition, confirming that both kernel constraints play a substantial role.
This is an old single-letter control that does not include the identities of the actual entrances f and R₁. A new mixed-return control has been added to exhaust all six kernel mappings and permutations of isolated vertices for one to three isolated vertices each, thereby constructing all 46 entrances. Ordinary letter corank or kernel restrictions are no longer pre-filtered. During the 32292 times of common prefix comparison, the 15444 movement candidates were respectively compressed by fg, gf, and fgg, and M excluded them; the counts for the three subdomains are 14040, 468, and 936.
While retaining the explicit countercontrols that are indispensable for both the three-step protection mechanism and the true first layer.
The local mapping is not considered an implementation of P_h; the upper bound for any non-empty J is established by the aforementioned analytic proof.

```sh
python3 run.py script scripts/problem4/check_triangle_one_deletion.cpp
```

## Verification sources

- [check_triangle_one_deletion.cpp](../scripts/problem4/check_triangle_one_deletion.cpp)
