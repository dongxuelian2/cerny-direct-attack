---
id: L-EXCEPTION-CONTAINERS
status: proved
statement: "If every exception has ≥2 points outside M and h≥1 plus the number of distinct α-point unions of pairs of exceptions, then every (α−1)-set compresses within h+β+2."
requires: [T-UNIQUE-MAXIMUM]
---

# Containers with few edges for any number of exceptions

[Route](main-short-pairs.md) · Uses [T-UNIQUE-MAXIMUM](thm-unique-maximum.md)

<a id="problem4-exception-container-closure"></a>

**Theorem.** Assume synchronization and let $G=P_h$ have a unique maximum independent set $M$, $|M|=\alpha\ge3$. Let $B_1,\ldots,B_\beta$ be exactly the independent $(\alpha-1)$-sets outside the subsets of $M$. Suppose $|B_i\setminus M|\ge2$ for every $i$. Form the family of distinct sets

$$
 \mathcal K=\{M\}\cup
 \{B_i\cup B_j:i<j,\ |B_i\cup B_j|=\alpha\},\qquad
 t=|\mathcal K|\le1+\binom\beta2.
$$

If $h\ge t$, then every $(\alpha-1)$-set $S$ satisfies

$$
 \boxed{c(S)\le h+\beta+2.}                         \tag{ECC}
$$

There is no strong connectivity assumption or bound on cover number, isolates, alphabet size or $\alpha$. The word budget is controlled by $t$, determined by Johnson adjacency of exceptional rows (their union has size $\alpha$). The total number $\alpha+\beta$ of near-maximum rows can be larger.

*Proof.* Suppose $c(S)\ge h+\beta+3$. The set $M$ contains a $P_{h+1}$-edge $xy$, since otherwise every letter preserves $M$, contrary to synchronization. The independent $(\alpha-1)$-sets of $P_{h+1}$ all lie in

$$
 D=\{M\setminus x,M\setminus y,B_1,\ldots,B_\beta\}.
                                                               \tag{ES}
$$

There are at least $\beta+2$ actual images through depth $\beta+1$, all independent in $P_{h+1}$. Hence every candidate is safe. An $\alpha$-set with at most one $G$-edge is either $M$ or the union of two near-maximum rows obtained by deleting the two endpoints of its sole edge in turn. With no one-point exception, the latter can only be $B_i\cup B_j$. Thus all such $\alpha$-sets belong to $\mathcal K$.

Each $K\in\mathcal K$ is covered by two rows of $D$, using the two deletion rows for $M$. Whenever a letter $g$ is injective on $K$, the $\alpha$-set $Kg$ again has at most one edge and belongs to $\mathcal K$. No word of length at most $h$ compresses $M$. Thus all actual images through depth $t$ belong to $\mathcal K$ and retain size $\alpha$. If the cumulative family grows strictly at every transition from depths $0,\ldots,t-1$, there are at least $t+1$ images by depth $t$, exceeding $|\mathcal K|$. An earlier plateau therefore gives a closed uncompressed family of actual images, contradicting synchronization and proving (ECC).

This reduces any number of multipoint exceptions to closure of finitely many containers. Johnson adjacency controls the length of the argument without enumerating letters, distances or isolates.
