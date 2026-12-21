---
id: T-STAR-BOUNDARY
status: proved
statement: "For the synchronizing common-hole graph at k=3,h≥7, independence of A,B_i,C_i in P_{h+2} suffices for c(S)≤h+4 for all (|M|−1)-sets."
requires: [L-STAR-GEODESICS, L-LEAF-ANCHOR, L-PREFIX-CAPACITY]
---

# Excluding the three-row boundary

[Route](main-short-pairs.md) · Uses [L-STAR-GEODESICS](lem-star-geodesics.md), [L-LEAF-ANCHOR](lem-leaf-anchor.md), [L-PREFIX-CAPACITY](lem-prefix-capacity.md)

<a id="problem4-common-hole-three-row-boundary"></a>
**Three-row boundary.** In the [common-hole star](lem-star-geodesics.md) with $k=3,h\ge7$, independence of $A,B_i,C_i$ in $P_{h+2}$ already implies for every $(\alpha-1)$-set $S$ that

$$
 \boxed{c(S)\le h+4.}                                  \tag{CHT3}
$$

Suppose $c(S)\ge h+5$. The cumulative actual family $R_3$ has at least four rows, all independent in $P_{h+1}$. If all three $C$ rows are safe, the general exclusion in the three-point lemma applies. Otherwise exactly one other $C_j$ is safe. Write $r$ for the third index and put

$$
 E=\{A,B_i,C_i\},\qquad F=E\cup\{C_j\}.
$$

Here $F$ is the full $P_{h+1}$-safe family. If $C_j$ were independent also in $P_{h+2}$, the two full families would agree and $F$ would be closed under every letter, against synchronization. Thus the full $P_{h+2}$-safe family is $E$, $c(C_j)=h+2$, $R_2=E$ and $R_3=F$. Exactly two rows occur in $R_1$, since otherwise $E$ would already be letter-closed.

By the three-point lemma only $M,L_j^v$ occur as images of $M$. Synchronization supplies some $g$ reaching $L_j^v$. The table gives $(Ag,B_i g)=(A,C_j)$ or $(C_j,A)$, and $C_i g$ can only be $A$ or $C_j$. If $C_i g=C_j$, at least two rows of $E$ map to $C_j$. Then [PFX-hit](lem-prefix-capacity.md) with $d=\ell=1,b=h+2$ gives an immediate contradiction. Thus $C_i g=A$. The second orientation forces $R_1=\{B_i,C_i\}$, but $g$ maps both to $A$, against $Sg\in R_1$. Every exit from $M$ therefore has the first orientation and

$$
 R_1=\{A,C_i\},\qquad vg=u_j,\quad w_i g=u_i g=w_j.
                                                               \tag{CHT-g}
$$

If $S=A$, the table and the restriction to $R_1$ force $Af=A$ for every letter, contradicting synchronization. Thus $S=C_i$.

**Only the dangerous leaf needs separate tracking.** Take any original letter $a$. For $Ma=M$, the row $Aa=M\setminus\{va\}\in E$ is $A$ or $B_i$. For $Ma=L_j^v$ we already know $Aa=A$. If $Aa=A$, every leaf maps into $A$. If $Aa=B_i$, both candidates for $C_i a\in R_1$ avoid $v$. Since $C_i$ contains $A\setminus\{w_i\}$, only $w_i$ can map to $v$. Other leaves still map into $A$. Thus

$$
             w_ta\in A\quad(t\ne i),\qquad p_i\in P_1.
                                                            \tag{CHT-leaf}
$$

The second assertion follows from $w_i g=u_i g$ in (CHT-g). Apply [PGC-leaf](lem-leaf-anchor.md) to all three private edges, obtaining $d(p_t)\le3$. Yet every exit $g$ with $Mg=L_j^v$ places $p_j$ in $Mg$. Independence of $M$ in $P_h$ forces $d(p_j)\ge h$, and $p_j\in G$ gives equality. This contradicts $h\ge7$ and proves (CHT3). The proof needs no choice of a supplier for $Af=B_i$, saturation by four $P_2$-edges, ban on immediate kernels incident with $u_r$ or separate analysis of distance successors of two private edges.

**Independent leaf-anchor control.** For zero and one isolate and the two derived images of $M$, `commonhole_exit.cpp` keeps all one-step protections of $G$-nonedges, safety of $F$ and the actual $R_1,R_2,R_3$ identities. It obtains 130 and 360 maps respectively. All 162 successors of private edges in $G$ are still private edges. There are no filters on corank, layer budget or pair distance. The 40 former triangle exchange cases and 260 maps with a kernel at $u_r$ remain, showing their exclusion is unnecessary for leaf anchors. The former four-edge second layer and two-pair path domains remain independent historical controls. The finite maps need not realize $P_h$. The proof establishes the leaf-image argument for arbitrary isolates and uses actual short-pair paths.

**Combined conclusion.** By [CHZ and CHU](thm-star-deletions.md) together with (CHT3), for $k=3,h\ge7$, independence of $A$ and any other deletion $B_x$ of $M$ in $P_{h+2}$ implies $c(S)\le h+4$ for all $(\alpha-1)$-sets. Synchronization suffices, with no letter corank bound.

## Verification sources

- [commonhole_exit.cpp](../scripts/problem4/commonhole_exit.cpp)
