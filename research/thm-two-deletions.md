---
id: T-TWO-DELETIONS
status: proved
statement: "On the strongly connected synchronizing common-hole graph with k≥3,h≥1, M=A∪{v}, if M−a and M−b are P_{h+2}-independent for distinct a,b∈A, all |A|-sets compress within h+4 without any corank bound."
requires: [T-COMMON-HOLE, T-JOHNSON-BOUNDARY]
---

# Two deletion rows retaining the common point without a corank restriction

[Route](main-short-pairs.md) · Uses [T-COMMON-HOLE](thm-common-hole.md), [T-JOHNSON-BOUNDARY](thm-johnson-boundary.md)

<a id="problem4-common-hole-two-deletion-bound"></a>

**Theorem.** Let $G=P_h$ in a strongly connected synchronizing automaton be the [common-hole graph](thm-common-hole.md), $k\ge3$, $h\ge1$, $\alpha=|M|$. Assume neither (CHH) nor any letter corank bound. If distinct $a,b\in A$ give two independent rows $M\setminus\{a\},M\setminus\{b\}$ in $P_{h+2}$, every $(|M|-1)$-set $S$ satisfies

$$
 \boxed{c(S)\le h+4.}                                  \tag{CHD}
$$

The points $a,b$ may be isolates. Reachability of $S$ and fixation of isolates are unnecessary. The exclusion $v\notin\{a,b\}$ is essential.

**Proof by the four-row JEB argument.** Suppose $c(S)\ge h+5$. The unique maximum set satisfies $c(M)=h+1$. It is independent in $P_h$ and synchronization guarantees a letter moving it. The image has equal size but differs from the unique maximum independent set, so it contains a $G$-edge. Thus $P_{h+1}[M]$ has an edge. The two safe deletions force $ab$ to be the only one.

By (PFX), $R_3$ contains at least four rows, all independent in $P_{h+1}$. Of the near-maximum rows in $G$, the only deletions avoiding $ab$ are those of $a,b$. A row $C_t$ avoids it exactly when its hole $\{v,w_t\}$ meets $ab$. Neither endpoint is $v$. If either is an isolate, at most three rows survive, a contradiction. Thus $a=w_i,b=w_j$ are distinct private leaves and the entire $P_{h+1}$-safe family is

$$
 \mathcal F_{ij}=\{B_i,B_j,C_i,C_j\},\qquad
 B_i=M\setminus\{w_i\},\quad B_j=M\setminus\{w_j\}.
$$

Its Johnson graph is the path $C_i$–$B_i$–$B_j$–$C_j$. The support $Z=M\cup\{u_i,u_j\}$ is proper since $k\ge3$. The only near-maximum rows meeting the complement of $Z$ are $C_t$ with $t\ne i,j$. Each intersects every displayed row in $\alpha-3$ points, short of the $\alpha-2$ required for Johnson adjacency. Apply [JEB](thm-johnson-boundary.md) with $H=h+1,t=4$ to get $c(S)\le h+4$, proving (CHD).

The same geometry also recovers the whole local double-exit lemma. If a map takes each row of $\mathcal F_{ij}$ to a $G$-independent row of equal size with at most one exit from $\mathcal F_{ij}$, letterwise [JPB](lem-johnson-prefix.md) gives $Zf\subseteq Z$. Separate arguments on the images of $M$, centre exits and orientations of extra points are unnecessary. This local conclusion even dispenses with the former separate assumption of injectivity on $M$.

**Container classification for the star branch.** The full list of $\alpha$-sets with at most one edge used in this branch is

$$
 M,\quad L_t^v=A\cup\{u_t\},\quad
 L_t^w=(M\setminus\{w_t\})\cup\{u_t\}.                 \tag{CHL}
$$

Indeed, deleting each endpoint of the unique edge of a single-edge $\alpha$-set yields two $G$-independent near-maximum rows. Two distinct $C$ rows have union of size $\alpha+1$. A deletion of $M$ and $C_t$ can have $\alpha$-point union only for the deletion of $v$ or $w_t$. Two deletions of $M$ have union $M$. This proves (CHL) for the [actual letter action table](lem-star-geodesics.md).

**A necessary star one layer earlier.** More generally, if $c(S)\ge h+5$, every edge of $P_{h+1}[M]$ is incident with $v$. Indeed, for an edge away from $v$, the row count fails if there is an isolate endpoint. For two private leaves, four-row saturation and (JEB) give a contradiction. No full safe family in $P_{h+2}$ need be specified in advance. The star centred at $v$ remains.

**The common point matters.** For $k=3$, $J=\varnothing$, $v=0$, $w_i=1,2,3$, $u_i=4,5,6$, the map $f=(0,1,3,2,0,6,0)$ sends all of $\{A,M\setminus\{w_1\},C_1,C_2\}$ to $G$-independent rows of equal size. It sends $u_2$ to $u_3$ with only $C_2$ exiting. The local lemma thus fails for deletions $v,w_1$. This is a local negative control without a claimed realization as a short-pair graph or a slow synchronizing automaton.
