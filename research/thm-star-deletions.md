---
id: T-STAR-DELETIONS
status: proved
statement: "For k≥2,h≥2 on the synchronizing common-hole graph with A,B_x independent through h+2, if x is an isolate or x=w_i and C_i is unsafe at h+2, then c(S)≤h+4 for every (|M|−1)-set."
requires: [L-STAR-KERNEL, L-PREFIX-CAPACITY, L-STAR-GEODESICS]
---

# Isolate deletion or a missing matching exception

[Route](main-short-pairs.md) · Uses [L-STAR-KERNEL](lem-star-kernel.md), [L-PREFIX-CAPACITY](lem-prefix-capacity.md), [L-STAR-GEODESICS](lem-star-geodesics.md)

**Deleting an isolate.** On the [common-hole star](lem-star-geodesics.md) with $k\ge2,h\ge2$, suppose $x=z\in J$ and $A,B_z$ are independent in $P_{h+2}$. Every $(\alpha-1)$-set $S$ satisfies

$$
 \boxed{c(S)\le h+4.}                                  \tag{CHZ}
$$

There is no assumption of other safe rows, strong connectivity, reachability or a letter corank bound. This shares a proof with (CHU), since in each case all safe exceptions contain the deleted point $x$.

**Unsafe matching exception.** If $k\ge2,h\ge2,x=w_i$, the rows $A,B_i$ are independent in $P_{h+2}$ and $C_i$ is not independent there, then likewise

$$
 \boxed{c(S)\le h+4\quad(|S|=\alpha-1).}                \tag{CHU}
$$

Here too synchronization suffices.

**Joint proof of (CHZ) and (CHU).** Suppose $c(S)\ge h+5$. Write $B_x=M\setminus\{x\}$, $H=h+2$, and let the full $P_H$-safe family be $E=\{A,B_x\}\cup\{C_j:j\in U\}$. By (PFX), $|R_2|\ge3$, so $U$ is nonempty. In either case each selected $C_j$ contains $x$. Thus [CHK](lem-star-kernel.md) gives $p_j\in P_1$, excluding $L_j^v$ as an exit from $M$ for these indices.

Synchronization forces a letter moving $M$. By the ordered pair table in (CHS), each such exit sends $A$ or $B_x$ to some $C_t\notin E$. This target is safe one layer earlier, so $c(C_t)=H$. If $Af=C_t$, then $xf=u_t$. Every row in $E$ except $B_x$ contains $x$ and therefore maps to $C_t$, the only near-maximum row of $G$ containing $u_t$. With $d=\ell=1,b=H$, [PFX-hit](lem-prefix-capacity.md) gives $c(S)\le h+4$, a contradiction. Thus every exit from $M$ takes $B_x$ out of $E$. Since $R_1 f\subseteq R_2\subseteq E$, we have $B_x\notin R_1$.

If some $g$ gives $Ag=B_x$, the same table gives $xg=v$. All rows in $E$ except $B_x$ contain $x$ and have images in the earlier safe family $D\cup\{B_x\}$, hence must map to $B_x$, its only row containing $v$. But $S\in R_1\subseteq E\setminus\{B_x\}$ would give $Sg=B_x\notin R_1$, a contradiction. All remaining letters fix $A$, contradicting synchronization. This proves (CHZ) and (CHU) with their respective hypotheses, including the additional $L_i^w$ orientation for a private hole.
