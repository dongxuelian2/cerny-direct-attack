---
id: T-JOHNSON-BOUNDARY
status: proved
statement: "In a strongly connected synchronizing DFA, H≥h+1≥2, let t≥2 independent s-sets of P_H comprise the full family F, s≥2. If their union Z is proper, none is Johnson-isolated and no P_h-independent s-set leaving Z is adjacent to F, then c(S)≤H+t−1 for every s-set."
requires: [L-JOHNSON-PREFIX, L-PREFIX-GROWTH]
---

# Saving one step by separating the external Johnson boundary

[Route](main-short-pairs.md) · Uses [L-JOHNSON-PREFIX](lem-johnson-prefix.md), [L-PREFIX-GROWTH](lem-prefix-growth.md)

<a id="problem4-johnson-exterior-boundary"></a>

**Theorem (JEB).** In a strongly connected synchronizing DFA let $G=P_h$, $h\ge1$, $H\ge h+1$ and $s\ge2$. Let $\mathcal F$ be the full family of $s$-sets independent in $P_H$ with $t=|\mathcal F|\ge2$ and $Z=\bigcup\mathcal F\subsetneq Q$. Suppose its Johnson graph has no isolated row and every $s$-set independent in $G$ meeting the complement of $Z$ has no Johnson neighbour in $\mathcal F$. Then every $s$-set $S$ satisfies

$$
                    \boxed{c(S)\le H+t-1.}             \tag{JEB}
$$

**Proof.** Suppose $c(S)\ge H+t$. All actual images through depth $t-1$ belong to $\mathcal F$. Strict growth by [PFX](lem-prefix-growth.md) gives

$$
 R_{t-1}=\mathcal F,\qquad
 R_{t-2}=\mathcal F\setminus\{P\}.                       \tag{JEB-prefix}
$$

Take $\mathcal B=R_{t-2}$ in [JPB](lem-johnson-prefix.md). The prefix relation gives $\mathcal Bf\subseteq R_{t-1}=\mathcal F$. Each $x\in Z\setminus\bigcup\mathcal B$ can occur only in the missing row $P$. Since $P$ has a Johnson neighbour $N\in\mathcal B$, necessarily $P\setminus N=\{x\}$. The other hypotheses of JPB hold by assumption, a contradiction. The proof is independent of letter corank, uniqueness of a maximum set and the number of isolated vertices.
