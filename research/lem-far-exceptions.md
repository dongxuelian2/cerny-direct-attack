---
id: L-FAR-EXCEPTIONS
status: proved
statement: "In the strongly connected unique-maximum case with cover number ≥2 and one single-outside exception U, put W=M∪U. If all other exceptions have ≥2 points off W, induce disjoint Johnson cliques with E edges and each adjacent union has ≥3 points off W, h≥E+3 gives c(S)≤h+β+2 for |S|=α−1."
requires: [T-UNIQUE-MAXIMUM, L-EXCEPTION-CONTAINERS]
---

# Single exchanges and cliques of distant exceptions

[Route](main-short-pairs.md) · Uses [T-UNIQUE-MAXIMUM](thm-unique-maximum.md), [L-EXCEPTION-CONTAINERS](lem-exception-containers.md)

<a id="problem4-exception-cluster-kernel"></a>

**Theorem.** In a strongly connected synchronizing automaton let $G=P_h$ have a unique maximum independent set $M$ of size $\alpha\ge3$, with $\tau(G)\ge2$ and exactly $\beta$ near-maximum exceptions. Suppose precisely one exception has a single point outside $M$, namely $U=(M\setminus\{a,b\})\cup\{u\}$. Put $W=M\cup\{u\}$. Assume the following.

1. Each remaining exception has at least two points outside $W$.
2. The Johnson graph of these far exceptions, with an edge for $|B\cup C|=\alpha$, is a disjoint union of cliques and isolates.
3. The $\alpha$-point container $K=B\cup C$ of each Johnson edge has at least three points outside $W$.

Let $E$ count the Johnson edges. If $h\ge E+3$, every $(\alpha-1)$-set $S$ satisfies

$$
 \boxed{c(S)\le h+\beta+2.}                         \tag{ECK}
$$

This permits arbitrary $\beta$, clique sizes, numbers of isolates and $\alpha$. When there are no Johnson edges, [pointwise support closure](lem-support-closure.md) already gives the same bound without $h\ge3$.

**Structure of a Johnson clique.** The rows of each nontrivial clique have a common intersection $T$ of size $\alpha-2$ and the form $T\cup\{v_i\}$, with the $v_i$ pairwise adjacent in $G$. For three pairwise adjacent equal-sized rows, compare the single exchanges with the first row. Either the intersection has this form or the three lie in the same $\alpha$-point union $K$. In the latter case three different single deletions are independent, forcing $K$ independent. Since $K\ne M$ this contradicts uniqueness. Every additional row in the clique must likewise contain the common intersection of the first two. For a two-row clique take their intersection directly. Each Johnson edge thus has its own single-edge $\alpha$-container. Two different edges yielding the same container would give at least three independent deletions.

*Proof.* Suppose $c(S)\ge h+\beta+3$ and use all $\beta+2$ safe rows of (ES). Independence of $U$ and uniqueness of $M$ give $N_M(u)=\{a,b\}$. Deleting either endpoint of the sole edge of a single-edge $\alpha$-set gives two near-maximum rows whose union is the set. Comparing all pairs of deletions of $M$, the row $U$ and the far rows gives exactly the following candidates for sets of size $\alpha$ with at most one edge.

$$
 \{M,L_a,L_b\}\cup\{K_{BC}:BC\text{ is a distant Johnson edge }\},
 \quad L_a=M\setminus a+u,\quad L_b=M\setminus b+u
                                                               \tag{ECF}
$$

A far row and $U$ have union larger than $\alpha$. The new edge must meet $\{a,b\}$. If it is $ab$, all $E+3$ containers in (ECF) are covered by two safe rows each, and the finite-container argument applies since $h\ge E+3$.

Otherwise relabel so that the new edge is $ax$ with $x\notin\{a,b\}$. If no letter sends $M$ to any $K$, then $Mf\subseteq W$ for every letter. Safety of $U$ forces $uf\in W$, making $W$ proper and closed against strong connectivity. Choose $Mf=K$. Its unique edge has endpoints $af,xf$. The image $R=K\setminus\{af,bf\}$ of the $M$-part of $U$ contains a point outside $W$, and $bf$ belongs to the common intersection $T$ of the two rows of the far Johnson edge. If $uf\notin K$, the safe row $Uf=R\cup\{uf\}$ must be a far exception adjacent to $K\setminus\{af\}$. It would belong to the same Johnson clique and contain $T$, yet it lacks $bf\in T$. Thus $uf\in K$. Noncompression and independence now give $uf=bf$. This holds for every letter with $Mf=K$. Fix one such $k$. Since $uk=bk$, reaching $L_a$ from $M$ in at most $h-1$ letters is impossible. Here $E\ge1$, so $h\ge4$.

The remaining family $\mathcal F=\{M,L_b\}\cup\{K\text{ as above}\}$ has at most $E+2$ members. Two safe far rows cover each $K$, so every uncompressed letter image has at most one edge. For $L_b$, assume $g$ is injective on $L_b$ and check the same conclusion directly. Since $k$ merges $ub$, the case $Mg=L_a$ would compress $M$ in two steps. Only $M,L_b$ and the far containers $K$ can occur as $Mg$.

- If $Mg=M$, then $(M\setminus\{b\})g$ and $Ug$ are independent with $\alpha$-point union $L_bg$. It has at most one edge.
- If $Mg=K$, the kernel relation just proved gives $ug=bg$ and $L_bg=K$.
- If $Mg=L_b$, the preimages of the unique edge $ua$ are $a,x$. Write $v=bg\in M\setminus\{a,b\}$. For $ag=a,xg=u$, the $M$-part of $U$ maps to $U\setminus\{v\}$. Only $v$ can complete the safe output $Ug$. A point outside $W$ gives at most one external point, too few for a far exception, while $a$ or $b$ creates a $G$-edge. For $ag=u,xg=a$ the base is $M\setminus\{b,v\}$, and the same safe-row classification permits only $ug=v$ or $b$. The latter takes the $G$-nonedge $ax$ to $ub$ under $gg$, then $k$ merges it, at original word length $3\le h$. This is impossible. Both orientations therefore give $ug=bg$ and $L_bg=L_b$.

This uses the two external points of each far row and the literal word $ggk$, independently of (THC). Injectivity on $L_b$ is justified next by its reachable depth.

A shortest path from $M$ to any reachable container within $\mathcal F$ costs at most $E+1$. If the next letter compresses, $M$ compresses in at most $E+2$ steps. If it sends the container to $L_a$, append $k$ to compress $M$ in at most $E+3$ steps. Both are forbidden by $h\ge E+3$. Hence the reachable subfamily is closed under every letter without compression, contradicting synchronization.

**Example.** Let $\alpha=3$, $M=\{a,b,x\}$ and take distinct external points $u,r,v_1,\ldots,v_k$ with $k\ge2$. Let the independent pairs be precisely the three deletions of $M$, $U=\{x,u\}$ and $\{r,v_1\},\ldots,\{r,v_k\}$. All other pairs are edges of $G$. Then $M$ is uniquely maximum, $\beta=k+1$, $\tau=k+2$, the far Johnson graph is $K_k$ and each container $\{r,v_i,v_j\}$ lies entirely outside $W$. This graph illustrates arbitrary exception clique sizes beyond the matching case. Realization as $P_h$ for arbitrary $h$ is not claimed.
