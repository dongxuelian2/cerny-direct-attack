---
id: T-PHASE-CAP
status: proved
statement: "With |S|≥εn, c(S)≥Tn², |v|=o(n²), A=Qv of density 1−a and b(k)=o(n) throughout k=o(n²), the onset τ* of positive normalized fast degree on A satisfies min(τ*,T)≤min(a²,a/2)."
requires: [L-STABLE-OBSTRUCTION]
---

# Transported sparsity and the phase-transition cap $\min(\tau_*,T)\le\min(a^2,a/2)$

[Route](main-subcubic.md) · Uses [L-STABLE-OBSTRUCTION](lem-stable-obstruction.md)

**Theorem 2 (Transported sparsity and the phase-transition cap $\min(\tau_*,T)\le\min(a^2,a/2)$).** *Assume the cubic-obstruction setting of `### Necessary structure for quadratic compression times`: along a subsequence of strongly connected synchronizing $n$-state DFAs, sets $S_n\subseteq Q_n$ satisfy $|S_n|\ge\varepsilon n$ and $c(S_n)\ge Tn^2$, and words $v=v_n$ satisfy $|v|=o(n^2)$, $A=Qv$, $m=|A|=(1-a+o(1))n$ with $0<a\le 1-\varepsilon$, and $b(k)=m-\min_{|w|\le k}|Awv|=o(n)$ for every $k=o(n^2)$. Let $f_A(t)=\lim_{n\to\infty} M_{\lfloor tn^2\rfloor}(A)/n$ on continuity points and set $\tau_*:=\sup\{t>0:f_A(t)=0\}\in(0,1/2]$. Then for every fixed $t\in(0,\tau_*)$:*
1. *every word $w$ with $|w|=o(n^2)$ satisfies $|Aw|=(1-a+o(1))n$ and $\Delta(E_{\lfloor tn^2\rfloor-|w|}[Aw])=o(n)$;*
2. *every state $z\in Q$ satisfies $\deg_{E_{\lfloor tn^2\rfloor-(n-1)}}(z)\le an+o(n)$;*
3. *the global merge graph satisfies $|E_{\lfloor tn^2\rfloor-(n-1)}|\le\min(a^2,a/2)\,n^2+o(n^2)$, and consequently*
   $$
   \min(\tau_*,\,T)\le\min\Bigl(a^2,\,\frac{a}{2}\Bigr).
   $$

*Proof.* Fix $t\in(0,\tau_*)$, so $M_{\lfloor tn^2\rfloor}(A)=\Delta(E_{\lfloor tn^2\rfloor}[A])=o(n)$. For any word $w$ of length $k=o(n^2)$, $|Aw|\ge |Awv|\ge m-b(k)=(1-a+o(1))n$. Given any $z\in Aw$, fix $x\in A$ with $xw=z$. Each neighbor $y'\in N_{\lfloor tn^2\rfloor-k}(z)\cap Aw$ lifts to a state $y\in A\setminus\{x\}$ with $yw=y'$; concatenating $w$ with a word of length at most $\lfloor tn^2\rfloor-k$ merging $y'$ and $z$ merges $x$ and $y$ within $\lfloor tn^2\rfloor$ letters. Distinct $y'$ lift to distinct $y$, yielding
$$
|N_{\lfloor tn^2\rfloor-k}(z)\cap Aw|\le \Delta(E_{\lfloor tn^2\rfloor}[A])=o(n).
$$
For an arbitrary state $z\in Q$, strong connectivity provides a word $w$ of length $k\le n-1$ mapping a state of $A$ to $z$, so $z\in Aw$ and monotonicity in time gives
$$
\deg_{E_{\lfloor tn^2\rfloor-(n-1)}}(z)\le \deg_{E_{\lfloor tn^2\rfloor-k}}(z)\le |Q\setminus Aw|+|N_{\lfloor tn^2\rfloor-k}(z)\cap Aw|\le an+o(n).
$$
Write $G=E_{\lfloor tn^2\rfloor-(n-1)}$, partition $Q=A\sqcup B$ with $|B|=(a+o(1))n$, and denote by $d_A(b),d_B(b)$ the degrees of $b\in B$ into $A,B$ in $G$. Then $e_G(A)=o(n^2)$, $d_A(b)+d_B(b)\le an+o(n)$, and $d_A(b)\le |A|=(1-a+o(1))n$. Averaging yields
$$
d_A(b)+\frac12 d_B(b)=\frac12\bigl(d_A(b)+d_B(b)\bigr)+\frac12 d_A(b)\le\frac{a+\min(a,1-a)}{2}\,n+o(n)=\min\Bigl(a,\,\frac12\Bigr)n+o(n).
$$
Summing over $b\in B$ gives $|E(G)|=e_G(A)+\sum_{b\in B}\bigl(d_A(b)+\frac12 d_B(b)\bigr)\le \min(a^2,a/2)\,n^2+o(n^2)$. Since a shortest word merging a pair in $S_n$ realizes every edge count $|E_i|\ge i$ for $1\le i\le\lfloor Tn^2\rfloor$, taking $t\uparrow\min(\tau_*,T)$ proves $\min(\tau_*,T)\le\min(a^2,a/2)$. $\square$
