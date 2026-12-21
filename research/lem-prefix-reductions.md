---
id: L-PREFIX-REDUCTIONS
status: proved
statement: "For a synchronizing DFA with |S|≥2, a plateau R_d=R_{d+1} before compression is impossible. Applying this with the stated Johnson and support conditions discharges the listed local closure steps."
requires: [L-PREFIX-CAPACITY, L-PREFIX-TARGET, L-ROW-SEPARATION, L-RESET-SUPPORT, T-JOHNSON-BOUNDARY, L-JOHNSON-COMPONENT]
---

# Which local arguments follow from the general lemmas?

[Route](main-short-pairs.md) · Uses [L-PREFIX-CAPACITY](lem-prefix-capacity.md), [L-PREFIX-TARGET](lem-prefix-target.md), [L-ROW-SEPARATION](lem-row-separation.md), [L-RESET-SUPPORT](lem-reset-support.md), [T-JOHNSON-BOUNDARY](thm-johnson-boundary.md), [L-JOHNSON-COMPONENT](lem-johnson-component.md)

<a id="problem4-proof-structure-compression"></a>

The following local proofs follow from common lemmas without changing the original coverage. The initial set need not be reachable. Keep the strong connectivity, synchronization, isolate and original-length hypotheses in each theorem.

| Case | Argument replaced | Sufficient inputs and cost |
| --- | --- | --- |
| [Two exceptions (TEC)](thm-two-exceptions.md) | One-edge image classification, singleton support closure and two-set orbit | Without a singleton use [ECC](lem-exception-containers.md) with $t\le2\le h$. With one use [pointwise closure](lem-support-closure.md) and $\tau\ge3$. |
| [Three exceptions (THC)](thm-three-exceptions.md) | Two singletons, pointwise additions and the special four-container kernel | ECC, pointwise closure and [ECK](lem-far-exceptions.md) with $E=1$, $h\ge4$, $\tau\ge4$ |
| [Disjoint exchange holes (DEH)](thm-disjoint-holes.md) | Exits from $M$ and the two selected centres | Four-row Johnson path and [JEB](thm-johnson-boundary.md) at $H=h+1,t=4$ |
| [Common hole with two private deletions (CHD)](thm-two-deletions.md) | Sparse images of $M$, two orientations of the extra point and local double exit | The same four-row path and JEB with $k\ge3,H=h+1,t=4$ |
| [Three rows with a private deletion (CHB)](thm-private-deletion.md) | Letter actions and support closure for each of three $R_1$ choices | [Connectivity](lem-johnson-component.md) forces $C_j\in R_1$. Apply [JPB](lem-johnson-prefix.md) with $H=h+2$. |
| [One deletion from a doubleton maximum part (DTR-one)](thm-isolate-deletion.md) | First and last layer budget, full isolate entrance normal form and omitted labels | Connectivity forces $B\in R_1$. Use [IC-cap](lem-intersection-capacity.md) on $I$, then [SUP](lem-support.md). Retain corank $\le2$. |
| [Common hole (CHZ, CHU)](thm-common-hole.md) | Two dangerous orientations and their return rows | Co-occurrence of the common deleted point $x$ and [PFX-hit](lem-prefix-capacity.md) with $d=\ell=1,b=h+2$ |
| DTE entrance and TEA-targets | Global output capacity and the extra output of external inputs | IC-cap and IC-eq after obtaining actual row returns in both cases |
| [Actual doubleton anchors (DTA-anchors)](lem-double-anchors.md) | Letterwise cases with $B$ or $X_a$ missing | [Single-target entry](lem-prefix-target.md) and connectivity. If $X_a\notin R_2$, then $B\in R_1$. |
| Doubleton $a/b$ entrance | Separate images of both core endpoints and the deletion hole | [JMAP](lem-johnson-map.md) on the differing points and the unique Johnson neighbour of $B$ |
| Doubleton two-target return | Recovering images of $z,a,b$ and mixed kernels point by point at maximum-set exit | [Fibre separation and two-target folding](lem-row-separation.md) preserve $\{B,X_a\}$. Charge two steps for $gf$. |
| Doubleton with two core entrances | Matching kernel, terminal two-edge star and letterwise fixed point $r$ | First prove $Jf\subseteq M$. The double entrance gives actual anchors $B,X_a$, so the same folding argument applies. |
| Ordinary letters in the triangle case | Four-edge second-layer budget and two prior kernel constraints | Separation on a larger independent set in the union and the actual $R_1$. Charge $fg,gf,fgg$ at their original lengths, at most three. |
| [Three rows with only deletion $A$ (CHA)](thm-star-three-rows.md) | Nine-edge budget, layer-six and layer-seven distances, private-edge paths | $R_3$ must supply $B_x$. Two fast containers and protection of $M$ give at most five letters from $S=A$ and three from $S=C_i$. |
| Doubleton with four petals (DTE) | Triangle saturation at $P_1$, two ordinary letter types, unique second layer and five-pair closure | $ff$ fixes the extra output and $X_a\in R_1$. Apply [RSP-ordinary](lem-reset-support.md) to close $\{b,r\}$, then SUP. |
| Doubleton $U$ entrance | Joint first-layer triangle and last-layer two-edge star budget | Complete the family of four or five rows. A four-point kernel or RSP and $gg$ rule out an external exit. |
| [Common-hole three-row boundary (CHT3)](thm-star-boundary.md) | Supply of $Af=B_i$, four-edge saturation of $P_2$, exclusion of an immediate kernel at $u_r$, successors of two private edges | Actual $C_i\in R_1$ fixes the unique dangerous leaf. [PGC-leaf](lem-leaf-anchor.md) brings all three private edges within three steps. |
| Three corresponding private leaf points (CHT2) | Separate containment of two shortest paths in $H_i$ | [PGC](lem-pair-geodesic.md) only needs closure inside $P_{h-1}$. Exits at distance $h$ already prevent descent. |
| Centre entrance in the $D$ family | Counting first, intermediate and last layers separately for each $k$ | Use the general first and last layer bound for joint short words, then singleton PGC for the protected pair. Keep CHH. |

