---
id: T-DISJOINT-HOLES
status: proved
statement: "For a strongly connected unique-maximum instance with cover number ≥3, if all exceptions replace disjoint two-point holes of M by distinct outside singletons, every (α−1)-set compresses within h+4."
requires: [T-UNIQUE-MAXIMUM, T-JOHNSON-BOUNDARY]
---

# Disjoint exchange holes and arbitrarily many private stars

[Route](main-short-pairs.md) · Uses [T-UNIQUE-MAXIMUM](thm-unique-maximum.md), [T-JOHNSON-BOUNDARY](thm-johnson-boundary.md)

<a id="problem4-disjoint-exchange-holes"></a>

**Theorem.** Assume strong connectivity and synchronization, $h\ge1$, $G=P_h$, $\tau(G)\ge3$ and a unique maximum independent set $M$ of size $\alpha\ge3$. Suppose all independent $(\alpha-1)$-sets outside the subsets of $M$ have the form

$$
 C_i=(M\setminus H_i)\cup\{u_i\},\qquad |H_i|=2,
 \quad H_i\cap H_j=\varnothing\ (i\ne j).
$$

Here the $u_i$ are distinct states outside $M$, with any number of exceptional rows. Uniqueness of the maximum gives $N_M(u_i)=H_i$, since fewer neighbours yield another maximum set or a larger one. Every $(\alpha-1)$-set $S$ satisfies

$$
 \boxed{c(S)\le h+4.}                                  \tag{DEH}
$$

The proof uses exactly four safe rows, avoiding the five-row saturation needed by the three-exception theorem. Points outside $M$ need not all supply exceptions. There are no bounds on isolates, corank or alphabet size.

**Holes force the four-row domain.** Suppose $c(S)\ge h+5$. The unique maximum $M$ contains a $P_{h+1}$-edge $xy$. If $C_i$ is independent in $P_{h+1}$, then $H_i$ meets $xy$. Disjointness of the two-point holes allows at most two such indices. At most two single deletions of $M$ are safe. Actual images through depth three give at least four rows, all independent in $P_{h+1}$. Hence the domain is exactly

$$
 D=\{A=M\setminus\{x\},\ B=M\setminus\{y\},\ C_1,C_2\},
 \qquad x\in H_1,\quad y\in H_2.
$$

Put $Z=M\cup\{u_1,u_2\}$. The Johnson graph on $D$ is the path $C_1$–$A$–$B$–$C_2$, without isolated rows. Since $\tau(G)\ge3$, $Z\subsetneq Q$. Every $G$-independent $(\alpha-1)$-set meeting the complement of $Z$ is a $C_t$ with $t\ne1,2$. Its hole is disjoint from $H_1,H_2$, so its intersections with $A,B$ each have size $\alpha-3$ and those with $C_1,C_2$ each have size $\alpha-4$. All fall below the $\alpha-2$ needed for Johnson adjacency. Thus $D$ satisfies external boundary separation.

Apply [JEB](thm-johnson-boundary.md) with $H=h+1,\mathcal F=D,t=4$ to get $c(S)\le h+4$, a contradiction. This replaces individual analyses of exits from $M$ and the two centres, dispensing with a classification of sparse $\alpha$-images. The local double-exit conclusion also follows from the letterwise form of [JPB](lem-johnson-prefix.md). If all four rows are one-step $G$-safe and at most one leaves $D$, then $Zf\subseteq Z$. The local map conditions alone do not assert realization as $P_h$.

**A family in arbitrary codimension.** Take $k\ge3$ centres $u_i$ with disjoint pairs $H_i$ of private leaves. Allow arbitrary additional edges between centres and arbitrary isolates $J$. The $2k$ leaves together with $J$ form the unique maximum independent set $M$. Selecting any nonempty independent set $T$ of centres requires deleting $2|T|$ leaves to add $|T|$ centres, a net loss of $|T|$. The near-maximum exceptions are exactly the single-centre rows $C_i$. For $n=3k+|J|$ and $|S|=n-(k+1)$ this gives $c(S)\le h+4$ independently of $k,|J|$. This conditional bound applies to the stated graph family.

Among the 117 low-cover cores at layer seven, the three private-star configurations on nine points have one, two or three centre edges. Theorem (DEH) excludes all three analytically, covering 12, 12 and 5 named domains, respectively, for 29 in total. Together with the twelve cores and 167 domains of (TEC), the two structural theorems replace dynamic computations on fifteen cores and 196 domains. These counts concern only the two disjoint subfamilies.
