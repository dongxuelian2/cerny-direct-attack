---
id: T-MISSING-EDGE
status: proved
statement: "Let a strongly connected synchronizing DFA have P_h=(K₅−ab)⊔J with nonempty isolates J and h≥7. If all independent (|J|+1)-sets of P_{h+1} contain J, every such-size set compresses within h+4."
requires: [L-PREFIX-GROWTH, L-SUPPORT]
---

# A two-point maximum part with its missing edge merging at step eight

[Route](main-short-pairs.md) · Uses [L-PREFIX-GROWTH](lem-prefix-growth.md), [L-SUPPORT](lem-support.md)

<a id="problem4-doubleton-eighth-entry"></a>

**Conditional analytic proof: for any number of isolated vertices.** Suppose a strongly connected synchronizing automaton satisfies G=P_h=(K₅−ab)⊔J, J are non-empty, and h≥7, s=|J|+1=n−4 also hold.
If each independent set s of P_(h+1) contains all elements of J, then each set S of s satisfies the condition.

$$
 \boxed{c(S)\le h+4.}                                  \tag{DTE}
$$

Here ab is the only missing edge in the five-vertex core and d denotes actual shortest merging length. S need not be reachable and the letter coranks are unrestricted a priori. The case d(ab)=h+1 meets the hypothesis because every G-independent s-set omitting a point of J contains ab. In particular any twelve-step candidate with this layer-seven core must have d(ab)≥9. The edge ab cannot first appear at step eight.
For the pairs of points that involve isolated vertices, they are first merged in step 8, and then the following common set and [actual anchor point closure](lem-double-anchors.md#problem4-doubleton-actual-anchors) are used; for the complete core conclusion, see [analytic bound for the whole core](thm-double-core.md#problem4-doubleton-complete-core).

**In practice, the first three layers can only consist of single-point petals.** Write V as the tight core and X_x=J∪{x} as well.
The independent set of s with respect to G consists exactly of five elements: X_x, Y_j=(J\{j})∪{a,b}, and j∈J.
By assumption, none of the Y_j elements are independently present in P_(h+1). If we assume the opposite, that is c(S)≥h+5, then R₃ must contain at least four rows, and R₃⊆{X_x:x∈V} and (RD1) will cause each original letter to have a corank of at most two.

If R₃ consists of five rows, its support is Q, their common intersection is J, and the image of all letters under this transformation is G, which belongs to a safe family.
(IC-cap) Prohibits Jf from containing the core vertex: Such a common intersection image allows at most |J|+2=n−3 global outputs.
Therefore, all Jf=J and (SUP) violate the property of strongly connectedness.
Therefore, R₃ has exactly four rows, and R₂ has exactly three rows; otherwise, R₂=R₃ would already be an uncompressed closed family.
Let its core indicators be T and T∪{t}; v is the only core point that does not appear in either of them.

**Equality in the capacity estimate and the square of an entrance letter.** Strong connectivity ensures the presence of the original letter Jf≠J.
For any such f and R₂, the three f images are all single-point petals that contain Jf; therefore

$$
 Jf=(J\setminus\{y\})\cup\{x\},\qquad zf=y\quad(z\in T).
                                                               \tag{DTE-entry0}
$$

In practice, S∈R₂ and Sf∈R₁⊆R₂ are provided to x∈T. Since the three inputs T are combined, T cannot simultaneously contain both a and b.
Taking W=J∪T, we have Wf=J∪{x} and |Wf|=|W|−2.
(IC-eq) ensures that tf and vf are distinct from each other and both avoid J∪{x}; therefore, it constitutes a core point different from x.
The f of the fourth row X_t is safe with respect to the G, thus resulting in {x,tf}={a,b}.
After swapping the names of a and b, T={a,c,d} and x=a, V={a,b,c,d,r}, t∈{b,r}, and v become something different. These labels apply to all entrances.

By the capacity equality, vf∈{c,d,r}. Take j₀∈J such that j₀f=a;
(RSP-entry) Take g=f, and exclude vf∈{c,d}⊆T using the word over the original alphabet ff. Thus, every entrance satisfies this condition.

$$
 Jf=J-y+a,\quad af=cf=df=y,\quad tf=b,\quad vf=r.
                                                               \tag{DTE-entry}
$$

Therefore, all entrance permutations of O={b,r} are performed. Then Sf=X_a is applied to result in X_a∈R₁; the entrance is also fixed to this row.

**A single mixed operation returns two external points that are closed.** Fix an entrance f. If Jg=J, the kernel is still mapped into the kernel, and in fact X_a∈R₁ gives X_ag∈R₂, that is, ag∈T.
Directly take w=a from (RSP-ordinary) to obtain Og⊆O; the excluded term is precisely fgf.
The letter at the entrance also remains O, and thus all the original letters form a non-empty proper subset O. Since (SUP) violates the property of strongly connectedness, it follows that (DTE) holds.
For the entrance and closure when the corank is two, only h≥3 is required; the theorem retains the original range of h≥7, and this corank is automatically obtained from (RD1).

The original P₁ triangular saturation remains an incidental fact: the entrance merges with the three points of T, and this process continues layer by layer.

$$
                         3\le|P_1|\le10-h,             \tag{DTE-budget}
$$

Therefore, h=7; j₀v goes through f to ar and then to d(ar)=7. The information of these layers no longer participates in the aforementioned closure process, nor is it necessary to use the two types of ordinary letters, the unique edges in the second layer, or the shortest path analysis for the short-pair graph of the five points.

**Entrances that still need to be processed.** The unique maximum independent set of G is M=J∪{a,b}. Synchronization gives c(M)=h+1 directly. A letter preserving independence of M in G can only map it to itself.
At least one letter exits through M; the exit image contains the edge G. When there are seven layers and c(S)≥12, (DTE) forces d(ab)≥9, so within M, any pair that can be merged in eight steps must involve an isolated vertex.
M is not an independent set in graph P₈. Fix any one of its edges; for each safe M row to be deleted, one of its endpoints must also be removed. Therefore, at most two such rows can be deleted.
If P₈ contains two independent M single-point deletion rows, its holes can consist at most of one kernel vertex and one isolated vertex, or two isolated vertices. In the latter case, all other safe rows would also omit one of these isolated vertices, resulting in at most two rows in total – which is insufficient to accommodate at least four rows of R₃.
Therefore, when two rows are deleted, the holes become z∈J and a or b, and P₈[M] happens to be the edge that connects these two holes. When only one row is deleted, if the hole is located within the tight core, all safe rows of P₈ will contain J, but they will still be excluded by (DTE); thus, the hole must also be an isolated vertex.
Write U=V\{a,b}; when P₈ is complete and s is independent, the set family F₈ reduces to only the following three shapes:

$$
 \begin{split}
 &\{Y_z\}\cup\{X_u:u\in U\},\\
 &\{Y_z,X_a,X_u,X_v\}\quad(u,v\in U,\ u\ne v),\\
 &\{Y_z,X_a\}\cup\{X_u:u\in U\}.
 \end{split}                                          \tag{DTE-remainder}
$$

It is allowed to interchange the names of a, b, and U here; however, z will always retain its status as an isolated vertex.
When no rows are deleted, at most three rows are affected; when an isolated vertex causes rows to be deleted, all three exceptions must apply; when two rows are deleted, at least two exceptions are required. The first-shaped P₈[M] is exactly equivalent to the sides of za and zb:
The three X_u shapes exclude the internal edges of J, while Y_z restricts all edges to a star centered on z. Additionally, since X_a and X_b are not safe, it is necessary that za and zb exist respectively. The latter two shapes of P₈[M] actually form one side of zb. This reduction of three shapes to just four actual images, along with the aforementioned analytic proof, does not constitute an exhaustive enumeration of the original naming domain. In the next section, the first shape will be excluded when considering |J|≥2, and the latter two shapes will be uniformly excluded by [actual anchor point closure](lem-double-anchors.md#problem4-doubleton-actual-anchors).

**Independent control.**`check_doubleton_flower.cpp` At the positions where one or two isolated vertices, two types of edge-deficient cases correspond to T, as well as on the two types of fourth petals, directly check all 3480796 label mappings.
Among them, 3819 of them satisfy the conditions regarding the kernel and the actual values of R₂ and R₃; 30 of them are entrance points that are compatible with the cumulative image; 10 entrance points meet the condition of having a unique later layer; 120 of them maintain the mapping property specified by J, pass the second-layer conditions, and ensure that the five pairs of families in G have a subsequent closure. The independent five-row mechanism is used to traverse the remaining 870199 mappings, resulting in 7692 safe mappings. Among these, 192 entrance points all force at least four immediate merging edges to occur.
For three-dimensional shape control, check all 528448 G hypergraphs under one to three isolated vertices. Among them, 186 satisfy the remaining conditions. The resulting 54 different row families with distinct labels all belong to the aforementioned three-dimensional shapes. Additionally, verify the exact edge set on M.
Each of the four local anti-control mechanisms generates at least two new binary edges, and therefore is excluded by the necessary layer conditions.
The program does not actually generate a P₇ automaton; the conclusions regarding any number of isolated vertices are derived from the aforementioned proof, and no additional coverage counts for complete kernels or complete naming domains have been obtained as a result.
The new support control constructs another arrangement of all 46 entrances and isolated vertices that results in one to three isolated vertices; moreover, 92 erroneous supplementary points are all excluded by ff.
438750 In 70200 instances, the lack of pre-filtering for corank or verification is not performed; in {b,r} instances, 368550 instances are all merged by fgf to eliminate one non-edge from the original G. The aforementioned checks for the old initial and final layers, as well as the five-point pair inspection, are retained as independent historical controls and are no longer used as part of the proof for (DTE).

```sh
python3 run.py script scripts/problem4/check_doubleton_flower.cpp
```

## Verification sources

- [check_doubleton_flower.cpp](../scripts/problem4/check_doubleton_flower.cpp)