**Common dependencies.** Both four-row paths use the letterwise double-exit consequence of JPB. CHB is independent of the early star and of CHL. The complete CHL classification remains useful in the star action table. In DTR-one, image capacity of $I=J\setminus\{z\}$ first prevents $I$ entering the core. The actual anchor $B$ then fixes the identity of the omitted isolate. The original four safe rows and numerical budgets remain valid. Actual prefixes and protected reset support replace DTR-budget in ruling out entry into $U$.

PFX-hit also covers the high-multiplicity exit steps in CH4, CHT3, the three-row case with only $A$, and the triangular path. Connectivity places the isolated row of a disconnected later layer in $R_1$. For a single target, $R_{2|v|}$ determines the actual $Sv$ and $Av$, charging $v$ in full. IC-eq determines the extra point of the fourth petal row and the output of $u_m$ at a triangle entrance. The doubleton $a/b$ cases use the same leaf adjacency.

**Doubleton returns.** The two fibres of an actual entrance $f$ exclude every original letter fixing $X_a$ but moving $B$, bypassing the state normal forms for individual maximum-set exits. A double entrance first maps an actual $X$ row to $B$ and then maps $B$ to $X_a$. Folding applies before any matching-kernel exclusion. The single-entrance restriction is a consequence of the final upper bound. The main chain is [DTR-core-entry](lem-double-entry.md) → [DTA-anchors](lem-double-anchors.md) → [two-target folding](lem-row-separation.md) → [DTA-bound](thm-double-core.md). Anchors, folding and the $U$ entrance all bypass the first and last layer budget.

