---
id: T-ISOLATE-DELETION
status: proved
statement: "For this graph with |J|≥2 and z∈J, if P_{h+1} has exactly the independent (|J|+1)-sets B=(J−z)∪{a,b} and X_u=J∪{u} for each of the three other core vertices u, then c(S)≤h+4 for every set of that size."
requires: [T-MISSING-EDGE, L-INTERSECTION-CAPACITY, L-JOHNSON-COMPONENT, L-SUPPORT]
---

# Closure for a single isolated-vertex deletion

[Route](main-short-pairs.md) · Uses [T-MISSING-EDGE](thm-missing-edge.md), [L-INTERSECTION-CAPACITY](lem-intersection-capacity.md), [L-JOHNSON-COMPONENT](lem-johnson-component.md), [L-SUPPORT](lem-support.md)

<a id="problem4-doubleton-one-deletion"></a>

**Conditional analytic proof.** Let the strongly connected synchronizing automaton satisfy G=P_h=(K₅−ab)⊔J, h≥7, |J|≥2, s=|J|+1=n−4. Take z∈J, define I=J\{z} and U=V(G\J)\{a,b}, and denote B=Y_z=I∪{a,b} and X_u=J∪{u}.
If the complete independent set s of P_(h+1) is exactly

$$
 \mathcal F=\{B\}\cup\{X_u:u\in U\},\qquad |U|=3,
$$

Then, for each set s, the set S also holds this property.

$$
 \boxed{c(S)\le h+4.}                                  \tag{DTR-one}
$$

It is not required that S be reachable, and there is no limit on the number of letters. |J|≥2 is used to ensure that the final non-empty proper subset closure is valid.
The assumption should not be omitted when J has only one element at its boundary. For the global reduction with codimension four, n≥11 is used, and correspondingly, |J|≥6 is involved in this case. Therefore, this theorem covers all the required state numbers for the first remaining configuration.

**Proof: First fix the rows that are actually to be deleted, and then protect their common intersection.** Assume the contrapositive c(S)≥h+5.
(RD1) Reduce the corank of each original letter by at most two. (PFX) Apply to R₃=ℱ and |R₂|=3.
ℱ consists of the isolated row B and three groups of X_u Johnson. The connected propagation forces R₁ to become disconnected, hence B∈R₁.
In particular, B∈R₂, and there are also two other elements X_u that belong to R₂.

For any letter f, the independent set M=J∪{a,b} in graph G ensures that f is a one-to-one function on M.
The support of ℱ is Q; their common intersection is I, and (IC-cap) contains Qf⊆C_G(If).
If If contains any core vertex, then there can be at most |J|+2=n−3 points on the right side, which is in contradiction with the corank ≤2.
Therefore, If=J\{q}, where q∈J.

Given B∈R₁, there exists Bf∈R₂⊆ℱ. If Bf=B and If⊆B∩J=I, then equivalence implies If=I.
Otherwise, Bf=X_u ( u∈U ), and then {af,bf}={q,u}.
One-to-one correspondence ensures that zf is neither contained in If nor equal to q or u; therefore, zf=e is a core point distinct from u.
If e∈U, and all three X_t images contain e, then it can only equal the unique safe row X_e of G.
This forces tf=q ( t∈U ), and when a or b is also added, it must be mapped onto q, resulting in a four-point kernel with a corank of at least three – which is a contradiction.
Therefore, e∈{a,b}, Jf=J-q+e.

Take X_t from R₂; its corresponding f image must contain Jf, and it can only be X_e or Y_q.
X_e is not in ℱ; Y_q belongs to ℱ if and only if q=z. From R₂f⊆R₃=ℱ, we obtain q=z, and still have If=I.
Therefore, the non-empty proper subset I retains all original letters, while (SUP) violates the property of strongly connectedness; thus, (DTR-one) is proved.
Here, the ranges of |J|≥2 and the original h≥7 are retained; the budget for the first and last layers, the normal form of isolated vertex entrances, and the distance vectors are no longer required for the proof of this branch. The latter two families will still use the budget for the first and last layers, which is separately mentioned below.

**Control and remaining range.**`check_doubleton_remainder.cpp` Directly traverse all 17647415 label mappings for the one to three isolated vertices. 2916 of them satisfy the conditions of four-row safety, G kernel, and corank; 2862 of them further pass the budget checks for the initial and final layers. Among these, 756 isolated vertices with entrance properties that meet the older, stronger regularity criteria are retained as additional controls.
Before budgeting the first and last layers, all —R₂ combinations of B compatible mappings containing 1440 maintained I; however, 72 of these combinations exceeded the original budget.
For the 1368 combinations containing B after the old budget, all still maintain I.
All 48 combinations of entrances that do not contain B direct every possible initial S outside of R₂, violating the requirement of the first layer.
In addition, three countercontrols for μ+|T|=5 and three cumulative image countercontrols are retained.
When there is only one isolated vertex, I is empty. The program explicitly retains this local boundary and does not close it with the empty set to avoid creating a contradiction related to strongly connectedness.
These are local mapping controls, and it is not claimed that they implement the specified P_h; the correctness of any |J|≥2 can be proven by the arguments presented above.

Up to this point, the first shape represented by (DTE-remainder) has been analytically proven to fall within the desired range of target state numbers.
The latter two shapes also contain X_a and two or three U rows respectively, and these are addressed through the common anchor point argumentation presented later.

```sh
python3 run.py script scripts/problem4/check_doubleton_remainder.cpp
```

## Verification sources

- [check_doubleton_remainder.cpp](../scripts/problem4/check_doubleton_remainder.cpp)
