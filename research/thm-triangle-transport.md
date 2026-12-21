---
id: T-TRIANGLE-TRANSPORT
status: proved
statement: "For s≥n−1 and a shortest routing word xw=z, the edge count inside the E_s-neighbourhood of x dominates the E_{s−n+1} edge count inside N_{E_{s−n+1}}(z)∩Qw."
requires: [T-PHASE-CAP]
---

# Uniform neighborhood triangle transport and subquadratic twin-edge law under $D(n-1)=o(n)$

[Route](main-subcubic.md) · Uses [T-PHASE-CAP](thm-phase-cap.md)

**Theorem 8 (Uniform neighborhood triangle transport and subquadratic twin-edge law under $D(n-1)=o(n)$).** *Assume the cubic-obstruction setting of Theorem 2 together with $D_n(n-1)=o(n)$, and let $f_Q(t)=\lim M_{\lfloor tn^2\rfloor}(Q)/n=\lim d_{\lfloor tn^2\rfloor}(Q)/n\ge 2t$ at continuity points $t\in(0,T)$. Then for every continuity point $t\in(0,T)$ and $G=E_{\lfloor tn^2\rfloor}$:*
1. *(Exact finite-sample and asymptotic neighborhood triangle transport)* *For every finite $n$, every integer $s\ge n-1$, and every pair $x,z\in Q$, any shortest path word $w$ of length at most $n-1$ with $xw=z$ satisfies*
   $$
   e_{E_s}\bigl(N_{E_s}(x)\bigr)\ge e_{E_{s-(n-1)}}\bigl(N_{E_{s-(n-1)}}(z)\cap Qw\bigr).
   $$
   *Consequently, under $D_n(n-1)=o(n)$, $e_G(N_G(x))=e_G(N_G(z))+o(n^2)$ uniformly over all $x,z\in Q$. Passing to a subsequence yields a vertex-independent local triangle density $\tau(t)=\lim_{n\to\infty} n^{-2}e_G(N_G(x))$, and for every continuity point $t\in(0,\min(\tau_*,T))$,*
   $$
   \tau(t)\le\frac{2a-1}{2a}\,f_Q(t)^2.
   $$
2. *(Subquadratic twin-edge law)* *Setting $\eta_n:=\sqrt{D_n(n-1)/n}\to 0$ and $L_n:=\lfloor \eta_n n/D_n(n-1)\rfloor(n-1)$ yields $L_n=\omega(n)$, $L_n=o(n^2)$, and $D_n(L_n)=o(n)$, and every edge $\{x,y\}\in E_{L_n}$ satisfies*
   $$
   |N_G(x)\mathbin{\triangle}N_G(y)|=o(n)
   $$
   *(so every edge of $E_{L_n}$ lies in $f_Q(t)n-o(n)$ triangles of $G$).*

*Proof.*
1. Given $x,z\in Q$ and $|w|\le n-1$ with $xw=z$, for each $u\in N_{E_{s-(n-1)}}(z)\cap Qw$ pick one preimage $y_u\in Q$ with $y_u w=u$. Because $u\ne z=xw$, we have $y_u\ne x$; concatenating $w$ with a word merging $u,z$ within $s-(n-1)$ letters places $y_u\in N_{E_s}(x)$, and distinct $u$ lift to distinct $y_u$. Similarly, every edge $\{u_1,u_2\}$ in $E_{s-(n-1)}[N_{E_{s-(n-1)}}(z)\cap Qw]$ lifts via concatenating $w$ with a word merging $u_1,u_2$ within $s-(n-1)$ letters to an edge $\{y_{u_1},y_{u_2}\}$ in $E_s[N_{E_s}(x)]$, proving the exact finite-sample inequality. At $s=\lfloor tn^2\rfloor$ with $t$ a continuity point of $f_Q$, $|Q\setminus Qw|\le D_n(n-1)=o(n)$, $|N_{E_s}(z)\setminus N_{E_{s-(n-1)}}(z)|\le M_s-d_{s-(n-1)}=o(n)$, and $|E_s\setminus E_{s-(n-1)}|\le\frac12 n(M_s-d_{s-(n-1)})=o(n^2)$, giving $e_G(N_G(x))\ge e_G(N_G(z))-o(n^2)$ uniformly over all $x,z\in Q$; swapping $x,z$ establishes $e_G(N_G(x))=e_G(N_G(z))+o(n^2)$.

   Now take $t\in(0,\min(\tau_*,T))$ and set $\rho:=f_Q(t)$. Because $\Delta(G[A])=o(n)$, almost all triangles in $N_G(x)$ for $x\in A$ have both remaining vertices in $B$, yielding
   $$
   (1-a)\tau(t)n^3=\sum_{x\in A}e_G(N_G(x))+o(n^3)=\sum_{\{b_1,b_2\}\in E(G[B])}|N_G(b_1)\cap N_G(b_2)\cap A|+o(n^3).
   $$
   Since $|N_G(b_1)\cap N_G(b_2)\cap A|\le \frac12(d_A(b_1)+d_A(b_2))$, summing over $E(G[B])$ gives
   $$
   (1-a)\tau(t)n^3\le\frac12\sum_{b\in B}d_B(b)\,d_A(b)+o(n^3)=\frac12\sum_{b\in B}\bigl(\rho n-d_A(b)\bigr)d_A(b)+o(n^3).
   $$
   By concavity of $u\mapsto u(\rho n-u)$ and the exact edge count $\sum_{b\in B}d_A(b)=(1-a)\rho n^2+o(n^2)$ of Theorem 6(2) across $|B|=an+o(n)$ vertices, Jensen's inequality yields
   $$
   (1-a)\tau(t)n^3\le\frac12(an)\cdot\frac{(1-a)\rho n}{a}\cdot\frac{(2a-1)\rho n}{a}+o(n^3),
   $$
   and dividing by $(1-a)n^3$ gives $\tau(t)\le\frac{2a-1}{2a}\rho^2$.
2. Because $D_n(n-1)\ge 1$ and $D_n(n-1)=o(n)$, $\eta_n=\sqrt{D_n(n-1)/n}\to 0$ and $\eta_n n/D_n(n-1)=\sqrt{n/D_n(n-1)}\to\infty$, so $L_n=\omega(n)$ and $L_n=o(n^2)$. Subadditivity of $D_n$ gives $D_n(L_n)\le\frac{L_n}{n-1}D_n(n-1)\le\eta_n n=o(n)$. For every edge $\{x,y\}\in E_{L_n}$, common-neighbor lifting into $G=E_{\lfloor tn^2\rfloor}$ gives $|N_G(x)\cap N_G(y)|\ge d_{\lfloor tn^2\rfloor-L_n}-D_n(L_n)=f_Q(t)n-o(n)$, yielding $|N_G(x)\mathbin{\triangle}N_G(y)|=o(n)$. $\square$
