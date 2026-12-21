---
id: T-STAR-THREE-ROWS
status: proved
statement: "In the strongly connected synchronizing common-hole case k=3,h=7, if the full safe |A|-row family through 9 is {A,C_i,C_j}, i≠j, every |A|-set compresses within 11."
requires: [T-COMMON-HOLE, T-TWO-DELETIONS, L-PREFIX-CAPACITY, L-JOHNSON-MAP]
---

# The three-row domain with A as the only deletion row

[Route](main-short-pairs.md) · Uses [T-COMMON-HOLE](thm-common-hole.md), [T-TWO-DELETIONS](thm-two-deletions.md), [L-PREFIX-CAPACITY](lem-prefix-capacity.md), [L-JOHNSON-MAP](lem-johnson-map.md)

<a id="problem4-common-hole-one-deletion-A"></a>

**Theorem.** Let $P_7$ of a strongly connected synchronizing automaton be the [common-hole graph](thm-common-hole.md) for $k=3$ with arbitrary isolates $J$. Suppose the full family of independent $(\alpha-1)$-sets of $P_9$ is

$$
 E=\{A,C_i,C_j\},\qquad i\ne j,\qquad \alpha=|M|,
$$

Then $c(S)\le11$ for every $(\alpha-1)$-set $S$, regardless of reachability. Write $r$ for the third index, $p_t=w_tu_t$ and $q_t=vu_t$.

**The preceding layer and the actual first layer.** Suppose $c(S)\ge12$. Then $|S|=n-4$ and (RD1) bounds every letter corank by two. By the [necessary star condition](thm-two-deletions.md), every edge of $P_8[M]$ meets $v$. If there are at least two such edges, all near-maximum safe rows of $P_8$ belong to $D$. Since $R_3$ has at least four rows, $R_3=D$ and $|R_2|\ge3$, so every letter has at most one exit from $D$. This contradicts the common-hole double-exit theorem. Thus $P_8[M]$ contains exactly one edge $vx$, $x\in A$, and

$$
 d(vx)=8,\qquad
 F_8\in\{E\cup\{B_x\},\ E\cup\{B_x,C_r\}\}.            \tag{CHA-front}
$$

Here $F_8$ is the full $P_8$-safe family. Each of its rows outside $E$ has compression length nine. Each point of $A$ lies in at least two rows of $E$. If $Af$ is an extra row $B_x$ or $C_r$, take the preimage in $A$ of its special point $v$ or $u_r$. At least two rows of $E$ then map to that same extra row. Apply [PFX-hit](lem-prefix-capacity.md) with $d=\ell=1,b=9$ to get $c(S)\le11$, a contradiction. Hence every $Af$ belongs to $E$. Also $R_2=E$. If $R_1$ contains $C_i,C_j$ then $E$ is letter-closed, contradicting synchronization. Thus after relabelling,

$$
 R_1=\{A,C_i\},\qquad S\in\{A,C_i\}.                    \tag{CHA-R1}
$$

The rows $A,B_x$ are safe in $P_8$ and every original letter is injective on $M$. Thus $Mf$ has at most one $G$-edge and is classified by (CHL). When $Af=C_t$, we have $Mf=L_t^v$ or $L_t^w$, and $xf=u_t$. The preimages of the unique edge are $v,x$.

**Supplying the deletion at the actual third layer.** If $B_x\notin R_3$, (PFX) gives $R_3=D$. The double-exit theorem supplies a letter making at least two rows of $D$ leave $D$, yet $R_2=E$ contains three of its rows, against $R_2 f\subseteq R_3$. Thus $B_x\in R_3$. Since it is absent from $R_2$, all images of $A$ stay in $E$, and $C_i\in R_1$ likewise has its images in $E$, some original letter $t$ must satisfy

$$
                             C_jt=B_x.                 \tag{CHA-supplier}
$$

Write $B=B_x$. We use actual letters, protection of $M$ and quickly compressible containers, without assigning distances to the nine edges of $G$.

**Case $S=A$.** Some letter $a$ gives $Aa=C_i$, since otherwise $A$ never compresses. A letter $b$ must give $C_i b=C_j$ to supply $C_j$ in $R_2$. By [JMAP](lem-johnson-map.md), $Ab=A$. By (JMAP) and $xf=u_i$ whenever $Af=C_i$, both $C_i a,C_j a$ lie in $\{A,C_i\}$. They cannot both equal $A$, since $A\subseteq C_i\cup C_j$ would force $Aa=A$. Consequently

$$
                  c(L_i^v),c(L_j^v)\le2.               \tag{CHA-small-containers}
$$

Indeed $L_i^v=A\cup C_i$ compresses by $a$ or $ba$, and $L_j^v=A\cup C_j$ by $a$ or $aa$. Since $M$ is $P_7$-independent, neither can be $Mf$ for any letter, as that would compress $M$ in at most three letters. Only $M,L_i^w,L_r^v$ remain in (CHL). In particular $Ma=C_i\cup\{v\}$, $va=v$ and $xa=u_i$.

