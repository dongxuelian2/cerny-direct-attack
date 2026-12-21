---
id: F-TRANSVERSAL-SHORTCUT
status: refuted
statement: "For n=2m with doubleton fibers and 4≤s≤m, partial transversality permits skew-intersecting sequences of length binom(n−s+2,2)−(m+s−2), asymptotically the full Frankl bound."
requires: [D-ACTIONS]
---

# The transversal and dense independent-set skew barriers

[Route](main-subcubic.md) · Uses [D-ACTIONS](def-actions.md)

**Theorem 10 (Structural barriers for transversal exterior algebra, leaky merge-graph rigidity, and small-fibre rank-stability).**
*(Transversal and dense-independent-set skew-intersecting barriers)* *Let $Q=F_1\sqcup\cdots\sqcup F_m$ be any partition of an $n$-element set into $m\ge s\ge 4$ nonempty fibres, and put $k:=n-s$. There exists a skew-intersecting sequence $(Q\setminus S_i,B_i)_{i=1}^L$ ($|S_i|=s$, $|B_i|=2$, $B_i\subseteq S_i$, and $B_j\not\subseteq S_i$ whenever $1\le i<j\le L$) in which every $S_i$ is a partial transversal of $\{F_1,\ldots,F_m\}$ ($|S_i\cap F_r|\le 1$ for all $r$) of length*
   $$
   L=\binom{k+2}{2}-\sum_{r=1}^m\binom{|F_r|}{2}+\sum_{r=1}^{s-2}(|F_r|-1)-|F_{s-1}|\sum_{r=1}^{s-2}(|F_r|-1).
   $$
   *For doubleton fibres ($n=2m$), $L=\binom{k+2}{2}-(m+s-2)=(1-o(1))\binom{k+2}{2}$; whenever $\max_r |F_r|=o(n)$, $L=\binom{k+2}{2}-o(n^2)$. Similarly, on the antipodal band graph $G_{\mathrm{band}}(\rho)$ on $\mathbb Z/n\mathbb Z$ ($\{x,y\}\in E\iff d_{\mathbb Z/n\mathbb Z}(x,y)\ge d_0:=\lfloor\frac{1-\rho}{2}n\rfloor$, satisfying $\alpha(G_{\mathrm{band}}(\rho))\ge d_0$ with equality whenever $3d_0-2\le n$), for every $2\le s\le d_0$ there exists a skew-intersecting sequence $(Q\setminus S_i,B_i)_{i=1}^L$ in which every $S_i$ is an independent set of $G_{\mathrm{band}}(\rho)$ and $L=n(d_0-s+1)$.*

*Proof.*
Fix $a_r\in F_r$, $B_r:=F_r\setminus\{a_r\}$ for $1\le r\le s-2$, $X:=\{a_1,\ldots,a_{s-2}\}$, $W:=\bigcup_{r=s-1}^m F_r$, and $R:=\bigcup_{r=1}^{s-2} B_r$, noting $|W|+|R|=n-(s-2)=k+2$. Construct $(S_i,B_i)$ in three phases: (i) all cross-fibre pairs $B=\{x,y\}\subseteq W$ with $S(B):=X\cup\{x,y\}$; (ii) all pairs $B=\{b,y\}$ with $b\in B_r$ ($1\le r\le s-2$) and $y\in W\setminus F_{s-1}$ with $S(B):=(X\setminus\{a_r\})\cup\{b,y,a_{s-1}\}$; (iii) all cross-fibre pairs $B=\{b,b'\}\subseteq R$ with $b\in B_r,b'\in B_{r'}$ ($r<r'$) and $S(B):=(X\setminus\{a_r,a_{r'}\})\cup\{b,b',a_{s-1},a_s\}$. Every $S_i$ is an $s$-element partial transversal containing $B_i$, and for $i<j$ we have $B_j\not\subseteq S_i$ since $S_i\cap W=B_i$ in phase (i), $|S_i\cap R|=0$ vs. $\ge 1$ from (i) to (ii)–(iii), $S_i\cap R=\{b_i\}$ and $S_i\cap(W\setminus F_{s-1})=\{y_i\}$ in phase (ii), and $|S_i\cap R|\le 1$ from (i)–(ii) to (iii) with $S_i\cap R=B_i$ inside (iii). Summing $\binom{|W|}{2}-\sum_{r=s-1}^m\binom{|F_r|}{2}$, $|R|(|W|-|F_{s-1}|)$, and $\binom{|R|}{2}-\sum_{r=1}^{s-2}\binom{|F_r|-1}{2}$ gives the exact formula for $L$ via $\binom{|F_r|-1}{2}=\binom{|F_r|}{2}-(|F_r|-1)$. For the band graph, a consecutive arc of $d_0$ vertices is independent. If $3d_0-2\le n$, an independent set containing $0$ lies in the union of the positive and negative arcs of length $d_0-1$ from $0$. If the largest positive and negative distances are $p$ and $q$ (using zero for an empty arc), then $p+q\le 2d_0-2$ and $n-(p+q)\ge d_0$. Independence forces $p+q<d_0$, so the set fits into a consecutive arc of at most $d_0$ vertices. Hence $\alpha=d_0$ in this range. Ordering all chords $\{x,x+d\bmod n\}$ by increasing $d\in\{s-1,\ldots,d_0-1\}$ and setting $S:=\{x,x+1,\ldots,x+s-2,x+d\}\bmod n$ places $S$ in a circular arc of length $d<d_0$ while every other pair in $S$ has circular distance strictly less than $d$, yielding $n(d_0-s+1)$ skew pairs.

## Scope of the barriers

## Route audit: what the counterexamples actually rule out

| Route | Retained conclusion | Scope of the barrier |
| --- | --- | --- |
| Short returns to a stable image; exact fibre congruence | Theorems 1, 3, 4, 10(4) | One cheap drop and cheap congruence-class collapse are useful, but bounded short returns and exact proper fibre congruences are not guaranteed, even for simple binary DFAs. The repeated-word construction doubles length at each drop. |
| Worst-case corank and one-parameter multiscale doubling | Theorems 4, 5 | Small corank at length $n-1$ does not control all subquadratic scales. The universal Frankl–Pin floor excludes sub-$n^{1/3}$ hypotheses for the maximum corank. It does not exclude cheaper individual merge witnesses. |
| Density, degree and triangle transport | Theorems 2, 6–8, 10(3) | These constrain the stable-image fraction and improve cubic constants; no contradiction for all positive fractions is obtained. A dense graph with a large independent set, zero exact congruence and only linear backward leakage can occur even in a quadratic DFA. This example is an auxiliary graph, not a counterexample to a statement about the actual entire filtration $E_t$. |
| Frankl exterior algebra with only fibre-transversal or independent-set exclusions | Theorem 10(1) | Quadratic skew-intersecting sequences survive the static exclusions. Their realization by one coherent DFA word is not established; word dynamics remain an additional constraint. |
| Large short-word corank or small-fibre stability alone | Theorem 10(2), (4) | A double cover embeds the base compression problem despite an immediate half-rank collapse. Exact $\ell_1$ stability only measures missing fibre labels; simple examples and transverse quotients defeat an exact parallel-congruence inference. Approximate, time-controlled structure is not refuted. |

The explicit families have quadratic reset thresholds or inherit the base problem; none constitutes a cubic counterexample. The branch does not settle the subcubic problem.
