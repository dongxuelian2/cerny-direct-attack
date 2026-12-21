---
id: T-PREFIX-SPARSITY
status: proved
statement: "Under that obstruction, for fixed 0<t<τ* and uniformly for |u|≤L=o(n²), Δ(E_{⌊tn²⌋}[Qu])≤(|Qu|−(1−a)n)₊+o(n). Under D(n−1)=o(n), limsup rt/n³≤(13−8√2)/12."
requires: [L-FIBRE-DEFICIT, T-CORANK-FLOOR]
---

# Prefix-image sparsity, elimination of the $a=1/2$ wall, and elementary sub-$7/48$ bound under $D(n-1)=o(n)$

[Route](main-subcubic.md) · Uses [L-FIBRE-DEFICIT](lem-fibre-deficit.md), [T-CORANK-FLOOR](thm-corank-floor.md)

**Theorem 7 (Prefix-image sparsity, elimination of the $a=1/2$ wall, and elementary sub-$7/48$ bound under $D(n-1)=o(n)$).** *Assume the cubic-obstruction setting of Theorem 2 ($S_n\subseteq Q_n$ with $|S_n|\ge\varepsilon n$ and $c(S_n)\ge Tn^2$; stable words $v=v_n=g_1\cdots g_l$ with $l=|v|=o(n^2)$, $A=Qv$, $m=|A|=(1-a+o(1))n$ for $0<a\le 1-\varepsilon$, $b(k)=o(n)$ for all $k=o(n^2)$, and $\tau_*\in(0,1/2]$). Then:*
1. *(Universal image-sparsity bound)* *For every fixed $t\in(0,\tau_*)$, every fixed sequence $L_n=o(n^2)$, and every word $u$ of length $|u|\le L_n$, setting $U=Qu$ and $G=E_{\lfloor tn^2\rfloor}$ gives*
   $$
   \Delta(G[U])\le\bigl(|U|-(1-a)n\bigr)_+ + o(n)
   $$
   *uniformly over all $|u|\le L_n$.*
2. *(Sharpened phase-transition cap under $D_n(1)=o(n)$)* *If $D_n(1)=o(n)$, then for every $t\in(0,\min(\tau_*,T))$,*
   $$
   |E_{\lfloor tn^2\rfloor}|\le\psi(a)\,n^2+o(n^2),\qquad \min(\tau_*,\,T)\le\psi(a),
   $$
   *where $\psi(a)=\frac34 a^2$ for $0<a\le\frac{3+\sqrt 2}{7}\approx 0.6306$ and $\psi(a)=\frac a2-\frac{(1-a)^2}{8}$ for $\frac{3+\sqrt 2}{7}\le a<1$.*
3. *(Elimination of the $a=1/2$ wall under $D_n(n-1)=o(n)$)* *If $D_n(n-1)=o(n)$ and $f_Q(t)=\lim M_{\lfloor tn^2\rfloor}(Q)/n=\lim d_{\lfloor tn^2\rfloor}(Q)/n\ge 2t$ at continuity points $t\in(0,T)$, then every continuity point $t\in(0,\min(\tau_*,T))$ satisfies*
   $$
   2t\le f_Q(t)\le\min\Bigl(2(2a-1),\,\frac{5a-1}{4}\Bigr),
   $$
   *and consequently*
   $$
   \min(\tau_*,\,T)\le\min\Bigl(2a-1,\,\frac{5a-1}{8}\Bigr),\qquad a\ge\frac12+\frac12\min(\tau_*,\,T)>\frac12.
   $$
4. *(Elementary sub-$7/48$ reset bound under $D_n(n-1)=o(n)$)* *For every sequence $(\mathcal A_n)$ of strongly connected synchronizing $n$-state DFAs satisfying $D_n(n-1)=o(n)$, every fixed $\varepsilon\in(1/4,1/2]$ and every $T>1-2\varepsilon$ satisfy $c(S)\le Tn^2$ eventually for all $S\subseteq Q_n$ with $|S|\ge\varepsilon n$. Consequently,*
   $$
   \limsup_{n\to\infty}\frac{\operatorname{rt}(\mathcal A_n)}{n^3}\le\frac{13-8\sqrt 2}{12}\approx 0.140524<\frac{7}{48}\approx 0.145833.
   $$