By (JMAP), $At=A$ or $C_i$. The latter requires $B$ adjacent to $C_i$, so $x=w_i$. But $x\in C_j$ then places $u_i$ in $C_jt$, impossible for $B$. Thus $At=A$. Both $b,t$ fix $A$ and send $v$ into $\{v,u_r\}$. If both fix $v$ then $Mabt=B$ is compressed. Otherwise choose $e\in\{b,t\}$ with $ve=u_r$, giving $Me=A\cup\{u_r\}$. For $d\in\{b,t\}$, $u_r d$ cannot lie in $A$, since $Med$ would compress. Nor can it equal $u_i$ or $u_j$, since the two fast containers would give compression within four letters. Hence $u_r b,u_r t\in\{v,u_r\}$. Moreover $Mabt=B\cup\{vbt\}$, so avoiding compression in three steps forces $vbt=u_r$.

The $G$-kernel restriction and noncompression of $Mea$ give $u_r a\in\{v,w_i,u_j,u_r\}$. Indeed if $u_r a\in Ma$, its matching input in $M$ can only be $v$ or $w_r$. The latter immediately compresses $Me=A\cup\{u_r\}$, leaving only $v$ inside $Ma$. Finish by cases.

- For $u_r a=w_i$, we have $Mea=L_i^v$, compressible in at most two more letters, four in total.
- For $u_r a=u_j$, we have $Meaa\subseteq(C_i a)\cup(C_j a)\subseteq L_i^v$, compressible in at most two more letters, five in total.
- For $u_r a=v$, we have $Mabta\subseteq Ba$ since $v\in B$ and $va=v$. The original word has length four.
- For $u_r a=u_r$, let $y=u_r bt\in\{v,u_r\}$. Then $Meabt=B\cup\{y\}$ compresses for $y=v$. Otherwise $vbt=u_r bt=u_r$, giving $Mabtbt\subseteq Bbt$ at original length five.

Every case compresses the $P_7$-independent $M$ in at most five steps, a contradiction.

**Case $S=C_i$.** The same supplying letter closes the argument in three steps. The row $C_j$ in $R_2$ must come from $Aa=C_j$. By (JMAP), $C_i a=A$, hence $w_i a=u_j$, $u_i a=w_j$, $x=w_i$ and $C_j a=C_j$. Therefore $a$ compresses $L_j^v$ and $aa$ compresses $L_i^v$. Neither can be an image of $M$, so $Ma=C_j\cup\{v\}$ and $va=v$.

Since $C_jt=B_i$, (JMAP) gives $At=A$ or $C_i$. Again $x\in C_j$ excludes the latter. Thus $At=A$, $w_jt=w_i$ and $u_jt=v$. The actual start $S=C_i$ gives $C_i t\in\{A,C_i\}$. If $C_i t=C_i$, then $w_i t=w_i$, contradicting injectivity on $M$ since $w_j t=w_i$. Thus $C_i t=A$ and $u_i t=w_i t\in A\setminus\{w_i\}\subseteq B$.

Now $t$ compresses $L_i^v$ in one step and $a$ compresses $L_j^v$ in one. Thus $Mt=M$ or $L_r^v$. The former gives $Mat=B$, a contradiction. The latter gives $Mt=A\cup\{u_r\}$ and $vt=u_r$. From $Mtt$ and the two fast containers, $u_rt\in\{v,u_r\}$. For $u_rt=u_r$, $Matt\subseteq Bt$ compresses in three steps, leaving $u_rt=v$. The $G$-kernel restriction and noncompression of $Mta$ now give $u_ra\in\{v,w_j,u_i,u_r\}$.

For $u_ra=v$, $Mata\subseteq Ba$. For $u_ra=w_j$, $Mtaa\subseteq C_j$. In the other two cases $Mtat\subseteq B$, using $u_it\in B$ or $u_rt=v\in B$ respectively. All these words have length three and contradict independence of $M$ in $P_7$. This proves the theorem.

Isolates are arbitrary and the starting set may be unreachable. Strong connectivity is used for the earlier double exit. The final steps no longer force an exit of $v$ or use a first and last layer budget, saturation of $P_2$ or individual shortest paths of the private edges.

**Independent control.** Besides the earlier budget and pair checks, `commonhole_exit.cpp` runs ordinary subset BFS independently on 1,401,372 small alphabets required for actual supply, with zero or one isolate, all deletion holes, four- or five-row preceding families and both starting rows. Of these, 1,115,822 compress $M$ in two steps, 282,226 in three and 3,324 in four. There is no initial filter on the first and last layers or $P_2$. The four steps observed in these small domains give no bound for arbitrary isolates. The analytic proof uses five and three, both within the seven-step protection budget.

## Verification sources

- [commonhole_exit.cpp](../scripts/problem4/commonhole_exit.cpp)
