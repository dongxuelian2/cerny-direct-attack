---
id: L-RESET-SUPPORT
status: proved
statement: "Let Q=J⊔T⊔O with no J–O pair mergeable in two letters. If a letter collapses T, then for every letter g with Jg meeting T, Og avoids T."
requires: [L-ROW-SEPARATION]
---

# Propagating support in a protected reset

[Route](main-short-pairs.md) · Uses [L-ROW-SEPARATION](lem-row-separation.md)

<a id="problem4-reset-support-propagation"></a>
Suppose $Q=J\sqcup T\sqcup O$, $G=P_h$, $h\ge2$ and every pair in $J\times O$ is a nonedge of $G$. If an original letter $f$ satisfies $Tf=\{q\}$, then for every original letter $g$,

$$
 Jg\cap T\ne\varnothing\quad\Longrightarrow\quad Og\cap T=\varnothing.
                                                            \tag{RSP-entry}
$$

Otherwise choose $j\in J,z\in O$ with $jg,zg\in T$. The word $gf$ merges the nonedge $jz$ in two steps. If in addition $h\ge3$, $Of=O$ and $w\in Jf\cap T$, then

$$
 Jg=J,\quad wg\in T\quad\Longrightarrow\quad Og\subseteq O.
                                                            \tag{RSP-ordinary}
$$

Nonedge protection first gives $Og\cap J=\varnothing$. If $z\in O$ satisfies $zg\in T$, choose $j_0\in J$ with $j_0f=w$. Since $f$ permutes the finite set $O$, choose $z'\in O$ with $z'f=z$. Then $j_0fgf=z'fgf=q$, compressing the original nonedge in exactly three steps. Neither conclusion needs synchronization or strong connectivity. The first permits $g=f$. Only the second requires a permutation on the outside set.
