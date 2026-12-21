---
id: T-MAXIMUM-CLOSURE
status: proved
statement: "For synchronizing P_h, h≥1, α=α(P_h)≥3, 2≤s<α, suppose no α-set induces one edge. With p maximum independent sets and β_s independent s-sets in none of them, every s-set has c(S)≤h+p+p[binom(α,s)−binom(α−2,s−2)]+β_s−1."
requires: [L-PREFIX-GROWTH]
---

# Compression by closure of the maximum independent sets

[Route](main-short-pairs.md) · Uses [L-PREFIX-GROWTH](lem-prefix-growth.md)

<a id="problem4-single-edge-obstruction"></a>

**Theorem for arbitrary codimension under synchronization.** Let $h\ge1$, $G=P_h$, $\alpha=\alpha(G)\ge3$ and $2\le s<\alpha$. Let $p$ count all maximum independent sets and $\beta_s$ all independent $s$-sets contained in no maximum independent set. Assume

$$
 |X|=\alpha\quad\Longrightarrow\quad |E(G[X])|\ne1.       \tag{SE0}
$$

Thus a set as large as a maximum independent set, if it contains any edge, contains at least two. Put

$$
 A_s=\binom\alpha s-\binom{\alpha-2}{s-2}.
$$

Then every $s$-set $S$, regardless of reachability, satisfies

$$
 \boxed{c(S)\le h+p+pA_s+\beta_s-1.}                    \tag{SE1}
$$

This requires no inequality $n\ge2(n-s)$, strong connectivity, letter corank bound or alphabet size bound. The condition (SE0) is substantive. The estimate (SE1) does not extend by this argument to arbitrary short-pair graphs.

**Step 1. Maximum sets cannot survive into the later layer.** Let $\mathcal M$ consist of all maximum independent sets of $G$. From each $I\in\mathcal M$ a shortest path leaving $\mathcal M$ has length at most $p$. Synchronization guarantees an exit and the starting sets of successive steps are distinct. Unless the size has already dropped, the exit contains a $G$-edge. Hence $c(I)\le h+p$. With $H=h+p$, choose a $P_H$-edge $e_I$ in each $I$.

**Step 2. Count the safe rows.** Let $\mathcal B$ be the family of the $\beta_s$ independent $s$-sets in no maximum set. Every $P_H$-independent $s$-set belongs to

$$
 \mathcal C=\mathcal B\ \cup\!
 \bigcup_{I\in\mathcal M}
 \{T\subseteq I:|T|=s,\ e_I\not\subseteq T\}.
$$

Each family in braces has precisely $A_s$ rows, so $|\mathcal C|\le L:=pA_s+\beta_s$. Any overlap only strengthens this inequality.

**Step 3. A slow orbit forces equality throughout.** Suppose $c(S)\ge H+L$. All actual images through depth $L-1$ are $P_H$-independent $s$-sets, since otherwise compression costs at most $H+L-1$. By (PFX) there are at least $L$ such rows and the candidate family has at most $L$. Thus all candidates are independent in $P_H$. In particular every $s$-subset of $I$ avoiding $e_I$ is safe.

**Step 4. Pair coverage forces every original letter to preserve the entire maximum family.** Since $h\ge1$, $P_1\subseteq G$ and every original letter $f$ is injective on $I$. Each pair $xy\ne e_I$ of $I$ extends to an $s$-subset avoiding $e_I$. Delete an endpoint of $e_I$ outside $xy$, then fill to size $s$ among the remaining $\alpha-1$ points. The resulting subset is independent in $P_H$, hence in $P_{h+1}$, so its $f$-image is independent in $G$. Thus $G[If]$ has at most one edge, necessarily the image of $e_I$ if present. Condition (SE0) excludes exactly one edge. As $|If|=\alpha$, the image is again maximum independent. This holds for all $I$ and all original letters, closing $\mathcal M$ in contradiction to synchronization. This proves (SE1) with all actions charged in original letters.

**Counting alone.** Without (SE0), the same candidate family and strict growth still give $c(S)\le h+p+pA_s+\beta_s$. The one-step improvement in (SE1) follows from pair coverage and closure of the maximum family at equality. It needs no finite search.
