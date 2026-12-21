---
id: T-COMMON-HOLE
status: proved
statement: "In a strongly connected synchronizing DFA let P_h be a clique v,u₁,…,u_k with private leaves w_i at u_i plus isolates J, k≥2. Put A=J∪{w_i}, D={A}∪{A−w_i+u_i}. If h≥binom(k+1,2)+1, all letter coranks ≤k−1 and D is P_{h+1}-independent rowwise, some letter sends ≥2 rows outside D."
requires: [L-PAIR-GEODESIC, L-SUPPORT]
---

# Two exits for arbitrarily many common holes

[Route](main-short-pairs.md) · Uses [L-PAIR-GEODESIC](lem-pair-geodesic.md), [L-SUPPORT](lem-support.md)

<a id="problem4-common-hole-double-exit"></a>

**Theorem.** Let $k\ge2$. In a strongly connected synchronizing automaton suppose $G=P_h$ consists exactly of the clique $\{v,u_1,\ldots,u_k\}$, private leaf edges $p_i=w_i u_i$ and an arbitrary isolate set $J$. There are no other core edges. Put

$$
 M=\{v,w_1,\ldots,w_k\}\cup J,\quad A=M\setminus\{v\},
 \quad C_i=(A\setminus\{w_i\})\cup\{u_i\},\quad
 D=\{A,C_1,\ldots,C_k\}.
$$

Then $M$ is the unique maximum independent set. The independent $(|M|-1)$-sets are precisely the single deletions of $M$ and the $C_i$. Assume each letter has corank at most $k-1$, every row of $D$ is independent in $P_{h+1}$ and

$$
 h\ge\binom{k+1}{2}+1.                                \tag{CHH}
$$

Some original letter must send at least two rows of $D$ outside $D$. Isolates may move arbitrarily. The proof requires no reachability of all the rows from a common $S$.

**Step 1. The row $A$ always maps into $D$.** Suppose each letter causes at most one exit. The rows of $Df$ are $G$-independent and retain their size. Each leaf of $A$ belongs to $k$ rows of $D$ and each isolate to all of them. If $v\in Af$, at least $k\ge2$ images contain $v$ and leave $D$, a contradiction. Hence $Af$ avoids $v$. Precisely the rows of $D$ among the $G$-independent near-maximum rows avoid $v$, so $Af\in D$.

**Step 2. A protected pair.** First suppose the other $k-1$ private edges $p_j$ for $j\ne i$ belong to $P_1$, $d(p_i)>2$ and $d(vu_i)>1$. We derive a contradiction. Independence of $M$ in $G$ ensures each letter $f$ is injective on $M$ and $Mf$ contains no $P_1$-edge. Also $u_if\notin Af$. Otherwise $u_i$ immediately merges with an input in $A$, where its only $G$-neighbour is $w_i$, yet $p_i\notin P_1$. Further $vf\notin Af$ and $vf\ne u_if$.

If $Af=A$, independence of $C_if$ forces $u_if=v$ or $u_if=u_t$ with $w_if=w_t$. In the latter case $p_if=p_t$ and $d(p_i)>2$ excludes $t\ne i$. Thus $u_if\in\{v,u_i\}$. Since $Mf$ cannot contain any other private $P_1$-edge, $vf$ is also in $\{v,u_i\}$ and differs from $u_if$. The pair $vu_i$ is preserved.

If $Af=C_t$, independence of $C_if$ and $u_if\notin C_t$ force $w_if=u_t$ and $u_if\in\{w_t,v\}$. For $u_if=w_t$, the image of $p_i$ is $p_t$, possible only for $t=i$. The extra point $vf$ must be $v$, so $vu_i$ maps to the $G$-nonedge $vw_i$. For $u_if=v$ and $t=i$, the only extra point is $vf=w_i$, again giving $vw_i$. For $u_if=v$ and $t\ne i$, only $vf=u_i$ is possible, preserving $vu_i$. These restrictions follow from injectivity on $M$ and absence of the other private $P_1$-edges in $Mf$, including the contribution of $J$. Hence each letter preserves $vu_i$ or takes it out of $G$. Apply [PGC](lem-pair-geodesic.md) to this singleton family to obtain $d(vu_i)\le1$, a contradiction.

