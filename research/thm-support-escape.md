---
id: T-SUPPORT-ESCAPE
status: proved
statement: "For proper radical support U_T of size s, any nonzero L⊆T∩Aug(Y) forces c(Y)≤s−|U_L|+1. In particular λ_k≤k² for k≤max(h,⌈s/2⌉)."
requires: [D-RADICAL-HEAD]
---

# Support dichotomy invariants

[Route](main-e2.md) · Uses [D-RADICAL-HEAD](def-radical-head.md)

**Support dichotomy invariants.** Every word $w$ satisfying $Tw=T$ permutes $U_T$ bijectively. Every word singular on $T$ has $\operatorname{corank}(w)\ge\lceil u_{\min}/2\rceil$ (every fibre meeting a nonzero kernel vector hits its support at least twice). Every $T$-killing word $w$ ($Tw=0$) has all fibre indicators in $W_{\mathcal F}=T^\perp$, forcing $|f\cap U_T|\in\{0,2,3,\ldots\}$ on every fibre $f$ and $\operatorname{corank}(w)\ge\max(h,\lceil s/2\rceil)$. For every word $w$, $\operatorname{rank}_H(w)=|Qw|-1-\dim T_{Qw}$ with $\dim(Tw)\le\dim T_{Qw}$. Whenever $U_T\subsetneq Q$, every $q\in O$ has $\mathbf 1_{\{q\}},\mathbf 1_{qw^{-1}}\in W_{\mathcal F}$.

**Theorem (Support escape for proper radical support).** *Assume $U_T\subsetneq Q$ and $0\ne L\subseteq T\cap\operatorname{Aug}(Y)$. Then a shortest path from $U_L$ to $O$ has length at most $s-|U_L|+1$, compresses $Y$, and satisfies $|U_{Lw}|\le |U_L|-2$. Consequently:*
1. *Every $E_s$-independent set $Y\subseteq Q$ satisfies $T\cap\operatorname{Aug}(Y)=0$ and $|Y\cap U_T|\le s-h$.*
2. *For $K=\max(h,\lceil s/2\rceil)$ and every $k\le K$, $\lambda_k\le k^2$ (with $g_r\le\min(2r+1,s-3)$ for $r<K$).*
3. *Repeated escape yields $\ell_T\le (s-2)^2/4$ for even $s$, and $\ell_T\le 1+\sum_{i=2}^{(s-3)/2}2i=\frac{(s-3)(s-1)}{4}-1$ for odd $s\ge 5$. For small proper supports $s=4,5,6,7,8$, the exact sharp maxima are $(1,1,1,3,3)$.*

*Proof.* Every internal vertex of a shortest path $w$ from $U_L$ to $O$ lies in $U_T\setminus U_L$ (escaping $U_L$ inside $U_T$), giving $|w|\le s-|U_L|+1$; any $t\in L$ nonzero at the starting state has zero coefficient at the outside endpoint, forcing a second $U_L$-state into that fibre and compressing $Y$ while dropping support by at least $2$. For any word $w$ of corank $r<K$, $Tw\ne 0$ and every fibre meeting $U_T$ once stays in $U_{Tw}$, while multi-hit fibres satisfy $\sum_{k_y\ge 2}k_y\le 2\sum_{k_y\ge 2}(k_y-1)\le 2r$, giving $|U_{Tw}|\ge\max(4,s-2r)$, $g_r\le\min(2r+1,s-3)$, and $\lambda_k\le\sum_{r=0}^{k-1}(2r+1)=k^2$. Since every nonzero radical subspace has support $\ge 4$ (and any $t$-state subspace of dimension $j$ satisfies $t\le 2^{t-1-j}$), an initial escape letter dropping $a$ support coordinates lowers radical dimension by at most $a-2$, forcing $a\ge 3$ for survival and $\ell_T=1$ for $s\le 6$. At $s=7$, any surviving line has support $4$, giving $\ell_T\le 3$; at $s=8$, $h=2$ leaves at most two support-$\le 5$ lines while $h=3$ reduces to two affine normal forms whose exhaustive local-action and triple-product certificates (165 and 101 actions, 80 and 24 surviving seeds, 0 strongly connected graphs) rule out $\ell_T\ge 4$. Explicit witnesses attain $(1,1,1,3,3)$. $\square$
