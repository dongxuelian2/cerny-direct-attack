---
id: L-TRAJECTORY-RANK
status: proved
statement: "In a strongly connected synchronizing DFA, the real span V_i of χ_S D_w for |w|≤i and nonempty S has dimension ≥min(i+1,n). A plateau forces V_i=ℝⁿ."
requires: [D-AVOID-COMPRESS]
---

# Trajectory spaces from a fixed initial set and a common entrance

[Route](main-short-pairs.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-trajectory-rank-growth"></a>

Let $|S|=s\ge2$, let $D_w$ be the transition matrix of a word, and put $V_i=\operatorname{span}_{\mathbb R}\{\chi_S D_w:|w|\le i\}$. Always $V_{i+1}=V_i+\sum_f V_iD_f$. A single plateau makes the space invariant under every letter, so the plateau is permanent. In a strongly connected synchronizing automaton, after a reset to one state we can reach any state. The eventual space contains every $s e_q$. Hence there is no plateau before $V_i=\mathbb R^Q$, and $\dim V_i\ge\min(i+1,n)$. The identification $\chi_S D_w=\chi_{Sw}$ with a zero-one row of an actual image is guaranteed only for $i<c(S)$ and $|w|\le i$.

**Without strong connectivity.** If a linear space $W$ contains no reset row $s e_q$, synchronization alone prevents a plateau while $V_i\subseteq W$, giving $\dim V_i\ge i+1$. In particular this applies to rows of constant mass one on a block of at least two points, using the homogeneous relation between block and total mass.

**Entry from a common part.** If every letter has corank at most one, $\dim(V_i D_f)\ge\dim V_i-1$. Suppose all images through depth $d<c(S)$ lie in $\mathcal F=\{J\cup E:E\in\mathcal E_0\}$, with the core disjoint from $J$. If some $j\in J\ne\varnothing$ maps under $f$ to a core point $z$, then $V_{d-1}D_f$ is spanned by rows of $\mathcal F$ containing $z$. Such an entry is impossible if there are at most $t$ such rows and $\dim V_{d-1}-1>t$. This uses the trajectory of a single $S$. Reachability of the whole static safe family is unnecessary.
