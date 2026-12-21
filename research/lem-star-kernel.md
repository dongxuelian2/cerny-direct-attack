---
id: L-STAR-KERNEL
status: proved
statement: "On the synchronizing common-hole graph, if A,B_x,C_j are P_{h+2}-independent and x≠w_j, some original letter merges p_j=w_j u_j immediately. For h≥2 this excludes Mf=L_j^v."
requires: [L-STAR-GEODESICS]
---

# A forced private kernel at a different leaf

[Route](main-short-pairs.md) · Uses [L-STAR-GEODESICS](lem-star-geodesics.md)

<a id="problem4-common-hole-late-kernel"></a>
**Immediate kernel at a different leaf.** Keep $A,B_x$ independent in $P_{h+2}$ as in the [star action table](lem-star-geodesics.md). If $C_j$ is also independent there and $w_j\ne x$, then

$$
 p_j\in P_1.                                           \tag{CHK}
$$

Every case of $Af\ne A$ in the table forces $w_jf=u_jf$. For $Mf=M$ exchanging $v,x$, the image $C_jf$ contains $v$ and can only be $B_x$. For $Mf=L_t^v$ with $vf=w_t$, the row $C_j$ retains input $x$ and its output contains $u_t$, forcing $C_t$. For $Mf=L_i^w$ (possible only if $x=w_i$), the orientation places $v$ or $u_i$ in $C_jf$, forcing $B_i$ or $C_i$. Each output forces immediate merger of $p_j$. If $p_j\notin P_1$, all these letters are excluded and every letter fixes $A$, contrary to synchronization. Thus (CHK) asserts existence of a merging letter. Other letters need not merge $p_j$.

For $h\ge2$, (CHK) also excludes $Mf=L_j^v$, which would take $vx$ of distance $h+1$ to the immediately merging $p_j$.

**All nonmatching exceptions safe.** For $k\ge3$, $h\ge2$ and $x=w_i$, if every $C_j$ for $j\ne i$ is independent in $P_{h+2}$, no such synchronizing automaton exists. Indeed (CHK) excludes all $L_j^v$ with $j\ne i$, leaving only $M,L_i^v,L_i^w$. For $N=M\setminus\{v,w_i\}$ the table gives $Nf=N$ for all letters. But $|N|=k-1+|J|\ge2$, preventing a reset. No later safety of the corresponding $C_i$ is assumed.
