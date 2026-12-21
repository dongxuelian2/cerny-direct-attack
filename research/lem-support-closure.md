---
id: L-SUPPORT-CLOSURE
status: proved
statement: "In the strongly connected unique-maximum setting, close M by adjoining sole outside points of exceptions. If the closure is proper and remaining exceptions are pairwise Johnson-nonadjacent then c(S)≤h+β+2 for every (α−1)-set."
requires: [T-UNIQUE-MAXIMUM, L-EXCEPTION-CONTAINERS, L-SUPPORT]
---

# Pointwise closure of the support

[Route](main-short-pairs.md) · Uses [T-UNIQUE-MAXIMUM](thm-unique-maximum.md), [L-EXCEPTION-CONTAINERS](lem-exception-containers.md), [L-SUPPORT](lem-support.md)

<a id="problem4-exception-support-bootstrap"></a>

**Theorem.** Assume strong connectivity and synchronization. Let $h\ge1$, and let $G=P_h$ have a unique maximum independent set $M$, $|M|=\alpha\ge3$, with near-maximum exceptions $B_1,\ldots,B_\beta$. Start with $W=M$. Whenever some $B_i$ has just one point outside $W$, add that point. Continue until no addition is possible. The least closure is independent of the order of additions. Suppose the resulting $W\ne Q$ and no two exceptions still outside $W$ are Johnson-adjacent, meaning

$$
 |B_i\cup B_j|\ne\alpha
 \quad\text{whenever }B_i\not\subseteq W,\ B_j\not\subseteq W,
 \ i\ne j.                                               \tag{BJ0}
$$

Then $c(S)\le h+\beta+2$ for every $(\alpha-1)$-set $S$. In particular $\tau(G)\ge\beta+1$ guarantees $W\ne Q$, since each exception triggers at most one addition and $|W\setminus M|\le\beta$.

*Proof.* Suppose $c(S)\ge h+\beta+3$ and use the $\beta+2$ safe rows of [ES](lem-exception-containers.md). At termination every exception either lies in $W$ or has at least two points outside. A near-maximum row contained in $W$ and one crossing out of it have union of size at least $\alpha+1$. Condition (BJ0) excludes an $\alpha$-point union of two far exceptions. Thus all $\alpha$-sets with at most one edge lie inside $W$, giving $Mf\subseteq W$ for every letter.

In the actual order of addition let the new points be $v_1,\ldots,v_r$ and the triggering rows $B_{i_1},\ldots,B_{i_r}$. Suppose $M,v_1,\ldots,v_{j-1}$ all map into $W$. Every point of $B_{i_j}$ except $v_j$ then maps there. If $v_jf\notin W$, the safe row $B_{i_j}f$ has just one point outside $W$, impossible in the full near-maximum family. Thus $v_jf\in W$. Induction gives $Wf\subseteq W$, a proper closed state set contradicting strong connectivity.

Consequently for any $\beta$ with $\tau\ge\beta+1$, a counterexample with $c(S)\ge h+\beta+3$ must leave an edge in the Johnson graph of the remaining exceptions after pointwise closure. Together with (ECC), this locates the difficulty in the interaction of one-point exchange support and adjacent far exceptions, independently of the number of isolates and the labelling of the core.
