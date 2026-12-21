---
id: L-THIRD-CORES
status: computer-assisted
statement: "For strongly connected synchronizing n≥8, |S|=n−4 and c(S)≥12, P₃ has 3–6 edges, cover number two or three and at most six nonisolates."
requires: [T-SIXTH-LAYER, L-PEELING]
---

# Six-vertex cores and thirteen shapes with a two-cover

[Route](main-entrances.md) · Uses [T-SIXTH-LAYER](thm-sixth-layer.md), [L-PEELING](lem-peeling.md)

<a id="problem4-p3-two-cover-six-core"></a>

**Paper-based reduction; 2026-10-12.** Suppose the automaton is strongly connected and synchronization holds. Let $n\ge8$, $|S|=n-4$, $c(S)\ge12$ be given. Based on [Sixth Layer 3-Point Cover Theorem](thm-sixth-layer.md#problem4-sixth-layer-three-cover), take the independent set $(n-3)$- of $P_6$ to obtain $R$. Then $c(R)\ge7$, and all $Rw$ of $|w|\le3$ are independent sets $(n-3)$- of $P_3$. The strong connectivity ensures that the union of these sets is equal to $Q$.
Therefore, every state belongs to some such independent set, and this can be concluded immediately.

$$
\Delta(P_3)\le3.                                      \tag{SC3}
$$

Considering that the number of existing edges and the height of the short-pair layer increase strictly before reaching the entire graph, $3\le|P_3|\le6$.
The cover number is two or three. For a three-vertex cover the tight exchange lemma gives at most six nonisolated vertices and the twelve graph types rechecked in the historical table. Here we complete the scope of the two-vertex cover route.

**Support bound of two-point coverage.** Let $G=P_3$, and take the two-point cover $\{u,v\}$.
If $uv$ represents an edge, then (SC3) indicates that each of the two endpoints has at most two additional neighbors, thus supporting a structure with at most six vertices.
If $uv$ is not an edge and the degree of both is no more than two, then in either case, the number of points cannot exceed six.
The remaining case could be $\deg(u)=3$. An independent set $(n-3)$- that contains $u$ can only be $Q\setminus N(u)$; since it also contains $v$, then it must include $N(v)\subseteq N(u)$ as well.
At this point, the support even does not exceed five points. The proof does not require the graph to be connected.

This also proves that when the support set consists of exactly six points, it can only be either a binary star system with four limbs, or two non-intersecting paths of three points each.
In the former case, the two centers are adjacent and both have a degree of three; in the latter case, the two centers are not adjacent and both have a degree of two.

**Complete candidate list.** After removing the isolated vertex, there are only thirteen candidate graphs for the two-point coverage route.
They satisfy the necessary graph conditions; inclusion in this list does not imply the existence of an automaton that can actually implement these objectives.

| Two-point cover ID | kernel size | edge |
|---|---:|---|
| T0 | 3 | 01 02 12 |
| T1 | 4 | 01 02 03 12 |
| T2 | 4 | 01 02 03 12 13 |
| T3 | 4 | 01 02 13 |
| T4 | 4 | 01 02 13 23 |
| T5 | 5 | 01 02 03 12 14 |
| T6 | 5 | 01 02 03 14 |
| T7 | 5 | 01 02 03 14 24 |
| T8 | 5 | 01 02 03 14 24 34 |
| T9 | 5 | 01 02 13 24 |
| T10 | 5 | 01 02 34 |
| T11 | 6 | 01 02 03 14 15 |
| T12 | 6 | 01 02 34 35 |

The completeness of a table can also be described by a small parameter. Given a fixed cover $\{u,v\}$, use $\epsilon\in\{0,1\}$ to indicate whether $uv$ exists, and use $a,b,c$ to count the number of peripheral points that are adjacent only to $u$, only to $v$, or adjacent to both simultaneously. Thus

$$
r=2+a+b+c,\quad |E|=a+b+2c+\epsilon,\quad
\deg u=a+c+\epsilon,\quad\deg v=b+c+\epsilon.
$$

Require no isolates, maximum degree at most three, three to six edges, cover number exactly two and membership of each vertex in an independent $(n-3)$-set. This leaves the thirteen types in the table. The last condition is equivalent on the core to membership of each core vertex in an independent set of size $\max(1,r-3)$. For a triangle on three vertices use a singleton. Using the empty set would wrongly exclude the triangle. For $n\ge8$ there are enough isolates to complete the sets.
`problem4_p3_shapes.py` When this parameter domain is used simultaneously with all 10,663 graphs labeled with 3 to 6 points or 3 to 6 edges, independent verifications are conducted, and the same thirteen categories are obtained; the verification using the original three-point covering scheme also yields positive results in all twelve categories.

**Restrictions from an earlier layer.** In the two-cover branch, $P_1$ must be a single edge, a three-vertex path, two disjoint edges, a four-vertex path or a triangle, up to isolates. Indeed, take an independent $(n-2)$-set $T$ of $P_3$. Then $c(T)\ge4$. Its images through depth two are independent $(n-2)$-sets of $P_1$ and their union is $Q$.
Therefore, $\Delta(P_1)\le2$. If the vertex cover number is one, it can only belong to the first two categories. If it is two, such images are maximal independent sets and their row ranks are at least three; the tight exchange lemma will ensure that the number of points is limited to four or less.
A graph without isolates of maximum degree at most two and cover number two must be a triangle, two disjoint edges, a four-vertex path or a four-cycle. The four-cycle has only two maximum independent sets and therefore row rank less than three, excluding it.

In this section, no entire covering path is declared to be solved. In particular, the seven-step compression lower bound for the auxiliary set $R$ cannot replace the twelve-step compression lower bound for the original set $S$ or the condition regarding the protected state.

## Verification sources

- [problem4_p3_shapes.py](../scripts/problem4/upper_bound/problem4_p3_shapes.py)