**Triangle returns.** It suffices that $M\subseteq A_0\cup C_0$ is independent and has size $s+1$, even if the union is larger. This separates the common images of two $s$-rows. The entrance fixes $A_0,C_p$ and maps $C_0$ to $C_p$. If an ordinary letter moves $A_0$, the actual first layer and the words $fg,gf,fgg$ compress $M$. The four-edge second-layer budget and both kernel constraints become additional information.

**Common hole.** With $A$ as the only deletion, $R_3$ supplies $C_jt=B_x$. The two-step compression of two $L^v$ containers excludes the corresponding exits from $M$. The remaining actions require tracking only $\{v,u_r\}$ outside $A$. This replaces the nine-edge budget, exact private-edge levels and path closure in the final step. Strong connectivity enters earlier in the double-exit reduction for the $D$ family.

**Four petals.** Protect nonedges between isolates and external points. Capacity equality and $ff$ make every entrance permute $\{b,r\}$. With $X_a\in R_1$ actual, $fgf$ detects any ordinary letter sending an external point out. Triangle saturation at $P_1$ and the five-pair descent remain independent controls. RSP-entry uses $gf$ to prevent entry into the reset block, then RSP-ordinary propagates external support by $fgf$. At a $U$ entrance this closes $\{b,r\}$. Two steps $gg$ rule out the last possible entry into the isolate hole. In the five-row case a four-point kernel contradicts corank two. The unique maximum completes the four displayed safe rows to a four- or five-row family without strengthening the hypotheses.

**Three-row boundary.** Take actual $S=C_i$. The image of $A$ is $A$ or $B_i$. In the latter case only $w_i$ can enter $v$. The other private leaves always map into $A$. An immediately merged $p_i$ needs no leaf condition, and PGC-leaf closes the remaining private edges. This removes four-edge saturation at $P_2$ and the kernel restriction at $u_r$. PGC itself only needs successors in $P_{h-1}$, since an exit of distance $h$ cannot decrease the distance. Hence CHT2 follows directly on a two-pair family. For a centre entrance in the $D$ family the general first and last layer count still applies, with its final protected pair handled by singleton PGC.

**Dependency order.** ECC and pointwise closure imply TEC. ECC, pointwise closure and ECK imply THC. The kernel and the three $L_\beta$ images in ECK have an independent general proof, charging $ggk$ and at most $E+3$ letters to leave a container. Thus the argument for ECK is independent of THC.

**Limits of the substitutions.** With only $A$ among the deletion rows of $M$, the external $B_x$ is Johnson-adjacent to $A$. This violates JPB condition 2. Supply at the actual third layer bypasses the obstruction. A centre entrance in the $D$-family double-exit proof still needs a budget. The swapping orientation of triangle entry still requires a safety test on an external row. Other compatibilities between entrances still lack short container witnesses.

The $D$-family double-exit theorem assumes no actual prefix, so a return argument requiring $R_1$ or $R_3$ cannot be applied directly. Its centre entrance sends the leaf of the one private edge without immediate merger to the centre, violating PGC-leaf. The other $k-1$ private kernel pairs and two terminal edges still require one joint estimate. Full support and equality in the capacity bound are covered by the common corollaries.

The doubleton $b$ entrance interchanges $B$ and $X_a$ and folds all other actual rows onto $B$. Fibre separation uses $R_2$, protection of $M$ in the union and the two-letter cost of $gf$. A legal triangle entrance instead fixes $A_0,C_p$ and merges $C_0$ into $C_p$. Use an independent set in the union and two actual $R_1$ rows. Without the actual $R_1$, a moving corank-two letter and an entrance can preserve the pair orbits of all nonedges of $G$. This remains a negative control for the two kernel restrictions on a single letter. Restoring the true first layer gives compression. See the [five shapes](def-triangle-holes.md#problem4-triangle-exchange-classification) for the two remaining triangular cases. These are specific limitations of the current criteria.
