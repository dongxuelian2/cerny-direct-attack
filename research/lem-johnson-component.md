---
id: L-JOHNSON-COMPONENT
status: proved
statement: "For d≥1 with c(S)>d+1, Johnson connectivity of R_d propagates to R_{d+1}. In a synchronizing DFA R_d cannot be a full component of R_{d+1}."
requires: [L-PREFIX-GROWTH, L-JOHNSON-MAP]
---

# Connectivity and component closure under actual prefixes

[Route](main-short-pairs.md) · Uses [L-PREFIX-GROWTH](lem-prefix-growth.md), [L-JOHNSON-MAP](lem-johnson-map.md)

<a id="problem4-johnson-component-prefix"></a>

**Propagation.** Let $d\ge1$ and suppose every row in $R_{d+1}$ is uncompressed. If the Johnson graph of $R_d$ is connected then the Johnson graph of $R_{d+1}$ is connected. Indeed, [JMAP](lem-johnson-map.md) makes each $R_df$ connected. It meets $R_d$ at $Sf\in R_1\subseteq R_d$, so $R_{d+1}=R_d\cup\bigcup_fR_df$ is connected. This uses neither synchronization nor strong connectivity.

Conversely, a disconnected later layer forces every earlier positive-depth prefix to be disconnected. In particular, if a disconnected layer lies in the union of an isolated row $B$ and a Johnson clique, then $B\in R_1$. Otherwise $R_1$ would lie in the clique and be connected. This locates some second-layer anchors already at depth one.

**Component closure (JCP).** In a synchronizing DFA let $s=|S|\ge2$, $d\ge1$ and suppose every row of $R_{d+1}$ still has $s$ points. If $R_d$ is an entire connected component of the Johnson graph of $R_{d+1}$, then every original letter satisfies

$$
                         R_df\subseteq R_d.            \tag{JCP}
$$

**Proof.** Propagation gives just one component in $R_{d+1}$. Completeness of the component yields $R_{d+1}=R_d$. Every letter therefore preserves this uncompressed family, contradicting synchronization.

The restriction $d\ge1$ is necessary. The four-state letters $f=[2,3,1,0]$ and $g=[0,1,0,0]$ with $S=\{0,1\}$ give a strongly connected synchronizing DFA. Here $R_0$ is a Johnson component of $R_1$, yet $Sf\notin R_0$. The missing inclusion is $Sf\in R_d$. In the same example $R_0$ is connected and $R_1$ disconnected, showing that propagation also requires $d\ge1$.
