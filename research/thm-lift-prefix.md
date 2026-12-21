---
id: T-LIFT-PREFIX
status: proved
statement: "For the reducible path lift with m=n−4≥2, minimum time to corank at least k equals 2+binom(k−2,2) for 3≤k≤n−1."
requires: [T-RYSTSOV-LIFT]
---

# Prefix costs in the reducible Rystsov lift

[Route](main-prefix.md) · Uses [T-RYSTSOV-LIFT](thm-rystsov-lift.md)

2. **Reducible Rystsov $h=1$ lift ($\gamma=1-2/\binom{n}{2}$, $h=1$, $k_{\min}=1$).** For $m=n-4\ge 2$, partition $Q=S_0\sqcup O$ with $S_0=\{0,1,2,3\}$ and $O=\{o_1,\ldots,o_m\}$. Permutations act independently as the dihedral group on $S_0$ (via Stage 2's two generators) and $\mathrm{Sym}(O)$ (adjacent swaps), while $b$ maps $\{0,1\}\mapsto 0$, $\{2,3\}\mapsto o_1$, $o_1\mapsto 1$, and fixes $O\setminus\{o_1\}$. Its exact profile is $\lambda_0=0$, $\lambda_1=\lambda_2=1$, and
   $$
   \lambda_k = 2 + \binom{k-2}{2}, \qquad 3\le k\le n-1.
   $$
   Measure exterior hole weight by summing the indices of holes in $O$. Every letter increases this weight by at most $1$. The first $b$ preserves $O$, and any word containing at least one $b$ leaves at most two points inside $S_0$. For $k\ge 3$, consider the first step crossing corank $k$, from preimage $X'$ to $X=X'b$.
   - If $|X\cap S_0|=2$, then $O\setminus X$ holds at least $k-2$ holes, forcing cost at least $1+\binom{k-1}{2}$.
   - If $|X\cap S_0|=1$, then $|O\setminus X|\ge k-3$, and no positive exterior weight increment occurred on the final $b$: whenever $o_1\in X'$ without an edge entering $o_1$ from $S_0$, a second point from $\{0,1\}$ would be needed to lose rank (making two inside outputs), whereas if $o_1$ arrived from $\{2,3\}$ without losing rank elsewhere, total weight would remain unchanged or drop; checking explicitly shows $o_1\in X'$ without loss forces an inside merge, while $o_1\notin X'$ yields zero new exterior holes on the last step.
   - If $X\subseteq O$ (zero inside outputs), every point of $\{0,1\}$ is absent from $X'$ (mapping to $0\in S_0$) and $o_1\notin X'$ (mapping to $1\in S_0$). Because $b$ is injective on $O\setminus\{o_1\}$ and $|X'|>|X|$, $X'\cap\{2,3\}$ is nonempty, forcing $o_1\in X$. Hence $X'\cap O=X\setminus\{o_1\}$ has cardinality at most $n-k-1=m+3-k$, so at least $k-3$ exterior holes already existed in $X'$ prior to the final $b$.
   Charging the initial and terminal $b$'s separately from at least $\binom{k-2}{2}$ exterior increments proves the lower bound. Equality uses $bb$ at $k=3$, and for $k\ge 4$ walks $o_1,\ldots,o_{k-3}$ successively into $o_1$ before applying $b$ while preserving a safe $S_0$ pair, finishing with one final $b$. Moreover, the alternating vector on $S_0$ gives $h=1$, every inside diagonal pair is absent from rank-two images so $P=\binom{n}{2}-2$, and $o_1\mapsto 1$ immediately before closing realizes a singleton rank-two fibre ($k_{\min}=1$).

Every fixed $0<\varepsilon<1$ in all three families gives $\lambda_{\lceil\varepsilon n\rceil}=\frac12\varepsilon^2 n^2+O(n)$, because each non-fold increments the additive exterior hole weight by at most $1$. By contrast, bounded-alphabet and permutation-cycle mechanisms compress holes in parallel:
