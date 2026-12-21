---
id: T-HEAD-CIRCULAR
status: proved
statement: "For reducible E₂ with an original n-cycle and maximum letter corank K, rt≤(n−1)²−(K−1)<(n−1)². The bound d² holds for h=1 and for h=2 with radical polynomial Φ₃ or Φ₄."
requires: [D-RADICAL-HEAD, T-SUPPORT-ESCAPE]
---

# Cyclotomic cut divisibility and circular reducible $\mathcal E_2$

[Route](main-e2.md) · Uses [D-RADICAL-HEAD](def-radical-head.md), [T-SUPPORT-ESCAPE](thm-support-escape.md)

**Theorem (Cyclotomic cut divisibility and circular reducible $\mathcal E_2$).** *Let $a\in\Sigma$ be an $n$-cycle ($U_T=Q$), and let $F_T(x)=\prod_{k\mid n,\,k>1}\Phi_k(x)^{\epsilon_k}$ ($\epsilon_k\in\{0,1\}$) be the characteristic polynomial of $a|_T$. A cut $S\subset Q$ satisfies $\mathbf 1_S\perp T$ iff $F_T(x)\mid\sum_{i\in S}x^i$ in $\mathbb Z[x]$, forcing $M=F_T(1)\mid |S|$. Furthermore:*
1. *For every $h\ge 1$, letting $K=\max_{b\in\Sigma}(n-|Qb|)$, $\operatorname{rt}(A)\le (n-1)^2-(K-1)\le (n-1)^2-(\lceil u_{\min}/2\rceil-1)<(n-1)^2$, with $u_{\min}\ge n/h$.*
2. *For $h=1$, $\operatorname{rt}(A)\le d^2$. For $h=2$, $\operatorname{rt}(A)\le n^2-\tfrac72 n+3<(n-1)^2$, tightening to $\operatorname{rt}(A)\le d^2$ when the radical polynomial is $\Phi_3$ or $\Phi_4$.*
3. *For $h=2$ with radical $\Phi_6$ ($6\mid n$), $u_{\min}=2n/3$ gives universal saving $\ge n/3-1$. Moreover, if $n\ge 18$ and a $T$-killing word $b$ has every fibre of even size, setting $Y=Qb$, $p_y=|b^{-1}(y)|/n$, and $f=M_b\mathbf 1_S-p(S)\mathbf 1\in W_{\mathcal F}$ (for $\emptyset\ne S\subsetneq Y$) gives $P(a)f=0$ with nonnegative coefficients ($c_j>0$ on $\operatorname{supp}(P)$, $0\in\operatorname{supp}(P)$), using $P(x)=(1+x+\cdots+x^{n-1})/\Phi_6(x)=(1+2x+2x^2+x^3)\sum_{t=0}^{n/6-1}x^{6t}$ (with $k_0\ge 5$ when Fourier dimension $\ge 7$) or a positive product of prime-factor sums over active orders ($\deg P\le 9$ over all $\sum\phi(k)\le 6$). Since $V_t=\operatorname{span}\{M_{wa^j}f:|w|\le t, j\in\operatorname{supp}(P)\}$ grows in the $d$-dimensional hyperplane $\ker(p\cdot)\cap W_{\mathcal F}$, some $u a^j b$ of length at most $d+1+|b|-k_0+\deg P\le 2n-10+|b|$ strictly increases $p$-mass by at least $2/n$, yielding*
   $$
   \operatorname{rt}(A)\le |b|+\Bigl(\frac n2-1\Bigr)(2n-10+|b|),
   $$
   *which gives $\operatorname{rt}(A)\le d^2$ for $|b|=1$ and $\operatorname{rt}(A)\le n^2-5n+10<(n-1)^2$ whenever $|b|\le 4$.*
