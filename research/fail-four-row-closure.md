---
id: F-FOUR-ROW-CLOSURE
status: proved
statement: "Take a clique on 0,4,5,6 with leaves i attached to i+3 for i=1,2,3 and optional isolates J. Let A=J∪{1,2,3} and M=A∪{0}. The map [4,5,1,3,0,1,3] fixing J sends A and each (A∖{i})∪{i+3} to independent sets of size |A|, yet M maps to a set inducing two edges."
requires: [T-DISJOINT-HOLES]
---

# The four-row obstruction with a common hole

[Route](main-short-pairs.md) · Uses [T-DISJOINT-HOLES](thm-disjoint-holes.md)

<a id="problem4-common-hole-four-row-obstacle"></a>
**Local obstruction and necessary layers.** For three exchanges with a common deleted point, one remaining model has $K_4$ on $v,u_1,u_2,u_3$, one private leaf $w_i$ at each $u_i$ and isolates $J$. Put $M=\{v,w_1,w_2,w_3\}\cup J$, $A=M\setminus\{v\}$ and $C_i=(A\setminus\{w_i\})\cup\{u_i\}$. Knowing only that the four rows of $D=\{A,C_1,C_2,C_3\}$ are safe at the later layer does not imply the single-edge $\alpha$-image classification based on two deletions of $M$. Label $v=0$, $w_i=1,2,3$, $u_i=4,5,6$, and take

$$
 g=(4,5,1,3,0,1,3),\qquad g|_J=\mathrm{id}.
$$

The only kernel pairs of this local map are $25,36$. Its corank is two and

$$
 Ag=C_2,\quad C_1g=M\setminus w_2,\quad C_2g=C_3g=C_2.
$$

All four rows map to $G$-independent rows, with exactly one exit from $D$. Yet $u_1g=v$ and $Mg$ induces a two-edge star with edges $u_1u_2,u_1w_1$. The map refutes a shortcut using only single-letter entry or single-edge containers in this four-row branch. It gives neither a realized short-pair graph nor a counterexample to the upper bound.

If a synchronizing automaton contains this letter and $P_7$ consists of exactly this nine-edge core and $J$, further layer constraints follow. Under $g$ the nonedge $02$ goes to the $G$-edge $14$ and the nonedge $01$ to $45$, forcing both into layer seven exactly. The two pairs $25,36$ already belong to $P_1$. Strict growth of synchronizing short-pair layers forces the following distribution among the nine edges.

$$
 P_1=\{25,36\},\quad
 P_6\setminus P_5=\{05\},\quad
 P_7\setminus P_6=\{14,45\}.
$$

Indeed the two kernel pairs, at least one edge in each of the five intermediate layers and at least two in the last layer exhaust the nine edges. Each of $P_2,\ldots,P_5$ adds one of $04,06,46,56$. Since $14$ maps to $05$ under $g$, the distance of $05$ is at least six, making it exactly the layer-six edge. These necessary layers alone leave joint supply unresolved. [Shortest merge paths](lem-pair-geodesic.md) for a family of pairs give an analytic exclusion of this four-row orbit in the [general common-hole theorem](thm-common-hole.md).
