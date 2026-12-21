---
id: L-STAR-GEODESICS
status: proved
statement: "In the synchronizing common-hole graph, if A and B_x=M−x (x∈A) are P_{h+2}-independent then the only edge on M in P_{h+1} is vx, at distance h+1."
requires: [T-COMMON-HOLE, L-PAIR-GEODESIC]
---

# Three-point constraints and geodesics of private edges

[Route](main-short-pairs.md) · Uses [T-COMMON-HOLE](thm-common-hole.md), [L-PAIR-GEODESIC](lem-pair-geodesic.md)

<a id="problem4-common-hole-star-geodesics"></a>

Use only synchronization with arbitrary letter corank and numbers of isolates. On the [common-hole graph](thm-common-hole.md) put $\alpha=|M|$, $B_x=M\setminus\{x\}$ for $x\in A$ and $\mathcal F_x=D\cup\{B_x\}$. Suppose $A,B_x$ are both independent in $P_{h+2}$. The unique maximum has compression length $h+1$, so

$$
 E(P_{h+1}[M])=\{vx\},\qquad d(vx)=h+1.                 \tag{CHS}
$$

Every independent $(\alpha-1)$-set in $P_{h+1}$ therefore lies in $\mathcal F_x$. Each letter is injective on $M$, and its images of $A,B_x$ are independent in $P_{h+1}$. By [CHL](thm-two-deletions.md) these are the possibilities.

| $Mf$ | Ordered pair $(Af,B_xf)$ |
|---|---|
| $M$ | $(A,B_x)$ or $(B_x,A)$ |
| $L_t^v=A\cup\{u_t\}$ | $(A,C_t)$ or $(C_t,A)$ |
| $L_i^w=(M\setminus\{w_i\})\cup\{u_i\}$, only if $x=w_i$ | $(B_x,C_i)$ or $(C_i,B_x)$ |

Keep only those $C_t$ actually safe. The third line is absent when $x$ is an isolate. The two deletions cover $M$ and the preimages of the sole edge must be $v,x$. Thus the table follows directly from actual letter actions, independently of any projection enumeration.

**Three-point lemma for the corresponding leaf.** Suppose $x=w_i$ and $C_i$ is also independent in $P_{h+2}$. Let $H_i=\{v,w_i,u_i\}$, $q_i=vu_i$ and $p_i=w_i u_i$. For each letter $f$, if $Mf$ equals $M,L_i^v$ or $L_i^w$, then $H_if\subseteq H_i$. If $Mf=L_t^v$ with $t\ne i$, then

$$
 H_if=p_t=\{w_t,u_t\},\qquad (vw_i)f=p_t,\qquad d(p_t)=h.
                                                               \tag{CHT}
$$

The first case follows from the table and safety of $C_if$. In the second, the $M$-part of $C_i$ maps to $A\setminus\{w_t\}$. Only $A,C_t$ in $\mathcal F_{w_i}$ contain this base, so $u_if$ is $w_t$ or $u_t$. The distance equality follows from (CHS) and $p_t\in G$.

Apply [PGC](lem-pair-geodesic.md) with $\mathcal P=\{p_i,q_i\}$. The external target in (CHT) has distance $h$ and the third pair $vw_i$ of $H_i$ has distance $h+1$. Neither lies in $P_{h-1}$. Strict inner-layer closure gives

$$
 d(p_i),d(q_i)\le2.                                    \tag{CHT2}
$$

For $h\ge3$, either $Mf=L_i^v$ or $Mf=L_i^w$ would take $vw_i$ of distance $h+1$ to one of these pairs of distance at most two, a contradiction. This excludes both images of $M$. Strict descent along shortest paths suffices. Other successors inside the graph need not have smaller distance.

**Two exclusions when all $C$ rows are safe one layer earlier.** Suppose every $C_t$ is independent in $P_{h+1}$.

1. For $x$ an isolate and $h\ge k+1$, the rows $A,B_x$ cannot both be independent in $P_{h+2}$.
2. For $x=w_i$ and $h\ge k+2$, the rows $A,B_x,C_i$ cannot all be independent in $P_{h+2}$.

*First claim.* Take a private edge $p_t$ with no immediate merger. If $Mf=M$ exchanges $v,x$, then $C_tf$ contains $v$, forcing $p_tf$ to be a singleton or a nonedge inside $M$. If $v,x$ are fixed, only a private edge can be a pair successor in $G$. When $Mf=L_s^v$ with $vf=w_s$, the row $C_t$ retains the centre $u_s$ and must map to $C_s$, merging $p_t$ immediately. With $vf=u_s$, again only a private edge can be a successor in $G$. Thus the private edges satisfy (PGC), giving all $d(p_t)\le k$. Yet any $Mf\ne M$ sends $vx$ to a private edge of distance $h$, contradicting $h\ge k+1$. Preservation of $M$ by all letters contradicts synchronization.

*Second claim.* First use the three-point lemma to exclude $L_i^v,L_i^w$. For $t\ne i$, the same row actions show that only private edges can be nonsingleton successors of $p_t$ in $G$. The successors of $p_i,q_i$ in $G$ are controlled by the image of $H_i$ and still belong to $\{p_1,\ldots,p_k,q_i\}$. These $k+1$ pairs satisfy (PGC) and have distance at most $k+1$. Every remaining exit from $M$ requires a private edge of distance $h$, again impossible for $h\ge k+2$. Neither proof uses strong connectivity.
