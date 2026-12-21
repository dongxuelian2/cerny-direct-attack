---
id: L-GLOBAL-LAYERS
status: proved
statement: "In a synchronizing DFA with incomplete P_h, h≥2, let K be the immediate collision pairs and T all P_h edges hit by a nonedge under any letter. Then T⊆P_h∖P_{h−1} and |K|+|T|≤|P_h|−h+2."
requires: [D-AVOID-COMPRESS]
---

# Shared budgets for the first and last short-pair layers

[Route](main-short-pairs.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-global-pair-layer-budget"></a>

**Analytic necessary condition: any finite alphabet.** Suppose that the short-pair graphs $G=P_h$, $h\ge2$, and $e=|E(G)|$ of the synchronizing automaton are not yet complete.
Let $d(x,y)$ denote the shortest length required to merge point pairs in a word over the original alphabet. Define the two sets below.

$$
K=\{\{x,y\}:d(x,y)=1\},
$$
$$
T=\{\{u,v\}\in E(G):\exists a\in\Sigma,\ \exists\{x,y\}\notin E(G),
       \ \{xa,ya\}=\{u,v\}\}.
$$

Here, $K$ refers to**all original letters** The union of the directly merged pairs of points: $T$ represents the union of all target edges generated when all original letters send non-edge $G$ to edge $G$; both sets are deduplicated based on their actual state identities.
then

$$
\boxed{K=E(P_1),\quad T\subseteq E(P_h)\setminus E(P_{h-1}),
\quad |K|+|T|\le e-h+2.}\tag{GLB}
$$

**Proof.** The shortest merging distance satisfies $d(x,y)\le1+d(xa,ya)$ (when the image is a single point, the right end is set to one).
Thus, $d(x,y)>h$ and $d(xa,ya)\le h$ force $d(xa,ya)=h$, which means that $T$ contains only the edges of the last layer and does not intersect with $K$.
Synchronization ensures that each level $1,\ldots,h$ of the point-to-distance relationship is non-empty:
Take a pair of points whose distance is at least $h+1$ and their shortest merging word, and gradually reduce the distance of this word by one at each step.
The first layer is $K$; the last layer contains $T$; each of the intermediate $h-2$ layers contributes at least one edge.
Adding these non-overlapping sets together yields (GLB). The existence of the same shortest word also indicates that $K,T$ is not empty in either case:
Among them, the original letter whose distance changes from $h+1$ to $h$ provides an edge $T$.

**Full-letter entrance version.** Let $J$ be the set of isolated vertices of $G$, and $V=Q\setminus J$ as well.
The last layer of edges that must be defined simultaneously for all letters at the entrance
$$
T_{\rm ent}=\bigcup_{\substack{a\in\Sigma,\ j\in J\\ja\in V}}
  \bigl\{\{ja,y\}:y\in N_G(ja)\cap Qa\bigr\}.
$$
Each $y\in Qa$ has a true preimage $x$. Since $j$ is an isolated vertex and $\{j,x\}$ is not an edge of $G$, it follows that $\{ja,y\}\in T$. Thus
$$
\boxed{|K|+|T_{\rm ent}|\le e-h+2.}\tag{GLB-ent}
$$
The budget counts each target edge once across the whole alphabet and adds distinct target edges. Giving each letter the full final-layer budget would lose this restriction.

**Lemma about the output gap at the entrance of an isolated vertex.** Let $J$ still denote the set of isolated vertices of $G$.
For an original letter $a$, write
$$
D_a=Q\setminus Qa,\quad \delta_a=|D_a|,\quad
U_a=Ja\cap(Q\setminus J),\qquad
N_T(v)=\{y:\{v,y\}\in T\}.
$$
Then all the isolated vertices that enter the kernel**share the same set of output gaps** To be precise
$$
\boxed{
\bigcup_{v\in U_a}\bigl(N_G(v)\setminus N_T(v)\bigr)
 \subseteq D_a,\qquad \delta_a\le |K|.}\tag{GLB-hole}
$$
In particular, for each $v\in U_a$,
$$
\boxed{\deg_G(v)\le\deg_T(v)+\delta_a
 \le |T|+|K|\le e-h+2.}\tag{GLB-degree}
$$

**Proof.** Take any $v=ja\in U_a$ (from $j\in J$ ). If the neighbor $y\in N_G(v)$ belongs to $Qa$, then take $x$ such that $xa=y$ is satisfied. Since $y\ne v$, it follows that $x\ne j$ is also valid.
$j$ is an isolated vertex, therefore $\{j,x\}$ is not an edge of $G$;
Its image $\{v,y\}$ therefore belongs to $T$. Thus
$N_G(v)\setminus N_T(v)\subseteq Q\setminus Qa=D_a$.
Taking the union of all entrances $v$ yields the first inclusion relationship, which is more efficient than estimating the degrees one by one.
The adjacent vertices that need to be removed for different entrances must be determined accordingly.**The same batch of actual missing outputs** Payment.

On the other hand, if the non-isolated fibre sizes of $a$ are $t_1,\ldots,t_s$ in sequence, then $\delta_a=\sum_i(t_i-1)$, and all $\sum_i\binom{t_i}{2}$ direct merge pairs are contained within $K$; since $\binom{t_i}{2}\ge t_i-1$, it follows that $\delta_a\le|K|$.
The degree inequality is immediately established from this and (GLB).

When $e=h$, then $|K|=|T|=1$; each original letter is either a permutation or a unique non-trivial mapping with corank one whose tight core is precisely $K$. Thus:

- If the permutation of letters results in an isolated vertex being placed in $v\in V$, then $v$ must be a vertex of degree one, and its only edge is the one connecting it to $T$.
- If removing a corank-one letter results in the isolated vertex being moved to $v$, then $\deg_G(v)\le2$;
  In the case of degree two, one of its neighbors is the only output that misses this letter, and the other associated edge is the only edge of $T$.

If $J\ne\varnothing$ and the automaton is strongly connected, then at least one letter must have a non-empty $U_a$; otherwise, every letter would maintain a non-empty true set $J$, which contradicts the property of being strongly connected.
Therefore, the aforementioned entrance restrictions must actually occur within the original letter pool, and it is not sufficient to simply perform unconditional existence checks for each individual letter.

**Necessary condition for the last layer edge of a leafless core.** If the minimum degree of the non-isolated parts of $e=h$, $J\ne\varnothing$, and $G$ is at least two, and the automaton is strongly connected, then the unique edge in the last layer, $t_*$, must have at least one endpoint with degree two. Otherwise, due to the strong connectivity, there must exist a letter over the original alphabet for $U_a\ne\varnothing$; moreover, the replacement entrance would require an endpoint with degree one, which is impossible.
If the corank of an entrance is one, then its degree must be exactly two. According to (GLB-hole), it must belong to $t_*$, which also contradicts the requirement that the degrees of both endpoints must be at least three.

This already provides a concrete example of how to exclude the last layer of markings through analytic proof. Take the core consisting of six points: the two triangles $\{0,1,2\}$, $\{3,4,5\}$, and the connecting edge $\{2,3\}$.
This graph has seven edges, $\tau=4$, and eight maximum independent sets; the rank of their indicator vectors is five. Every vertex is included in some maximum independent set, thus satisfying the graph kernel conditions for a 7-layer, 4-point cover.
Among them, when the rank is five, five rows can be directly selected.
$\{0,3\},\{0,4\},\{0,5\},\{1,3\},\{2,4\}$
And the column $0,1,2,3,4$; the determinant of the corresponding five-order submatrix with all elements being 0 or 1 is equal to one.
Among them, the degrees of both endpoints of the unique connecting edge $\{2,3\}$ are both three;
It cannot be the only edge in the seventh layer of $P_7$.
This excludes one of the edge tracks in the last layer of the kernel of the graph, but does not yet rule out other layer labels in the kernel.

**Marking constraints on the edge of the seventh and last layer, as well as the exclusion of leafless branches.** For the non-completely short-pair graphs $G=P_h$, $e=h$, and $J\ne\varnothing$, assume that the unique edge in the last layer is $t_*=\{u,v\}$. Suppose the original automaton is strongly connected. If
$$
\deg_G(u)\ge3,\qquad\deg_G(v)\ge3,
$$
Therefore, all original letters $a$ that are used to send isolated vertices into non-isolated kernels must satisfy the following condition:
$$
\boxed{\delta_a=1,\qquad
U_a\subseteq\{x\in V(G):\deg_G(x)=1\},\qquad
N_G(x)=D_a\quad(x\in U_a).}\tag{GLB-leaf}
$$
In other words, every letter at the entrance must have a corank of one and can only lead to a leaf node;
All leaves that are entered by the same letter must have**the same neighbor** Moreover, this neighbor is precisely the only output that misses this particular letter.

**Proof.** Strong connectivity and $J\ne\varnothing$ ensure that there is at least one entrance letter.
According to (GLB-hole), the permutation entrance must lie at the degree- endpoint of $t_*$, while both endpoints of $t_*$ have a degree of at least three. Therefore, this is not possible.
The degree of a vertex with corank one at the entrance is at most two; if it is two, it must be associated with the unique edge in the later layer $t_*$, but this is also impossible.
Therefore, the degree of each actual entrance vertex can only be one. Its unique associated edge does not belong to $T=\{t_*\}$; thus, the only neighbor of this leaf node must be the unique element missing from the output set $D_a$. Taking the union of all entrances for the same letter yields (GLB-leaf).

**Leafless kernel lemma.** If the non-isolated kernel of $G$ does not have any leaves, that is, if its minimum degree is at least two, then $t_*$ must have at least one vertex with degree two.
This is the complete process of excluding the last layer on paper; even if the core with leaves has a degree of at least three at both ends of the $t_*$, the aforementioned safe entrance for the leaves may still exist, and it cannot be simply ruled out based on the degree alone.

**The global closure lemma for separated group kernels.** Let $e=h$, $J\ne\varnothing$, and assume that the non-isolated part of $G$ consists of two disjoint components:
A complete graph $C=K_s$ ( $s\ge4$ ) with at least four vertices, together with an isolated edge $L=K_2$. If the only edge in the later layer $t_*$ connects to $C$, then each original letter $a$ satisfies condition $Ca\subseteq C$. Therefore, such a structure $G=P_h$ cannot originate from a strongly connected automaton.

**Proof.** First consider the one-step restriction common to both components. Every cross-component input pair is a nonedge of $G$. By (GLB), if letter $a$ sends it to a $G$-edge that edge must be $t_*$. No cross-component input pair merges, since the unique directly merged pair $K$ is a $G$-edge. With $A=La\cap C$ and $B=Ca\cap C$, we obtain $A\cap B=\varnothing$.
Since $C$ is a complete graph, every edge between $A$ and $B$ must correspond to the same edge in $t_*$. In particular,
$$
\boxed{|A|\,|B|\le1.}\tag{GLB-cut}
$$

If $Ja\subseteq J$, then $a$ is a one-to-one function on $J$; therefore, $Ja=J$, and the kernel input cannot be mapped into $J$. Suppose there exists $c\in C$ that is sent to $L$.
At this point, $La$ cannot encounter $L$: identical outputs would merge components that are not edges, while different $L$ outputs would include such non-edges as edges in $L$, and these edges are not part of $t_*$. Therefore, $A=La\subseteq C$.
If $|A|=1$, the only possible collision occurs within $L$, and $a$ is injective on $C$; at most two points from $C$ map into $L$, hence $|B|\ge s-2\ge2$. If $|A|=2$, at most one collision occurs within $C$, therefore $|B|\ge(s-1)-2=s-3\ge1$. In both cases, (GLB-cut) is violated.

If $Ja\not\subseteq J$, then it can be inferred from (GLB-leaf) that $a$ must be a corank-one mapping. Moreover, all isolated vertex entrances can only lie at the same endpoint $\ell$ of $L$, while the other endpoint $z$ is the only one lacking an output. Different isolated vertices cannot be mapped to $\ell$ at the same time; therefore, there is exactly one isolated vertex entrance. Consequently, the different outputs corresponding to the kernel inputs are precisely all $s$ vertices of $C$ together with one additional vertex from $J$.
Among them, $A$ and $B$ are disjoint and satisfy $A\cup B=C$.
If $A\ne\varnothing$, then $|A|\in\{1,2\}$.
$|A||B|=|A|(s-|A|)\ge s-1\ge3$,
It also contradicts (GLB-cut). Therefore, $A=\varnothing$, $B=C$, which in turn implies $Ca=C$. In both cases, the true non-empty set $C$ is preserved, which contradicts the property of strongly connectedness.

In the case of a seven-layer, seven-edge branching structure, taking $C=K_4$ and $L=K_2$ yields a complete set of markings for the last layer. Omission: The six edges of $K_4$ are graph-isomorphically equivalent to each other; therefore, "the edge in the seventh layer lies at $K_4$ " represents a single orbit.
$L$ represents another track of the edge in the seventh layer, which is not excluded by this lemma.

**Paper-based classification of hexagonal-heptagonal tight cores.** Under the graph conditions of this branch, $N=5$ requires $\alpha=1$; therefore, the kernel must be the decagonal $K_5$, and it cannot be heptagonal.
If $N=6$, then $\alpha=2$. The complement graph $H$ of the kernel has eight edges and does not contain any triangles. If $H$ contains five cycles, the sixth vertex can at most be connected to two non-adjacent vertices on these cycles; therefore, $|E(H)|\le5+2=7$ is impossible, which constitutes a contradiction. Moreover, a free graph with six vertices and a triangle structure cannot have any longer odd cycles. Thus, $H$ must be a bipartite graph.
When the size on both sides is $1+5$ and at most five-sided, when it reaches $2+4$ and eight-sided, it can only be $K_{2,4}$; when $3+3$ is eight-sided, it can only be $K_{3,3}$ with one side removed.
After taking the complement graph, the kernel has exactly two isomorphism classes:
$$
K_4\sqcup K_2,
\qquad
(K_3\sqcup K_3)+\text{ one connecting edge }.
$$
Both types of $H$ are strongly connected and binary, and the row rank of the vector of endpoint indices of their edges is five:
If each edge $uv$ satisfies $c_u+c_v=0$, then connectivity requires that $c$ on one side be the same, while on the other side it must be the opposite; in this case, the kernel space is exactly one-dimensional.
These edges are precisely the eight largest independent two-point sets of the tight core, and they cover six vertices.
The maximum degree of the original core does not exceed three. Therefore, both categories satisfy the conditions of the original graph.
The first category has two types of edge orbits (edges within the clique and independent edges connecting two distinct points), while the second category has three types (connection edges, edges in a triangle that touch the connected endpoints, and edges in a triangle that do not touch those endpoints).
The last-layer edge within the cluster is excluded by (GLB-cut), and the connecting edges are excluded by the leafless inference rule.
Thus, the classification of "two categories, five orbits, two exclusions, and three non-exclusions" for the six-point row is entirely based on analytic proof and paper-based lemmas.

For the branch $|E(G)|=7$ of the tight edge number of the candidate $G=P_7$ for covering seven layers and four points, there is no non-isolated support $N\le8<n$, hence an isolated vertex exists.
Under the conditions of the original graph kernel $\alpha=N-4$, that the row rank of the maximum independent set index is at least five, that these independent sets cover each vertex, $\Delta\le4$, and that the minimum degree of the kernel is at least one, the isomorphism classes of the kernels of heptagonal graphs and graphs with a specified last-layer edge are classified as follows:

| Number of core points $N$ | classes of kernel isomorphisms of heptagonal graphs | last-layer edge orbit | Direct exclusion for non-leaf cases | Direct exclusion of separated cluster kernels | leaved and still constrained | It is not excluded solely by the entrance lemma in this section. |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 2 | 5 | 1 | 1 | 0 | 3 |
| 7 | 8 | 36 | 0 | 0 | 5 | 36 |
| 8 | 7 | 31 | 0 | 0 | 3 | 31 |
| total amount | 17 | 72 | 1 | 1 | 8 | 70 |

These ten special edge tracks in the last layer all have the property that the degree of both endpoints is at least three.
One of the leafless orbits and one of the separated cluster kernel orbits have been ruled out analytically; the remaining eight leafless orbits satisfy the additional letter mapping constraints of (GLB-leaf), but their feasibility still needs to be determined in conjunction with the conditions of strong image and strongly connectedness. The term “not yet ruled out” refers to these eight constrained orbits. The other sixty-two orbits are not subject to the degree precondition specified in (GLB-leaf).
An orbit here is an isomorphism class of graph cores with a specified seventh-layer edge. The other six distance layers have yet to be assigned.

Starting from compression_fourteen_cores.cpp and adding --edge-orbits, after generating each heptagonal kernel, vertex automorphisms are enumerated to distinguish between two types of markers: those that can be directly excluded and those that are still constrained by the entrance.

    python3 run.py script scripts/problem4/compression_fourteen_cores.cpp 4 --layer 7 --edge-orbits

The total number of graph kernels in the table was also verified by checking whether they were isomorphic to groups generated by independent heptagons covered by four fixed points. The count of orbits was rechecked using an independent C++ edge-isomorphism program.
The classification of the graph kernel for graphs with six or seven vertices is also verified item by item with NetworkX graph atlas.
The five- and six-vertex rows also have the analytic classification above. The seven- and eight-vertex rows still use the finite graph classification.
The logic for direct exclusion includes (GLB-leaf), leafless inference, and (GLB-cut).
Currently, the two**designate the track of the last layer marker** Eliminate from the possible cases; no entire class of automaton kernels or subsequent dynamic exclusions will be affected by this replacement.

**The case of tight edge number.** If $e=h$, then $|K|=|T|=1$; each layer contains exactly one edge. This is specifically applied when considering the four-point cover candidate $h=7,\ e\in\{7,8,9,10\}$ for codimension four and seven, resulting in a budget that is shared by all letters.
$$
 |K|+|T|\le e-5\in\{2,3,4,5\}.
$$
When $e=7$, all original letters can only share the same immediate merging point pair, and all one-step transitions from $G$ to non-edge $G$ edges must occur on the same edge at the seventh layer.
This is a necessary condition that can be directly utilized in the subsequent analysis of graph kernels and the original letter pool.


**A boundary example for the seven-layer tight edge number.** In the nine-state standard Černý, the synchronizing automaton selects a letter that performs a nine-cycle permutation and another letter whose rank is eight, with the only combination being one that merges states 0 and 8. In case $h=7$, $P_7$ represents a seven-edge path consisting of eight vertices, along with an isolated vertex; the permutation letter used in this case directs the isolated vertex to the leaf node of the later layer edge, thus satisfying the tight condition of (GLB-hole). The same accessibility can be achieved for entrances with degree two: by selecting the letters $a=(3,3,2,1)$ and $b=(3,1,0,2)$ for the four-state case, we obtain $P_2=\{\{0,1\},\{1,2\}\}$, where the only isolated vertex is $3$, followed by $T=\{\{1,2\}\}$. For the corank-one letter $a$, it directs the isolated vertex $3$ to the vertex with degree two $1$, and the only missing output $0$ corresponds to another neighboring vertex.
Therefore, the entrance lemma itself does not exclude all 7-edge-4-point short-pair graphs; it still requires a condition for the row exit of slow images.

For the existing 91 class kernels with codimension four and the complete dynamic exclusion in the 10142 domain, the dependence on the original proof remains unchanged.
(GLB) Currently, it is not considered that any of these categories have been eliminated.

**Independently finite control.**`scripts/problem4/check_global_pair_layer_budget.py` exhausts all 66,281 ordered binary transition tables on two through four states. Of these 52,081 synchronize. The program checks 34,152 nonterminal short-pair layers and their first and last layer sets.
The cumulative sum of all letters over the 25992 layers is strictly greater than the maximum value of the corresponding cumulative sums for each individual letter.
In addition, it was verified that for the synchronizing automaton Černý in states five, seven, nine, and eleven, all layers are non-terminating.
The basis for the general proposition is the aforementioned analytic proof; control is merely used to detect implementation or boundary errors.

## Verification sources

- [compression_fourteen_cores.cpp](../scripts/problem4/compression_fourteen_cores.cpp)
- [check_global_pair_layer_budget.py](../scripts/problem4/check_global_pair_layer_budget.py)
