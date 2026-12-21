---
id: L-PENULTIMATE
status: proved
statement: "In that setting with incomplete P_h of h edges and cover number m, penultimate independent (n−m)-row rank R₋<n implies c(S)≤h−1+R₋. If P_{h−1} retains matching and cover numbers m, c(S)≤h+m."
requires: [T-SAFE-WORD-RANK, L-GLOBAL-LAYERS]
---

# Filtering penultimate ranks on tight seven-edge cores

[Route](main-short-pairs.md) · Uses [T-SAFE-WORD-RANK](thm-safe-word-rank.md), [L-GLOBAL-LAYERS](lem-global-layers.md)

<a id="problem4-penultimate-layer-rank-reduction"></a>
Suppose $G=P_h$ is not yet complete, containing exactly $h$ edges and $\tau(G)=m$. Since each distance layer $1,\ldots,h$ contains at least one new edge, each layer has exactly one edge.
If $t$ is the only edge at level $h$, then $P_{h-1}=G-t$. In the same automaton, if
$$
R_-=\rho_{h-1,0}(n-m)<n,
$$
(SWR1) Provide immediately
$$
\boxed{c(S)\le h-1+R_-.}\tag{SWR14}
$$
In particular, as long as $R_-\le m+1$ is considered, $c(S)\le h+m$ can be obtained directly, which requires one less step than obtaining $h+m+1$ from $P_h$. Even if $t$ is removed, $\nu(G-t)=\tau(G-t)=m$ can still be obtained. Moreover, in the case of (SWR7), there is no need to explicitly compute the rank.
$$
\boxed{c(S)\le h+m.}\tag{SWR15}
$$
For the case where synchronization holds but strongly connectedness does not, (SWR15) still holds.

**The extreme corank ensures that the perfect matching is unique.** More generally, if a graph has a perfect matching $M$ on $2m$ non-isolated vertices, while the remaining vertices are isolated, and
$\tau(G)=m,\rho_{h,0}(n-m)=m+1$,
Then $M$ is**unique perfect matching**.
Otherwise, the symmetric difference between the other perfect matching and $M$ would contain an interlaced cycle of length $2k\ge4$. An independent set of any size $n-m$ must select exactly $k$ points on the cycle, and it cannot include any two adjacent points on the cycle; therefore, the selection of points on the cycle can only be one of two alternating phases.
After encoding the $m$ boolean coordinates of (SWR13), only one of the $k$ coordinates of this cycle has one degree of freedom; the remaining coordinates provide at most $m-k$ dimensions.
therefore
$$
\operatorname{affdim}X\le1+(m-k)\le m-1,
\quad \rho_{h,0}\le m,
$$
This contradicts the extreme rank $m+1$. Additional edges will only reduce the set of feasible assignments and will not affect the conclusion.

Therefore, any assumed $h+m+1$ step with an extremely slow image, in**All the core vertices are covered by $m$ matching edges.** Moreover, when $\rho_{h,0}=m+1$, two conditions must be satisfied simultaneously:
The match is unique, and the unique last-layer edge $t$ belongs to this match.
If $t\notin M$, after removing $t$, the same $M$ still results in a $m$- match, then (SWR15) provides a shorter bound.
This is a graph structural condition that holds for the complete alphabet, and it is not necessary to enumerate the local alphabets one by one.

**Results for the candidate orbits with codimension four and seven at the seventh layer.** Within the $17$ core isomorphism classes and $72$ orbits of "core + with the seventh-layer edge specified" that have already been classified, for each orbit, the specified last-layer edge $t$ is removed. Then, $n=11$ and $|S|=7$ are independently used to calculate the rational rank of the independent set in graph $P_6$-.
For the case where the rank is five, the vertex cover number of $P_6$ must still be four:
Otherwise, there exists an independent set of size $n-3$ such that all its subsets of size $n-4$ result in $n-3\ge8$ linearly independent boolean rows, which contradicts the fact that the rank is five.
Therefore, all the independent sets under consideration still contain all isolated vertices outside the kernel. When expanding $n$, only coordinates that have the same value are added, without changing the rank of that row.
All $22$ of these orbits are obtained from (SWR14).
$c(S)\le6+5=11$.
The track counts are as follows:

| number of core vertices | core isomorphism class | last-layer edge orbit | $P_6$ With a rank of five, it can be excluded. | the rest |
|---:|---:|---:|---:|---:|
| 6 | 2 | 5 | 1 | 4 |
| 7 | 8 | 36 | 8 | 28 |
| 8 | 7 | 31 | 13 | 18 |
| total amount | 17 | 72 | 22 | 50 |

The seven tight cores of an octagon with seven edges each have a unique perfect matching, and the row rank of their largest independent set $P_7$ is five;
Among them, the $13$ trajectories that are excluded are precisely those in which the “last-layer edge is not part of a unique perfect matching”; these trajectories are directly determined by the (SWR15)  **Paper matching lemma** Exclude.
The general analytic rank bound (SWR14) and an independent graph-rank calculation exclude the $8+1$ orbits on seven and six vertices. The latter still uses the finite graph isomorphism classification. There is no enumeration-free classification of all seven-vertex graphs here.

In the aforementioned $22$ orbit, one orbit in which the six points form a "double triangle with a bridge" and the bridge serves as the edge in the later layer has been excluded by (GLB-leaf); another edge in the same $K_4\sqcup K_2$ group that was previously excluded also does not fall within these $22$ orbits.
Thus, when these two mechanisms are combined, a total of $22+2-1=23$ different trajectories are excluded, leaving $72-23=49$ trajectories that have not been excluded.
These trajectories only specify the edges of the later layer; the order of the remaining six layers, the compatibility of the actual letters, and their strongly connected nature still need to be checked separately.

Independent Standard Library control:
\`python3 run.py script scripts/problem4/check_problem4_penultimate_layer.py\`
Read all $17$ known core representatives, calculate the actual row rank of the independent set using rational Gaussian elimination, determine the edge orbits via vertex automorphisms, and verify the total number $5+36+31=72$, the number of newly excluded elements $1+8+13=22$, as well as the uniqueness of the matches for the seven eight-point cores.
This control has been successfully tested and run locally.

**Provide a unified way to express budget estimates.** The above can be combined into the case where each real automaton has a fixed $s$.
$$
\boxed{
 c(S)\ \le\
 \inf_{\substack{h\ge1,\ a\ge0\\ \rho_{h,a}(s)<n}}
       \bigl(h+a+\rho_{h,a}(s)\bigr).}\tag{SWR9}
$$
This is a structural upper bound that depends on the actual automaton, rather than a formula that solely relies on the numerical extreme values of the codimension $m$. For matching branches with a codimension of three, the number of steps is strictly less than ten when $a=0$; for the eight-point-seven-edge matching kernel with a codimension four, the number of steps only reaches twelve when $a=0$. Further requirements, such as those for the one-letter layer ( $\rho_{7,1}\le3$ ) and the two-letter layer ( $\rho_{7,2}\le2$ ), still need to be proven separately.

**Checked control and proof dependencies.**
\`scripts/problem4/check_cross_codimension_rank_budget.py\`
Eliminate rational coefficients to recompute the rank of the three non-intersecting edges ( $n=6,7,11$ ) which is four, and the rank of the dual triangular bridge kernel ( $n=7,8,11$ ) which is five. Then, on the real three- and four-state strongly connected synchronizing binary automaton represented by 702, use the ordinary subset BFS to verify the numerical inequalities in 10177 with respect to (SWR1).
On 309 synchronizing three-state automata lacking strong connectivity, 2,781 instances of the synchronization-only inequality were also checked for safe families without a reset row. For the seven cores on eight vertices with seven edges, the tests directly checked four disjoint edges, independence number four and rational row rank five.
These are small-scale implementations of control; the generality of (SWR1)–(SWR6) stems from the aforementioned analytic proof.
What is added here is the uniformity across codimensions.**Prove the budget formula** It is not an exact general term for $F(n,n-m,r)$, nor does it alter the dependency relationships that have already been excluded through the calculations of the tight core of 91 and the naming domain of 10142.

## Verification sources

- [check_problem4_penultimate_layer.py](../scripts/problem4/check_problem4_penultimate_layer.py)
- [check_cross_codimension_rank_budget.py](../scripts/problem4/check_cross_codimension_rank_budget.py)