5. *(Elementary $7/48$ bound under $D_n(1)=o(n)$ alone)* *For every sequence $(\mathcal A_n)$ of strongly connected synchronizing $n$-state DFAs satisfying $D_n(1)=o(n)$,*
   $$
   \limsup_{n\to\infty}\frac{\operatorname{rt}(\mathcal A_n)}{n^3}\le\frac{7}{48}.
   $$

*Proof.*
1. Fix $t\in(0,\tau_*)$ and $t'\in(t,\tau_*)$; eventually $\lfloor t'n^2\rfloor-L_n-(n-1)\ge\lfloor tn^2\rfloor$. Given $|u|\le L_n$ and $y\in U=Qu$, choose $q\in Q$ with $qu=y$ and by strong connectivity choose a word $w_q$ of length $|w_q|\le n-1$ with $q\in Aw_q$. Then $y\in X_y:=A(w_q u)\subseteq U$ with $|w_q u|\le L_n+(n-1)=o(n^2)$. By Theorem 2(1), $|X_y|\ge m-b(L_n+n-1)=(1-a)n-o(n)$ and $|N_G(y)\cap X_y|\le\Delta(E_{\lfloor t'n^2\rfloor}[A])=o(n)$ uniformly over $u$ and $y$. Because $X_y\subseteq U$,
   $$
   |N_G(y)\cap U|\le |U\setminus X_y|+|N_G(y)\cap X_y|=|U|-|X_y|+o(n)\le\bigl(|U|-(1-a)n\bigr)_++o(n).
   $$
2. Fix $t<t'<\min(\tau_*,T)$ and set $G=E_{\lfloor tn^2\rfloor}$. For each prefix $v_r=g_1\cdots g_r$ ($0\le r\le l$), put $U_r=Qv_r$, $A_r=Av_r\subseteq U_r$, $Y_r=U_r\setminus A_r$, and $Z_r=Q\setminus U_r$. Since $|U_0|=n$, $|U_l|=|A|=(1-a)n+o(n)$, and $0\le |U_r|-|U_{r+1}|\le D_n(1)=o(n)$ (each fibre $F$ of $g_{r+1}$ contributes at most $|F|-1$ to $|U_r|-|U_{r+1}|$), for any fixed $\delta\in[0,a]$ there exists $r=r_n\in\{0,\ldots,l\}$ satisfying $|U_r|=(1-a+\delta)n+o(n)$, $|A_r|=(1-a)n+o(n)$, $|Y_r|=\delta n+o(n)$, $|Z_r|=(a-\delta)n+o(n)$, and $e_G(A_r)=o(n^2)$. Part 1 yields $|N_G(y)\cap U_r|\le\delta n+o(n)$ uniformly over $y\in Y_r$, so
   $$
   e_G(A_r,Y_r)+e_G(Y_r)\le e_G(A_r,Y_r)+2e_G(Y_r)=\sum_{y\in Y_r}|N_G(y)\cap U_r|\le\delta^2 n^2+o(n^2).
   $$
   By Theorem 2(2) applied at $t'$, every $z\in Z_r$ satisfies $\deg_G(z)\le an+o(n)$ and $d_{A_r}(z)+d_{Y_r}(z)\le\min(a,1-a+\delta)n+o(n)$, contributing $d_{A_r}(z)+d_{Y_r}(z)+\frac12 d_{Z_r}(z)\le\frac{a+\min(a,1-a+\delta)}{2}n+o(n)$ to $e_G(A_r,Z_r)+e_G(Y_r,Z_r)+e_G(Z_r)$. Summing gives
   $$
   |E(G)|\le\Bigl(\delta^2+(a-\delta)\frac{a+\min(a,1-a+\delta)}{2}\Bigr)n^2+o(n^2)
   $$
   for every $\delta\in[0,a]$. Evaluating at $\delta=a/2\in[0,a]$ (with $\min\le a$) gives $\frac34 a^2$; for $a\ge 1/3$, evaluating at $\delta=(1-a)/2\in[0,a]$ (with $\min\le 1-a+\delta$) gives $\frac a2-\frac{(1-a)^2}{8}$. These two curves cross at $a=\frac{3+\sqrt 2}{7}$ (which exceeds $1/3$), giving $|E(G)|\le\psi(a)n^2+o(n^2)$. Comparing with $|E(G)|\ge\lfloor tn^2\rfloor$ and letting $t\uparrow\min(\tau_*,T)$ establishes Part 2.
3. Fix a continuity point $t\in(0,\min(\tau_*,T))$ of $f_Q$ and put $\rho:=f_Q(t)\in[2t,a]$ (by Theorem 2(2)) and $G=E_{\lfloor tn^2\rfloor}$. Because $D_n(1)\le D_n(n-1)=o(n)$, the prefix partition $Q=A_r\sqcup Y_r\sqcup Z_r$ of Part 2 exists for every $\delta\in[0,a]$, with $e_G(A_r)=o(n^2)$ and $e_G(A_r,Y_r)+2e_G(Y_r)\le\delta^2 n^2+o(n^2)$. Uniform degree $\deg_G(z)=\rho n+o(n)$ yields the three degree-sum identities
   $$
   e_G(A_r,Y_r)+e_G(A_r,Z_r)=(1-a)\rho n^2+o(n^2),\qquad
   e_G(A_r,Y_r)+e_G(Y_r,Z_r)+2e_G(Y_r)=\delta\rho n^2+o(n^2),
   $$
   $$
   e_G(A_r,Z_r)+e_G(Y_r,Z_r)+2e_G(Z_r)=(a-\delta)\rho n^2+o(n^2).
   $$
   Adding the first two and subtracting the third gives $2e_G(A_r,Y_r)+2e_G(Y_r)-2e_G(Z_r)=(1-2a+2\delta)\rho n^2+o(n^2)$, whence
   $$
   (1-2a+2\delta)\rho n^2+2e_G(Y_r)+2e_G(Z_r)=2\bigl(e_G(A_r,Y_r)+2e_G(Y_r)\bigr)+o(n^2)\le 2\delta^2 n^2+o(n^2)
   $$
   and hence $2\delta(\rho-\delta)\le (2a-1)\rho$ for all $\delta\in[0,a]$. Substituting $\delta=\rho/2\in[0,a/2]\subseteq[0,a]$ gives $\rho^2/2\le (2a-1)\rho$, and dividing by $\rho\ge 2t>0$ yields $\rho\le 2(2a-1)$ (in particular $a>1/2$). In addition, the first degree-sum identity gives $(1-a)\rho n^2\le \delta^2 n^2+|Z_r||A_r|+o(n^2)=(\delta^2+(a-\delta)(1-a))n^2+o(n^2)$; substituting $\delta=(1-a)/2\in[0,1/4]\subseteq[0,a]$ and dividing by $1-a>0$ yields $\rho\le\frac{5a-1}{4}$. Letting $t\uparrow\min(\tau_*,T)$ along continuity points establishes $\min(\tau_*,T)\le\min(2a-1,\frac{5a-1}{8})$ and $a\ge\frac12+\frac12\min(\tau_*,T)>\frac12$.
4. Suppose along a subsequence that sets $S_n\subseteq Q_n$ satisfy $|S_n|\ge\varepsilon n$ ($\varepsilon\in(1/4,1/2]$) and $c(S_n)>Tn^2$ for fixed $T>1-2\varepsilon$. Extract $a\in(0,1-\varepsilon]$, stable words $v_n$ ($|v_n|=o(n^2)$), $A_n=Q_nv_n$, and $\tau_*\in(0,1/2]$. By Part 3 (or Theorem 6(2)), $a\ge 1/2$. If $\tau_*<T$, pick a continuity point $t\in(\tau_*,T)$ of $f_A$, so $f_A(t)>0$. Eventually $|v_n|+\lfloor tn^2\rfloor<Tn^2<c(S_n)$, so $S'_n=S_nv_n\subseteq A_n$ has size $|S'_n|=|S_n|\ge\varepsilon n$ and is independent in $H=E_{\lfloor tn^2\rfloor}[A_n]$, which is almost-$f_A(t)n$-regular on $A_n$. Counting edges between $S'_n$ and $A_n\setminus S'_n$ gives $|S'_n|f_A(t)n\le |A_n\setminus S'_n|f_A(t)n+o(n^2)$, forcing $\varepsilon\le(1-a)/2\le 1/4$, contradicting $\varepsilon>1/4$. Thus $\tau_*\ge T$, so Part 3 yields $T=\min(\tau_*,T)\le 2a-1\le 2(1-\varepsilon)-1=1-2\varepsilon$, contradicting $T>1-2\varepsilon$. For the reset bound, fix an integer $K\ge 1$ and $\eta>0$, partition $[\sqrt 2-1,1/2]$ into $K$ equal bands $[\varepsilon_{j-1},\varepsilon_j]$, compress from $n$ down to $\lfloor n/2\rfloor$ using at most $\eta n^2$ letters per step (by Part 4 at $\varepsilon=1/2$ or Theorem 5 at $r=1$), compress across each band $[\varepsilon_{j-1}n,\varepsilon_j n]$ using at most $(1-2\varepsilon_{j-1}+\eta)n^2$ letters per step, and compress from $\lfloor(\sqrt 2-1)n\rfloor$ down to $1$ via Frankl–Pin's $\binom{n-s+2}{2}$ bound. Letting $n\to\infty$, $K\to\infty$, and $\eta\downarrow 0$ yields
   $$
   \limsup_{n\to\infty}\frac{\operatorname{rt}(\mathcal A_n)}{n^3}\le\frac{1-(2-\sqrt 2)^3}{6}+\int_{\sqrt 2-1}^{1/2}(1-2x)\,dx=\frac{14\sqrt 2-19}{6}+\frac{17-12\sqrt 2}{4}=\frac{13-8\sqrt 2}{12}.
   $$
5. Pass to a subsequence realizing $\limsup_{n\to\infty}\operatorname{rt}(\mathcal A_n)/n^3$ and extract $a=\lim_{j\to\infty}\lim_{n\to\infty} D_n(\lfloor n^2/j\rfloor)/n\in[0,1]$ as in `#direct-attack-multiscale-merge-graphs`. If $a=0$, the multiscale theorem yields $\operatorname{rt}(\mathcal A_n)=o(n^3)$. If $a\ge 1/2$, applying a subquadratic word $v_n$ with $|Q_nv_n|=(1-a)n+o(n)\le n/2+o(n)$ followed by Frankl–Pin completion yields $\operatorname{rt}(\mathcal A_n)/n^3\le\frac{1-a^3}{6}+o(1)\le\frac{7}{48}+o(1)$. Assume now $0<a<1/2$, and choose rank-stable words $v_n$ of length $o(n^2)$ with $A_n=Q_nv_n$, $|A_n|=(1-a)n+o(n)$, and $b_n(o(n^2))=o(n)$. For every fixed $\varepsilon>(1-a)/2$ and $T>\frac34 a^2$, suppose along a further subsequence that subsets $S_n\subseteq Q_n$ satisfy $|S_n|\ge\varepsilon n$ and $c(S_n)>Tn^2$. Extract $\tau_*$ for $A_n$. If $\tau_*<T$, choosing a continuity point $t\in(\tau_*,T)$ of $f_A$ gives an independent set $S'_n=S_nv_n\subseteq A_n$ of size $|S'_n|\ge\varepsilon n>(1-a)n/2$ inside the almost-$f_A(t)n$-regular graph $E_{\lfloor tn^2\rfloor}[A_n]$ ($f_A(t)>0$), contradicting $|S'_n|\le |A_n|/2+o(n)$. Thus $\tau_*\ge T$, so Part 2 (using $D_n(1)=o(n)$ and $a<1/2<\frac{3+\sqrt 2}{7}$) yields $T=\min(\tau_*,T)\le\frac34 a^2$, contradicting $T>\frac34 a^2$. Hence applying $v_n$, greedily compressing from $(1-a)n+o(n)$ down to $\lfloor(\frac{1-a}{2}+\delta)n\rfloor$ at cost at most $(\frac34 a^2+\eta)n^2$ letters per step, completing via Frankl–Pin below $(\frac{1-a}{2}+\delta)n$, and letting $\delta,\eta\downarrow 0$ yields
   $$
   \limsup_{n\to\infty}\frac{\operatorname{rt}(\mathcal A_n)}{n^3}\le F(a):=\frac38(1-a)a^2+\frac{1-\bigl(\frac{1+a}{2}\bigr)^3}{6}.
   $$
   Since $\frac{7}{48}-F(a)=\frac{a(19a^2-15a+3)}{48}=\frac{a}{48}\Bigl(19\Bigl(a-\frac{15}{38}\Bigr)^2+\frac{3}{76}\Bigr)>0$ for every $a>0$, we obtain $\limsup_{n\to\infty}\operatorname{rt}(\mathcal A_n)/n^3\le\frac{7}{48}$. $\square$
