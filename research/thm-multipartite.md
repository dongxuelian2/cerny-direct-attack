---
id: T-MULTIPARTITE
status: proved
statement: "In a synchronizing DFA with P_h a complete multipartite graph on ≥2 parts plus isolates J, h≥1, largest part b≥3, p parts of size b and q of size b−1, every (b+|J|−1)-set compresses within h+3p+q−1."
requires: [L-ONE-EXCHANGE]
---

# Near-maximum compression for complete multipartite cores

[Route](main-short-pairs.md) · Uses [L-ONE-EXCHANGE](lem-one-exchange.md)

<a id="problem4-multipartite-near-maximum-bound"></a>

**Corollary under synchronization.** Let $G=P_h=K_{b_1,\ldots,b_t}\sqcup J$ have $t\ge2$, $h\ge1$ and largest part size $b\ge3$. Let $p$ count parts of size $b$ and $q$ parts of size $b-1$. All other parts may be arbitrarily smaller. Every set of size $s=b+|J|-1$ satisfies

$$
 \boxed{c(S)\le h+3p+q-1.}                             \tag{MPN}
$$

*Proof.* Here $\alpha=b+|J|$. The $p$ maximum sets consist of a largest part together with $J$. Every independent $s$-set either extends to one of these or is a part of size $b-1$ together with $J$, giving $\beta_s=q$. Every $\alpha$-set has at least $b\ge3$ core points. If it contains a cross edge then a third core point supplies a second cross edge. Thus (SE0) holds and (SE2) applies. This includes rows obtained by deleting an isolate. Neither pointwise fixation of $J$ nor strong connectivity is needed.

For every smaller $2\le s<\alpha$, (SE1) also applies with the exact counts

$$
 \beta_s=\sum_{b_i<b}\left[\binom{b_i+|J|}{s}-\binom{|J|}{s}\right],
 \qquad
 A_s=\binom{b+|J|}{s}-\binom{b+|J|-2}{s-2}.
$$

Each term subtracts subsets consisting entirely of isolates. The remaining sets contain a core point, belong to a unique smaller part with $J$ adjoined and cannot extend to any maximum set. The subtraction vanishes for $s>|J|$ and avoids repeated counting of common isolate subsets for $s\le|J|$. These binomial bounds can grow with $|J|$. They yield neither a general linear bound for arbitrary codimension nor optimality for all parameters.