**Step 3. No centre entry while changing $A$.** Suppose $u_ig=v$ and $Ag=C_t$. The independent row $C_ig$ contains $v$, so it cannot contain the centre $u_t$. Hence $w_ig=u_t$. For $j\ne i$ the row $C_jg$ retains $u_t$ and can only be $C_t$, so $u_jg=w_jg$. These $k-1$ disjoint kernel pairs exhaust the corank budget. Consequently $vg\ne v$ and $vg$ lies outside $C_t$, leaving $w_t$ or some $u_s$ with $s\ne t$. Use the absence of $P_1$-edges in $Mg$.

If $vg=w_t$, then $t=i$, since otherwise $Mg$ contains the immediately merging $p_t$. Now $Mg=A\cup\{u_i\}$ contains $p_i$, giving $d(p_i)=h$. A shorter distance would compress the $G$-independent $M$ in at most $h$ steps starting with $g$. A second $g$ gives $Mg^2=C_i\cup\{v\}$, so $d(vu_i)\ge h-1>1$. All other private edges lie in $P_1$, contradicting Step 2.

If $vg=u_s$, then $s=i$ and $t\ne i$, since otherwise $Mg$ contains the immediately merging $p_s$. Now $Mg=C_t\cup\{u_i\}$ contains both $p_i$ and the clique edge $u_i u_t$, each at distance exactly $h$. Use the first and last layer count from the [joint budget for actual short words](lem-joint-entry.md#problem4-joint-short-word-entry), retaining all of $P_1$ and these two terminal edges. This count requires no isolates. By (CHH),

$$
 |P_1|\le |G|-h=\frac{k(k+3)}2-h\le k-1.
$$

The other $k-1$ private kernel pairs already exhaust this bound, so any strict improvement gives an immediate contradiction. Otherwise these pairs are all of $P_1$. Again $d(vu_i)>1$ and $d(p_i)=h>2$, contradicting Step 2. Thus whenever $Af=C_t$, no centre can map to $v$.

**Step 4. Shortest paths of private edges.** Take $p_i\notin P_1$. If $Af=A$ and $p_if\in G$, safety of $C_if$ allows only a private edge as target. If $Af=C_t$ and $w_if\ne u_t$, the row $C_if$ retains $u_t$ and must equal $C_t$, giving $u_if=w_if$ against $p_i\notin P_1$. Thus $w_if=u_t$. Independence, noncompression and Step 3 force $u_if=w_t$, again giving a private edge. By (PGC) all $k$ private edges have merge distance at most $k$.

**Step 5. A common fixed point.** By (CHH), $h\ge k+1$, so no $Mf$ contains a private edge. Otherwise $f$ followed by at most $k$ letters compresses $M$. If $Af=A$, every candidate centre other than $v$ for the extra point $vf$ would create a private edge. If $Af=C_t$, adjoining $w_t$ or another centre would also create a private edge. Thus $vf=v$ for every letter, contradicting strong connectivity and proving double exit.

**Consequence for actual slow orbits.** If $|S|=|A|$, $c(S)\ge h+k+2$ and $R_k(S)=D$, then $R_{k-1}$ has at least $k$ rows and all of $D$ is independent in $P_{h+1}$. A double-exit letter takes at least one of those rows outside $D$, contradicting $R_{k-1}f\subseteq R_k$. This excludes such an orbit under the graph and corank assumptions. In particular for $k=3,h=7$, (RD1) gives corank at most two for a twelve-step candidate. This analytically excludes the [four-row orbit](fail-four-row-closure.md) $D=\{A,C_1,C_2,C_3\}$.
