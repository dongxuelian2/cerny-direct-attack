---
id: T-DELETION-OBSTRUCTION
status: proved
statement: "Let a strongly connected synchronizing DFA have rt≥εn³, 0<ε≤1/2, n≥4/ε. Set k=⌈εn⌉, x=εn²/8 and H=⋂ G(B) over all B whose finite pair merging lengths are ≤x. Then the k-clique indicators of H span ℝⁿ and every such B has r(B)>k. There are at least x distinct pairs e of different merging lengths above 2x such that every word through length x takes e into a k-clique of H. For these same e at every integer radius t≥0 at most (12/ε)(2t+1) pairs have merging length within t of μ(e)."
requires: [D-DELETION-KERNELS, T-DELETION-CLIQUES, T-PAIR-RETURN-COVER]
---

# A common obstruction across all short deletion actions

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[T-DELETION-CLIQUES](thm-deletion-cliques.md) and
[T-PAIR-RETURN-COVER](thm-pair-return-cover.md)

Write $N=\binom n2$. Use $J_i$ and $t_j$ from the clique bound, with
$h=\lfloor x\rfloor$. Since $t_j$ decreases weakly with $j$ and each
$t_j\le N$,

$$
 \varepsilon n^3\le (k-2)N+(n-k+1)t_k,\qquad
 t_k\ge \varepsilon n^2/2=4x.
$$

Here $k-2\le\varepsilon n$ and $n-k+1\le n$. In particular
$t_k>h+n-1$ by the size assumption. The spanning argument gives
the full span on $k$-cliques. No chosen restriction can have rank
less than $k$ by the clique bound, or equal to $k$ by the class-difference
equation. Thus **any** subalphabet of minimum rank at most $k$ already
has a pair of finite merging length greater than $x$ in that subalphabet.

Take one pair $e_i$ in a $k$-clique of $J_i$ with merging length $i$
for every $2x<i\le t_k$, as in the clique bound. There are at least
$2x$ such indices. A word of length $\ell\le x$ maps the whole clique
injectively into $J_{i-\ell}\subseteq H$. Remove the exceptional centres
in the integer interval estimate of the distance cover with
$A=12/\varepsilon$. This discards at most $3N/A\le x$ indices and
gives all the conclusions on the remaining pairs.

These pairs are simultaneous witnesses for the full alphabet and for
the chosen family of restrictions. In particular all words of length
at most $x$ that have a return of length at most $t$ on one of these
pairs and cost at most $t$ themselves reach at most
$(12/\varepsilon)(2t+1)$ different pairs from it. This conclusion
uses neither a common inverse word nor a common starting word for the
different pairs.

For a hypothetical sequence with positive cubic delay one can first
apply the [iterated sink reduction](lem-deletion-sink.md), reducing
the constant by at most a factor of two for large orders. Then all
these conclusions coexist with minimality, the
[dimension inequalities](thm-minimal-alphabet.md), the
[intersection bound](thm-pair-incidence.md) and the
[point stabilizer constraints](thm-pair-stabilizers.md) on the same
automata.
