---
id: F-NONEDGE-ORBITS
status: proved
statement: "Let G be the clique on 0,4,5,6 with leaves i attached to i+3 for i=1,2,3. With f=[1,0,2,3,1,1,6] and g=[5,2,1,3,2,0,6], only 04,05,14,45 can ever merge. All nonedges stay unmerged, yet G≠P₇. Starting at {2,3,4}, the numbers of images through depths 1,2,3 are 2,3,4."
requires: [D-SHORT-PAIRS]
---

# Nonedge preservation without realizability

[Route](main-short-pairs.md) · Uses [D-SHORT-PAIRS](def-short-pairs.md)

**Two-letter negative control.** In the common-hole model with $k=3$, $J$ empty and labels $v=0,w_i=i,u_i=i+3$, take $f=(1,0,2,3,1,1,6)$ and $g=(5,2,1,3,2,0,6)$, with $S=C_1$. The three successive actual prefix families are exactly $\{A,C_1\}$, $\{A,B_1,C_1\}$ and $\{A,B_1,C_1,C_2\}$. The 17 pairs other than $04,05,14,45$ form a forward-closed family under $f,g$ without mergers. They contain all nonedges of $G$. Every mixed word in the two known letters respects these protections.

The four immediate kernel pairs already violate the nine-edge, seven-layer budget $|P_1|\le3$. The 17 pairs include $p_j,p_r$, so these never merge. Hence this example cannot realize $P_7=G$ in a synchronizing automaton. [CHT3](thm-star-boundary.md) bypasses the local obstruction by applying [PGC-leaf](lem-leaf-anchor.md) to finite shortest merge paths for actual edges of $G$.
