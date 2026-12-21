---
id: T-PRIVATE-DELETION
status: proved
statement: "In the strongly connected synchronizing common-hole case k≥3,h≥1 with full safe |A|-family {B_i,C_i,C_j} through h+2, i≠j, every |A|-set compresses within h+4."
requires: [T-COMMON-HOLE, L-JOHNSON-COMPONENT, L-JOHNSON-PREFIX]
---

# One private deletion and two exceptions

[Route](main-short-pairs.md) · Uses [T-COMMON-HOLE](thm-common-hole.md), [L-JOHNSON-COMPONENT](lem-johnson-component.md), [L-JOHNSON-PREFIX](lem-johnson-prefix.md)

<a id="problem4-common-hole-one-deletion-B"></a>

**Theorem.** For a strongly connected synchronizing automaton with the [common-hole graph](thm-common-hole.md) $G=P_h$, $k\ge3,h\ge1$, suppose the full family of independent $(\alpha-1)$-sets of $P_{h+2}$ is

$$
 E=\{B_i,C_i,C_j\},\qquad B_i=M\setminus\{w_i\},\quad i\ne j,
$$

Then every $(\alpha-1)$-set $S$ satisfies

$$
 \boxed{c(S)\le h+4.}                                  \tag{CHB}
$$

No upper bound on letter corank or isolates is needed, and $S$ need not be reachable.

**Proof by component closure and external separation.** Suppose $c(S)\ge h+5$. By (PFX), $R_2=E$ and $|R_1|=2$. The Johnson graph on $E$ consists of the edge $B_i$–$C_i$ and the isolated row $C_j$. [Connectivity propagation](lem-johnson-component.md) forces $C_j\in R_1$, so $R_1$ misses $B_i$ or $C_i$. The missing row has a Johnson neighbour in $R_1$, verifying condition 1 of (JPB).

Let $Z=\bigcup E=M\cup\{u_i,u_j\}$. Since $k\ge3$, $Z\subsetneq Q$. The only near-maximum rows of $G$ containing an external point are $C_t$ for $t\ne i,j$, each meeting every row of $E$ in $\alpha-3$ points. They have no Johnson neighbour in $E$. Apply [JPB](lem-johnson-prefix.md) with $H=h+2,\mathcal F=E,\mathcal B=R_1$. The remaining conditions follow from $R_1 f\subseteq R_2=E$, giving the contradiction and proving (CHB). The argument is independent of the preceding star, (CHL) and a letterwise classification of exits for the three possible first layers. Isolates remain in $M$ throughout. All quantifiers and original letter costs are retained.
