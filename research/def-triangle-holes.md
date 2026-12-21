---
id: D-TRIANGLE-HOLES
status: proved
statement: "In P_h with a triangle u_i, independent x_i, cross edges u_i x_j iff i≠j and isolates J, the independent (|J|+2)-sets are the single deletions A_i,Y_z from M=J∪{x_i:i=0,1,2} and C_i=J∪{x_i,u_i}."
requires: [D-AVOID-COMPRESS]
---

# Five late-layer shapes for triangular exchange holes

[Route](main-short-pairs.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-triangle-exchange-classification"></a>

First, use (JEB), (JCP), and (JPB) to distinguish between the outer boundary of the later layer family and its connected components. Only when these conditions are not met should the letter-based entrance specific to the kernel or the short-pair capacity be utilized.
For the current shapes 1, 3, and 5, pen-and-paper methods have been used to rule them out; for 2 and 4, computational proofs are still being employed.
The shape of the later layer does not directly equal the entire substitution of the P₉ naming domain.

Consider the non-isolated kernel of the hexagonal graph G, along with any set of isolated vertices J. Denote the kernel as {x₀,x₁,x₂,u₀,u₁,u₂}: three elements u are adjacent to each other, and u_i is adjacent to x_j if and only if i≠j is also present; in addition, three elements x are not adjacent to each other. No other edges exist besides these. Assume that this graph is equivalent to P_h, h≥1.
let

$$
 M=J+\{x_0,x_1,x_2\},\quad s=|J|+2=n-4,\quad
 A_i=M\setminus\{x_i\},\quad Y_z=M\setminus\{z\},\quad
 C_i=J+\{x_i,u_i\}\quad(z\in J).                         \tag{TE-rows}
$$

M is the unique largest independent set, and all independent sets s consist precisely of these rows A, Y, and C.
Indeed, an independent set containing u_i can only additionally contain J and x_i; when it includes s, it is exactly equal to C_i.
An s set that does not contain any u is a single-element deletion row of M.

Each letter is a one-to-one function on M. If all Mf s are still independent within G, then they must all equal the unique maximum set M, which contradicts the concept of synchronization. Therefore, c(M)=h+1 and P_(h+1)[M] are non-empty; at most two of their independent rows can be removed.
Assume for the sake of contradiction that the set s satisfies condition c(S)≥h+5; then the complete set P_(h+1), the independent set s, and the family of sets F must contain at least four rows.
After swapping the names of the three indicators and the isolated vertex, F corresponds exactly to one of the following values in the table below, while {i,j,k}={0,1,2}:

| shape | Completeness F | Common structure and remaining obstacles | analytic conclusion |
| --- | --- | --- | --- |
| 1 | {A_i,C₀,C₁,C₂} | Z=Q; (JCP) lock the actual prefix, and then use the corank and the capacity of the short-pair layer | Closed when h≥7 and J are non-empty |
| 2 | {A_i,A_j,C₀,C₁,C₂} | For Z=Q, it is not possible to directly use true support to close it. | unclosed |
| 3 | {A_i,A_j,C_i,C_j} | Z=Q\{u_k}; the external C_k has Johnson as a neighbor; instead, use (JCP) and the square of the original letter. | h≥2 timing closure |
| 4 | {A_i,A_j,C_i,C_k} | Z=Q\{u_j}; the external C_j is adjacent to A_i Johnson, and the condition (JPB) results in the failure of 2. | unclosed |
| 5 | {A_i,Y_z,C_j,C_k}, z∈J | Z=Q\{u_i}; for cases where the outer boundaries are separated, directly use (JEB). | h≥1 timing closure |

Therefore, only two types of structures truly require new approaches: for shape 2, there is a lack of proper support; for shape 4, although proper support is present, legal external Johnson adjacency exists. In the case of the latter, it is necessary to use actual prefixes or short-pair distances to prohibit this type of connection; simply increasing the count of static row families is insufficient to address this issue.

**The paper-based basis for classification.** There is no M; at most three C rows can be deleted before the number of rows drops below four.
If there is exactly one deletion row, which is A_i, then all three C rows must be retained to obtain the shape 1.
If it is Y_z, then the three C rows and Y_z together cover every pair of elements in M, leaving M independent within P_(h+1), which is a contradiction. If the two deleted rows are Y_z and Y_q, then P_(h+1)[M] can only have the edge zq, and every C row must contain this edge, but this still does not result in four rows. If the two deleted rows are A_i and Y_z, then the resulting non-empty induced graph can only be a single-edge graph with edge zx_i; C_i is excluded, and the other two rows, C, must both be present, resulting in the shape 5.
If it is A_i and A_j, the induced graph can only be the unilateral graph x_ix_j. In addition, at least two rows of C must be retained to obtain the shapes 2, 3, and 4. This represents a complete classification of all possible row combinations for any |J|, without the need to utilize the six-point graph library.

**Related checks.** [check_triangle_exchange.cpp](../scripts/problem4/check_triangle_exchange.cpp)
