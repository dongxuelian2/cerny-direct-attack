---
id: L-IMAGE-COMPRESSION
status: proved
statement: "In a strongly connected synchronizing n-state DFA, every word image A=Qv of size m≥2 satisfies c(A)≤n−m+1+|v|."
requires: [D-ACTIONS]
---

# Compressing a stable word image

[Route](main-subcubic.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-multiscale-merge-graphs--transversal-sparsity-congruence-and-binary-irreducible-family"></a>

**Research status.** The target is an unconditional subcubic reset bound, not a smaller positive cubic constant. The retained argument has three layers: (i) stable-image compression and transport (Theorems 1–3, 6–8); (ii) multiscale matching and its corank hypotheses (Theorems 5 and 9); (iii) counterexamples delimiting the methods (Theorems 4 and 10). The proof of Theorem 9 is the principal positive reduction. The route audit below separates proved barriers from hypotheses that have not been exhausted.

**Theorem 1 (Subquadratic compression of stable word images).** *Let $\mathcal A=(Q,\Sigma,\delta)$ be a strongly connected synchronizing $n$-state DFA, and let $v\in\Sigma^*$ have image $A=Qv$ of cardinality $m=|A|\ge 2$. Then*
$$
c(A)\le (n-m+1)+|v|.
$$
*In particular, for every rank-stable image with $|v|=o(n^2)$, the graph $E_{n+|v|}[A]$ has at least one edge, and iterating $v_0=v$, $v_j=v_{j-1}w_j v_{j-1}$ with $|w_j|\le n-|Qv_{j-1}|+1$ produces words of length $|v_j|\le 2^j(|v|+n)$ satisfying $|Qv_j|\le m-j$ until rank one is reached. For linear-sized images, $j_n=\lfloor\frac12\log_2(n^2/(|v|+n))\rfloor=\omega(1)$ drops cost $o(n^2)$ letters. If $|v|+n=O(n^{2-\delta})$ for a fixed $\delta>0$, this gives $\Omega(\log n)$ drops.*

*Proof.* If $|Av|<m$, then $v$ merges a pair of distinct states in $A$, giving $c(A)\le |v|$. Assume $|Av|=m$, so $A$ is a transversal of the $m$ nonempty fibres of $v$ and $Av=A$. Let $M_w$ denote the right pushforward operator on row vectors $u\in\mathbb R^Q$, defined by $(uM_w)_q=\sum_{p\in Q:\,pw=q} u_p$, so $\mathbf 1_S M_w=\mathbf 1_{Sw}$ whenever $w$ is injective on $S$. Because $Qv=A$, the image of $M_v$ spans $\mathbb R^A$ and $\dim\ker(M_v)=n-m$.

Suppose $|Awv|=m$ for every word $w$ of length at most $n-m+1$. Every such $w$ maps $A$ injectively onto a transversal of the $m$ fibres of $v$, forcing $Awv=Qv=A$ and $\mathbf 1_A M_w M_v=\mathbf 1_{Aw}M_v=\mathbf 1_A=\mathbf 1_A M_v$. Setting $f_w:=\mathbf 1_A M_w-\mathbf 1_A$, we obtain $f_w\in\ker(M_v)$ for all $|w|\le n-m+1$. For every $w\in\Sigma^*$ and every letter $x\in\Sigma$,
$$
f_{wx}=\mathbf 1_A M_{wx}-\mathbf 1_A=(\mathbf 1_A M_w-\mathbf 1_A)M_x+(\mathbf 1_A M_x-\mathbf 1_A)=f_w M_x+f_x.
$$
Put $V_j=\operatorname{span}\{f_w:|w|\le j\}$. Because $V_0=\{0\}\subseteq V_1\subseteq\cdots\subseteq V_{n-m+1}\subseteq\ker(M_v)$ is an ascending chain of subspaces inside an $(n-m)$-dimensional space, $V_{j+1}=V_j$ holds for some $0\le j\le n-m$. By the recursion $f_{wx}=f_w M_x+f_x$, the subspace $V_j$ contains $V_1$ and is invariant under right multiplication by every $M_x$, so $f_w\in V_j\subseteq\ker(M_v)$ for every word $w\in\Sigma^*$. Taking a reset word $w$ sending $Q$ to $\{q\}$ gives $f_w M_v=m\delta_{qv}-\mathbf 1_A\ne 0$ (since $m\ge 2$), contradicting $f_w\in\ker(M_v)$. Thus some word $w$ of length at most $n-m+1$ satisfies $|Awv|<m$, proving $c(A)\le |wv|\le (n-m+1)+|v|$. Iterating $v_j=v_{j-1}w_j v_{j-1}$ with $|w_j|\le n-|Qv_{j-1}|+1\le n$ yields $|v_j|\le 2|v_{j-1}|+n\le 2^j(|v|+n)$ and $|Qv_j|\le m-j$. $\square$
