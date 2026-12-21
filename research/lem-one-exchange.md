---
id: L-ONE-EXCHANGE
status: proved
statement: "In a graph of independence number α≥3, no α-set induces exactly one edge iff for every edge xy the common non-neighbours of x,y have independence number ≤α−3."
requires: [T-MAXIMUM-CLOSURE]
---

# Structure of the one-exchange graph of near-maximum independent sets

[Route](main-short-pairs.md) · Uses [T-MAXIMUM-CLOSURE](thm-maximum-closure.md)

<a id="problem4-near-maximum-exchange-structure"></a>

Keep $\alpha\ge3$ and set $s=\alpha-1$. The following four conditions on $G$ are equivalent.

1. (SE0) holds, so no $\alpha$-set induces exactly one edge.
2. For each edge $xy$, the common non-neighbourhood $R_{xy}=Q\setminus(N_G[x]\cup N_G[y])$ satisfies $\alpha(G[R_{xy}])\le\alpha-3$, with independence number zero on the empty vertex set.
3. If independent $s$-sets $X,Y$ satisfy $|X\cap Y|=s-1$, then $X\cup Y$ is independent.
4. Any two distinct maximal independent sets of size at least $s$ meet in at most $s-2$ points.

Conditions 1 and 2 agree because an $\alpha$-set with exactly one edge consists of that edge and $\alpha-2$ independent points in its common non-neighbourhood. Conditions 1 and 3 agree because the only possible edge in the union joins the two exchanged points. Under 4, maximal independent extensions of $X,Y$ must coincide, proving 3. Conversely, suppose distinct maximal independent sets $I,K$ have $s-1$ common points forming $A$. For any $x\in I\setminus K$ and $y\in K\setminus I$, apply 3 to $A\cup\{x\}$ and $A\cup\{y\}$ to exclude $xy$. Thus $I\cup K$ is independent, contradicting maximality and proving 4.

Form a graph on all independent $s$-sets by joining sets differing by one exchange. Under these equivalent conditions it is the disjoint union of $p$ copies of $K_\alpha$ and $\beta_s$ isolates. The single deletions of each maximum independent set form one $K_\alpha$. The remaining independent $s$-sets have no extension and no neighbour. Here *maximal* means no state can be added while *maximum* means cardinality $\alpha$. Thus (SE1) simplifies at size just below maximum to

$$
 \boxed{|S|=\alpha-1\quad\Longrightarrow\quad
 c(S)\le h+3p+\beta_{\alpha-1}-1.}                     \tag{SE2}
$$

This gives a directly checkable graph criterion. It explains a common analytic argument for several small domains. The slow orbit first fills the later deletion rows and local pair safety then forces every original letter to preserve the entire maximum family. Apply this argument only to families satisfying the exchange condition.

**A witness to the limitation.** On six core points let the independent pairs be exactly $01,02,12,03,45$, with all other pairs edges. The only maximum independent set is $012$. The independent pairs with no extension are $03,45$, yet $023$ has precisely the edge $23$, violating (SE0). This graph occurs in a low-cover domain at layer seven. It supplies no actual slow synchronizing automaton. Adjoining arbitrary common isolates $J$ still violates (SE0), since $023\cup J$ is an $\alpha$-set with one edge. Uniqueness of the maximum set and $\beta=2$ alone are insufficient for (SE2). The [two-exception theorem](thm-two-exceptions.md#problem4-two-exception-closure) permits this obstruction, using support closure under actual letters and two-set image families to give an analytic proof throughout the branch.
