---
id: L-PAIR-GEODESIC
status: proved
statement: "For a nonempty family P of pairs in P_h of a synchronizing DFA, if every letter image in P_{h−1} of each pair of P outside P₁ belongs to P, all pairs of P merge within |P|."
requires: [D-AVOID-COMPRESS]
---

# Shortest-path closure in the short-pair graph

[Route](main-short-pairs.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-pair-geodesic-closure"></a>

**Lemma.** In a synchronizing automaton let $d(p)$ be the shortest merge length of a pair $p$, and let $G=P_h$. Choose a nonempty finite pair family $\mathcal P\subseteq G$. Suppose for every $p\in\mathcal P\setminus P_1$ and original letter $f$, whenever $pf$ is a pair in $P_{h-1}$ we have $pf\in\mathcal P$. Then

$$
 \boxed{d(p)\le|\mathcal P|\quad(p\in\mathcal P).}       \tag{PGC}
$$

*Proof.* Along a shortest merging word for $p$, distance decreases by exactly one at each step. Every nonterminal target pair thus belongs to $P_{h-1}$. The hypothesis keeps the path inside $\mathcal P$ until it reaches $P_1$, with one last letter to merge. A shortest path cannot repeat a pair, so its total length is at most $|\mathcal P|$. Closure under all successors in $G$ is a stronger sufficient condition. Neither an exit from $G$ nor a move to a boundary edge of distance exactly $h$ can be the next step of this shortest path. Strict inner-layer closure suffices without strong connectivity or a letter corank bound.
