---
id: L-JOHNSON-PREFIX
status: proved
statement: "Let F be all independent s-sets of P_H with proper union Z, H≥h+1, h≥1. If no P_h-independent s-set leaving Z is adjacent to F and B⊆F supplies every point outside ∪B in Z by an exchange from B into F, strong connectivity precludes Bf⊆F for every letter f."
requires: [L-JOHNSON-MAP, L-SUPPORT]
---

# A prefix support test for the external Johnson boundary

[Route](main-short-pairs.md) · Uses [L-JOHNSON-MAP](lem-johnson-map.md), [L-SUPPORT](lem-support.md)

<a id="problem4-johnson-prefix-exterior"></a>

**Lemma (JPB).** In a strongly connected DFA let $G=P_h$, $h\ge1$ and $H\ge h+1$. Let $\mathcal F$ be the full family of $s$-sets independent in $P_H$ and let $Z=\bigcup\mathcal F\subsetneq Q$. Take a nonempty $\mathcal B\subseteq\mathcal F$ with $W=\bigcup\mathcal B$. Suppose $\mathcal Bf\subseteq\mathcal F$ for each original letter $f$, and assume both conditions below.

1. For every $x\in Z\setminus W$ there are Johnson neighbours $P\in\mathcal F$ and $N\in\mathcal B$ with $P\setminus N=\{x\}$.
2. Every $s$-set independent in $G$ containing a state outside $Z$ has no Johnson neighbour in $\mathcal F$.

These hypotheses are inconsistent.

**Proof.** We have $Wf\subseteq Z$. If $f$ sends some $x\in Z\setminus W$ outside $Z$, choose $P,N$ as in condition 1. Since $P$ is independent in $P_H$ and $H\ge h+1$, the image $Pf$ is uncompressed and independent in $G$. The image $Nf\in\mathcal F$ is also uncompressed. By [JMAP](lem-johnson-map.md) they coincide or are Johnson neighbours. The former is impossible because $Pf$ contains an external point while $Nf\subseteq Z$. Adjacency violates condition 2. Thus $Zf\subseteq Z$, contradicting [SUP](lem-support.md). The argument allows several rows in $\mathcal F\setminus\mathcal B$ and requires no connectivity of the Johnson graph.

**Single-letter version.** To obtain $Zf\subseteq Z$ it suffices that every row in $\mathcal F$ has an image under $f$ of the same size independent in $G$, that $\mathcal Bf\subseteq\mathcal F$, and that conditions 1 and 2 hold. This works without strong connectivity, synchronization, completeness of the safe family or any realization by $P_H$. In particular, if $\mathcal F$ has no Johnson-isolated row and $f$ sends at most one row outside $\mathcal F$, take $\mathcal B$ to consist of the surviving rows. Condition 1 holds automatically. Hence, subject to the other hypotheses, an exit from the support requires at least two rows to leave. Strong connectivity is used only to rule out closure of the support under all letters.
