---
id: L-ROW-SEPARATION
status: proved
statement: "If |A|=|B|=s and A∪B contains more than s states pairwise unmergeable through H, then Aw≠Bw for every |w|≤H."
requires: [L-JOHNSON-MAP]
---

# Fibre separation for protected rows

[Route](main-short-pairs.md) · Uses [L-JOHNSON-MAP](lem-johnson-map.md)

<a id="problem4-row-fibre-separation"></a>
Suppose $|A|=|B|=s$ and $A\cup B$ contains a set $K$ of size greater than $s$ independent in $P_H$. For actual words $u,v$ with $|u|+|v|\le H$ we have $Auv\ne Buv$. Otherwise $Kuv$ lies in the common image of at most $s$ points, so $uv$ compresses $K$, contrary to independence.

Taking $K=A\cup B$ recovers the earlier form. For two safe Johnson neighbours it suffices to protect the pair of differing points as well. Neither synchronization nor strong connectivity is required. Charge the full length of $uv$.

Protection passes to actual images. If $K$ is independent in $P_H$ and $|w|=\ell\le H$, then $Kw$ has $|K|$ points and is independent in $P_{H-\ell}$. Otherwise appending a short word compressing $Kw$ would compress $K$ within $H$ steps.

**Folding onto two targets.** Let $d\ge2$. Suppose all images in $R_d$ are uncompressed, the distinct rows $A,B\in R_d$ have a union containing more than $s$ points independent in $P_H$, and $H\ge2$. If an original letter $f$ satisfies

$$
 Bf=A,\qquad Xf=B\quad(X\in R_d\setminus\{B\}),
$$

then $B\in R_1$ and every original letter $g$ with $Ag=A$ satisfies $Bg=B$. Indeed, either $S=B$ or $Sf=B$. Thus $Bg\in R_2\subseteq R_d$. If $Bg\ne B$, then $Bgf=B=Agf$ contradicts fibre separation at cost $|gf|=2\le H$. Consequently, if every letter fixes $A$ or interchanges $A,B$, the two rows form a closed family, precluding synchronization by [SUP](lem-support.md). The folding argument itself needs neither synchronization nor strong connectivity.

Both depth and cost matter. Take the four-state permutations $f=[0,2,1,3]$ and $g=[0,1,3,2]$, with $S=A=\{0,1\}$ and $B=\{0,2\}$. Then $R_1=\{A,B\}$ and $Af=B,Bf=A,Ag=A$, yet $Bg=\{0,3\}\notin R_1$. Every short-pair graph is empty.

Instead take $f=[0,2,1,0]$, $g=[1,0,3,2]$ and $S=B$. Then $R_1=R_2=\{A,B,\{1,3\}\}$. The letter $f$ satisfies the full folding condition and $A\cup B$ is independent in $P_1$, yet $Ag=A,Bg\ne B$. The two-letter word $gf$ merges the two rows, showing why one step of protection falls short.
