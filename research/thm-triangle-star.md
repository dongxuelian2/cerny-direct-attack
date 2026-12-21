---
id: T-TRIANGLE-STAR
status: proved
statement: "In the strongly connected synchronizing triangle-hole case h≥1 with full next-layer family {A_i,Y_z,C_j,C_k} of shape 5, c(S)≤h+4 for all (n−4)-sets."
requires: [D-TRIANGLE-HOLES, T-JOHNSON-BOUNDARY]
---

# Isolated-vertex deletion forces a Johnson star with empty external boundary

[Route](main-short-pairs.md) · Uses [D-TRIANGLE-HOLES](def-triangle-holes.md), [T-JOHNSON-BOUNDARY](thm-johnson-boundary.md)

<a id="problem4-triangle-exchange-isolated-hole"></a>

**Analytic proof.** For the aforementioned triangular exchange graph, let h≥1, z∈J, and the complete independent set s of P_(h+1) have the shape 5, that is, F={A_i,Y_z,C_j,C_k}. Then, for each set S within s, it holds that

$$
                       \boxed{c(S)\le h+4.}             \tag{TE-iso}
$$

The Johnson graph of F is a star with A_i at the center:
Y_z=A_i−z+x_i, C_j=A_i−x_k+u_j, C_k=A_i−x_j+u_k.
Z=⋃F=Q\{u_i}. The only G-independent s-set containing u_i outside Z is C_i. No row of F contains C_i\{u_i}=J+{x_i}, since A_i,C_j,C_k lack x_i and Y_z lacks z. Thus C_i has no Johnson neighbor in F. Apply (JEB) with H=h+1 and t=4 to obtain (TE-iso). This requires only that J be nonempty.

In particular, when h=7 and c(S)≥12 are both true, if there exists any Y_z within the complete set F₈, the classification method discussed in the previous section would force the shape 5 to conform to certain requirements, thereby leading to a contradiction. If the independent set P₉ contains Y_z, then F₈ must also contain it, and therefore it too should be excluded.
In this step, all branches that contain rows with isolated vertices are processed directly, rather than testing the later layer name spaces one by one.

**Related checks.** [check_triangle_exchange.cpp](../scripts/problem4/check_triangle_exchange.cpp)
