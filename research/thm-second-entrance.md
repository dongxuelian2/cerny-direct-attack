---
id: T-SECOND-ENTRANCE
status: computer-assisted
statement: "For the same (13,9,1) candidate both first and second common entrances B,C have size at most two."
requires: [T-FIRST-ENTRANCE]
---

# Excluding a three-point second entrance over arbitrary alphabets

[Route](main-entrances.md) · Uses [T-FIRST-ENTRANCE](thm-first-entrance.md)

<a id="problem4-second-entrance-three-reduction"></a>

**Paper-based derivation and complete exclusion of finite tight cores; 2026-10-13.** In this section, it is still assumed that the synchronizing automaton is strongly connected, and $n=13$, $|S|=9$, $\operatorname{ac}(S,\{a\})=12$ hold; the alphabet can be any finite set.
The first and second common entrances are denoted as $B,C$. In the previous section, it was proven that $|B|\le2$ holds; moreover, $|C|\le3$ also satisfies the condition.
This section further demonstrates that:

$$
\boxed{|B|\le2,\qquad |C|\le2.}                      \tag{SE1}
$$

First, exclude the $|B|=1$ branch as well as the $|C|=3$ branch corresponding to the three-point cover path. The remaining candidates must all belong to the two-point cover path, and the short-pair graph must consist exactly of a triangle plus two leaf nodes.

$$
C=\{u,v,w\},\quad B=\{u,x\},\quad
E(P_3)=\{uv,uw,vw,ux,vy\}.                           \tag{SE2}
$$

The eight states omitted here are all isolated vertices of $P_3$. Finally, by using the necessary transitions within this kernel and $\tau(P_6)=3$, it is also excluded. Both vertex cover number approaches have been fully implemented, but the entrance points at positions one and two remain open.

## Even with multiple protected states, it is still not possible to have three first entrances at the same time.

First, prove a slightly more general conclusion. Assume $n=13$, $|S|=9$, $c(S)\ge12$ remain unchanged, and instead take the independent set $A\subset S$, where $1\le r=|A|\le5$ is also included; further assume $\operatorname{ac}(S,A)=t=13-r$. Then its common first entrance $B_A$ satisfies

$$
|B_A|\le2.                                           \tag{SE3}
$$

Here, $c(S)\ge12$ must be retained simultaneously; it is not possible to draw conclusions about the short-pair graph based solely on the shorter $\operatorname{ac}(S,A)=13-r$.

[General First Entrance Lemma](lem-entry-fibre.md#problem4-entry-fiber-flag) is applicable because $g=9-r\ge4$: the preimage of each protected output is either a protected single point or a common $B_A\subset Q\setminus A$.
$B_A$ Every image within depth $t-2$ contains exactly one such point. The proof for the second entrance can also be generalized:
For any given letter, let $D=\ell^{-1}(B_A)$; then $D$ appears exactly once at depth $t-3$.
If $D$ contains the protected state $p$, it can only be equal to $\{p\}$; otherwise, none of the other states can be reached from it. However, every state can be reached from $S$ within four steps, as well as from $t-3\ge5$.

There must exist an external preimage $C_A\ne B_A$. Otherwise, all preimages of letter pairs $A\cup B_A$ would be contained within $A\cup B_A$, and their non-empty complements would never be able to enter this set, which contradicts the property of strongly connectedness.
Let $V_i$ denote the linear span of the actual trajectory rows. The equality flag indicates $\dim V_{t-3}=t-2$; therefore, its null space has dimension $r+2$ and contains

$$
h_p=9e_p-\mathbf1\ (p\in A),\qquad
h_{B_A}=9\chi_{B_A}-\mathbf1,\qquad
h_{C_A}=9\chi_{C_A}-\mathbf1.
$$

After being restricted to $O=Q\setminus A$, the $r-1$ differences in protected coordinates disappear, and the spatial dimension is at most three.
Its base set is $\mathbf1_O,\chi_{B_A},\chi_{C_A}$: both entrances intersect precisely with $S$, and $g\ge4$ excludes the degenerate cases of the empty set, the universal set, and their complements. Strongly connectedness and reachability in four steps also rule out true inclusion.
If two entrances intersect, the boolean vectors in this three-dimensional space can only be the empty set, the universal set, the two entrances themselves, and their complements.
If they do not intersect, then they are the union of three non-empty sets. The complement set intersects with $S$ at at least two points; therefore, the external preimage of the count can only be $B_A,C_A$. Thus, every letter satisfies this condition.

$$
\ell^{-1}(B_A)\in\{\{p\}:p\in A\}\cup\{B_A,C_A\}.     \tag{SE4}
$$

Now, let us examine each dependency in the proof of the first entrance at point 3 in the previous section. The first entrance corresponds to group $P_1$, so there are at most three dependencies.
If $|B_A|=3$ and $P_1$ indeed form this triangle, then the proof using the three-state quotient of (EF3) still holds.
Before protecting a single point, only constant transitions are allowed, and all protected points belong to the fixed external part of (EF4).
The path of at most two steps in $\dim\mathcal A_2=2$ and its proof are still valid.
The counting depth at the second entrance is at least five, which is sufficient to support all the short paths within it. Therefore, $C_A$ must still be a set of two distinct points that does not intersect with $B_A$, and the issue of two-point cover routes remains contradictory as before.

The three-point coverage route only uses the entrance letter to merge $B_A$ into an isolated vertex $P_3$, without considering the size of the protected set. Each $p\in A$ must be contained within depth $t-1\ge7$; according to the distance-reaching lemma and $c(S)\ge12$, it remains isolated in $P_7$. The analytic proof involving the exclusion of three-leaf triangles and the complete exhaustive enumeration of the three five-point tight cores remain applicable as before. This demonstrates that (SE3) can be proved without the need to expand the computational domain.

Now let’s return to the original single protected state $a$. If $B=\{b\}$ is chosen, then all images with a depth of at most ten will contain $a,b$ without any compression occurring. A general upper bound can be established in this case.

$$
11\le\operatorname{ac}(S,\{a,b\})\le13-2=11.
$$

The common external first entrance of this dual protected set is precisely the original $C$: the pre-image of $a$ is generated only using $a,b$, the pre-image of $b$ is generated only using $a,b,C$, and at least one letter is generated using $C$.
Applying (SE3) yields $|C|\le2$ in this case.

## Exclusion of 3-point cover by using the first entrance at point 2 and the second entrance at point 3

Let $|B|=2,|C|=3$, $B$ be edges of $P_1$, and $C$, $P_2$ be a triangle.
The two sets are not subsets of each other; therefore, $|P_2|\ge4$ and $|P_3|\ge5$ ...
If $\tau(P_3)=3$, then among the twelve possible shapes, only ID 0, 2, 4, 5, and 10 are feasible.
$K_4$ of ID 0 has been excluded; for the remaining four tight cores, the same single-step and precise distance reduction methods used in the previous section are applied.

Let the kernel be $H$, $h=|H|$, and the isolated set be $J$; the independent set $(h-3)$- with the maximum independent set as its kernel is unioned with $J$. For each letter, it is still necessary to ensure that at least three members of different independent sets are in a safe state.
The number of isolated inputs entering the tight core satisfies $0\le k\le h-3$; therefore, the complete single-step domain consists of $h+k$ inputs and outputs. For the case of six points ID 10, $k=3$ must be included.
The core kernel blocks form the clusters of the graph, with a corank at most equal to two; all isolated inputs correspond to single-point kernel blocks.

Here, the three requirements for the entrance are replaced by: There exists the same set $(B,C)$ that satisfies

1. A certain letter happens to use $B$ as a complete preimage that is output isolately;
2. The preimage of $B$ of a certain letter is exactly $C$.

These two letters can be different. Enumerate each core edge $B$ and each core triangle $C$ that does not contain $B$.
The markers must originate from the same actual representative mapping of the signature. The markers and arrows within the signature are combined using the union operation, which merely expands the compatible set.
The set exit distance, edge merging distance, and the common factors contributing to their decrease are still subject to the comprehensive verification outlined in (EX).

| original ID | legal representative mapping | safe mapping | number of signatures | joint distance vector | The quotient graph remains strongly connected after the process. |
|---|---:|---:|---:|---:|---:|
| 2 | 26520 | 1236 | 690 | 0 | 0 |
| 4 | 32760 | 746 | 438 | 12 | 10 |
| 5 | 32760 | 522 | 354 | 0 | 0 |
| 10 | 1186920 | 4596 | 600 | 0 | 0 |

In ID 4, the only remaining available option is $B=04,C=234$. These ten surviving vectors of the quotient graphs represent relaxation solutions of the necessary conditions, but they are not instances of automata: they fail to distinguish $a$, which is protected by all the letters together.

To satisfy this condition, fix $a=5$ and denote the remaining isolated vertices as $J'$. Every letter satisfies this requirement.

$$
\ell^{-1}(a)\in\{\{a\},04\},\qquad
\ell^{-1}(04)\in\{\{a\},04,234\}.                     \tag{SE5}
$$

$J'$ inputs cannot be mapped to $a$. Suppose exactly $k\le2$ of these inputs are mapped into the kernel; then the remaining inputs have a one-to-one correspondence within $J'$, leaving exactly $k$ unused $J'$ outputs. Thus, a complete single step corresponds to $5+1+k$ entities: five core vertices, the fixed $a$, and $k$ anonymous inputs and outputs.
Only the inputs and outputs corresponding to these $k$ isolated vertices are renamed separately, while the cross-letter identity of $a$ is retained.
Taking the union of all compatible arrows on the quotient graph $H\cup\{a,j'\}$ still results in a projection that contains the states of the original graph.

When filtered through (SE5), this domain results in 1980 mappings, among which 148 of them are safe for at least three sets, yielding 110 signatures. Despite the complete distance check, there are still twelve joint vectors, but none of them are strongly connected: ten of them maintain $H\cup\{a\}$, and the other two maintain $\{0,1,2,3,a\}$. Both sets are non-empty proper closed sets.

`problem4_p3_entry.cpp --two-three` reconstructs all these domains in one run. Independent enumeration of all functions compares each signature, both entrance flags and the union of arrows. The five-point coarse domains have 873,324 maps each, the six-point coarse domain has $6^6+7^7+8^8+9^9=405067904$, and the explicit $a$ domain has $6^6+7^7+8^8=17647415$. A separate Cartesian-product enumeration and reverse BFS recompute distances. Forward BFS from each quotient vertex checks strong connectivity. All counts agree with the recursive enumeration.
Manual positive and negative control is also performed to verify whether the entrance and transmission belong to the same group $(B,C)$.
Thus, all $|C|=3$ branches that cover these three routes are excluded.

## Two-point coverage: Analytic proof for the exclusion of rhombuses

If $\tau(P_3)=2$ and $B$ are to intersect with $C$ at exactly one point, then at least three covered states are required to ensure no intersection occurs.
Writing $B=\{u,x\}$, $C=\{u,v,w\}$.
For a two-point cover, two points are selected from a triangle, and the degree of each point is at most three; hence $|P_3|\le5$.
Strictly increasing edges are given.

$$
E(P_2)=\{ux,uv,uw,vw\},\qquad |P_3|=5.                \tag{SE6}
$$

In the table of thirteen shapes, only the T2 diamond and the T5 triangle along with two leaves remain.
For each letter, let $D_\ell=\ell^{-1}(C)$. It appears exactly once within depth eight, and it forms a clique with $P_3$; by appending the two letters following $C\to B\to a$ to this letter, the entire group can be merged.
No $D_\ell$ can truly contain or be truly contained within $B,C$; otherwise, the states in the difference set would not appear within depth eight, which contradicts the claim that it can be reached in four steps.

In a rhombus, let the fifth side be $xv$. Apart from $B,C$ and the isolated single vertex, the only possible value for $D_\ell$ is $\{x,v\}$: the other triangle contains $B$, and all its other sides are properly contained within $B$ or $C$.
However, if $\{x,v\}$ is also a countable set, and the index coordinates of each short image satisfy

$$
z_u+z_x=1,\quad z_u+z_v+z_w=1,\quad z_x+z_v=1.
$$

Thus, $z_v=z_u$ and $z_w=1-2z_u$; the Boolean coordinates force $z_u=z_v=0$, which contradicts the concept of reachability.
Therefore, for all letters, $\ell^{-1}(C)$ can only be $B,C$ or some isolated vertex.

Note $B\cap C=\{u\}$; therefore

$$
\ell^{-1}(u)=\ell^{-1}(B)\cap\ell^{-1}(C).             \tag{SE7}
$$

The first item belongs to $\{\{a\},B,C\}$. When the two items are different, their intersection is either the empty set or $\{u\}$.
When the two items are identical, among the four outputs of $B\cup C$, only $u$ is possible; the other three outputs are all absent, which contradicts the requirement that the rank must be at least eleven. Therefore, each letter satisfies $\ell^{-1}(u)\subseteq\{u\}$, and it is impossible for the external state to reach $u$, which is in conflict with the property of being strongly connected.
This completely rules out the possibility of a rhombus, so no program is required.

## Analytic proof excluding the case of a triangle with two additional leaves

In T5, the fifth edge can only be another leaf edge $vy$, resulting in (SE2). The same argument based on clique counting can also be used to prove this.

$$
\ell^{-1}(C)\in\{B,C,\{v,y\}\}\cup\{\{j\}:j\in J\}. \tag{SE8}
$$

The single point $y$ is also not allowed: if it must be included within depth eight, then the distance-reaching lemma would make it isolated in $P_7$, resulting in a contradiction with edge $vy$. If no letter uses $D=\{v,y\}$, the argument above regarding (SE7) would again rule out strongly connectedness. Furthermore, for an external state to enter $u$, there must be a letter $L$ that simultaneously satisfies $L^{-1}(B)=C$ and $L^{-1}(C)=D$. It must have

$$
aL=a,\qquad uL=wL=x,\qquad vL=u,\qquad yL=v.           \tag{SE9}
$$

The first three items can be directly obtained from the intersection of the pre-images and the classification of the pre-images of $a$. Initially, $yL$ can be either $v$ or $w$.
If $w$ and $vy$ are projected through $L$ and then immediately merged with $uw$, they will belong to $P_2$, which contradicts (SE6).
Therefore, $yL=v$. According to $P_1\subset P_2$, the only possible non-single-point kernel block is $\{u,w\}$; thus, the rank of $L$ is exactly twelve, and the only output that is missing is $w$.

The only preimage of $y$ that can be obtained is either $x$ or some $j\in J$. If it were $x$, then $L^{-1}(D)=\{x,y\}$ would necessarily appear exactly once at depth seven; however, any short image that contains $w$ would also contain $x,y$ according to a certain counting condition related to $B,C,D$, which leads to a contradiction. Therefore, there exists some $j\in J\setminus\{a\}$ that satisfies $jL=y$, as well as $xL\in J$.

Now, follow this direction**actual letter** $L$ Continue to take the preimage. Given $vy\in P_3$, it follows that $yj\in P_4$. Let $k$ be the unique preimage of $j$, then $jk\in P_5$, and $k$ can only be one of the points in $x$ or $J\setminus\{a,j\}$.

If $k\in J$, and further assume that $l$ is the unique preimage of $k$, then $kl\in P_6$.
$l$ can only be either $x$ or another isolated vertex that is different from $a,j,k$. Therefore, $P_6$ includes

$$
uv,uw,vw,ux,vy,yj,jk,kl.                              \tag{SE10}
$$

The vertex cover number of this graph is at least four. If a three-point cover is used, it must contain at least two of the vertices in the triangle.
If these two points are $u,v$, then the remaining non-intersecting edge $yj,kl$ still requires two more points; if they are $u,w$, then edge $vy,kl$ still requires two more points; if they are $v,w$, then edge $ux,jk$ still requires two more points.
If all three points of the triangle are selected, the edge $yj$ is not covered. Whether $l=x$ is a new isolated vertex or not, this situation leads to a contradiction, which violates the already proven property of $\tau(P_6)=3$.

Therefore, it is necessary to have $k=x$, that is, $xL=j$. At this point, $P_5$ already contains the five cycles $u\! -\! x\! -\! j\! -\! y\! -\! v\! -\! u$, as well as the vertex $w$ that is adjacent to $u,v$.
The only independent set of three elements in this six-subgraph is $\{w,x,y\}$: when $w$ is not selected, at most two elements can be chosen from the five cycles;
After selecting $w$, only two more points can be chosen from path $x-j-y$, and the only option left is $x,y$.

Since $P_6$ contains an independent set of ten elements, and all such sets are also independent in $P_5$, the uniqueness mentioned above forces it that the independent sets of ten elements in $P_5$ and $P_6$ can only be

$$
R=Q\setminus\{u,v,j\}.
$$

For any letters $\ell$ and $R\ell$, there are still ten possible combinations, and they are independent of $P_5$; otherwise, there would already exist a pair in $R$ that could be combined within at most six steps. Thus, the uniqueness property holds for $R\ell=R$ and applies to all letters.
This set of size ten can never be compressed, which contradicts the concept of synchronization. T5 has also been completely ruled out through analytic proof.
As a small check, the five-cycle with an attached triangle on six vertices has a unique maximum independent triple. Both graphs of (SE10), with $l=x$ and $l\in J$, have cover number four. The check enumerates vertex subsets of just these three graphs. The general argument is given above.

**Current boundary.** Thus, all possible second entrances for any finite alphabet with three elements are excluded, and (SE1) is proven.
The last two steps for the two-point coverage route involve analytic proof; the final step for the three-point coverage route consists of computational assistance using a complete finite field to eliminate possible cases. The remaining combinations of entrance sizes are $(1,1),(1,2),(2,1),(2,2)$.
None of them have been completely ruled out, and no instances with a value of twelve have been constructed; the two extreme values still lie within the range $[11,12]$.

```sh
python3 run.py script scripts/problem4/upper_bound/problem4_p3_entry.cpp --two-three --threads 4
```

## Verification sources

- [problem4_p3_entry.cpp](../scripts/problem4/upper_bound/problem4_p3_entry.cpp)
