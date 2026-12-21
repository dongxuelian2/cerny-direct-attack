---
id: L-FIBRE-DEFICIT
status: proved
statement: "Under the stable quadratic obstruction with complement B, every L=o(n²) satisfies min(τ*,T)+limsup ∑_{b∈B}deg_{E_L}(b)/n²≤a²."
requires: [T-PHASE-CAP]
---

# Fibre-degree deficit cap and the half-state floor $a\ge 1/2$ under $D(n-1)=o(n)$

[Route](main-subcubic.md) · Uses [T-PHASE-CAP](thm-phase-cap.md)

**Theorem 6 (Fibre-degree deficit cap and the half-state floor $a\ge 1/2$ under $D(n-1)=o(n)$).** *Assume the cubic-obstruction setting of Theorem 2 ($S_n\subseteq Q_n$ with $|S_n|\ge\varepsilon n$ and $c(S_n)\ge Tn^2$; stable image $A=Qv$ with $|v|=l=o(n^2)$, $m=|A|=(1-a+o(1))n$, $B=Q\setminus A$, and phase-transition threshold $\tau_*$). Then:*
1. *For every subquadratic sequence $L_n=o(n^2)$,*
   $$
   \min(\tau_*,\,T)+\limsup_{n\to\infty}\frac{1}{n^2}\sum_{b\in B}\deg_{E_{L_n}}(b)\le a^2.
   $$
   *In particular, any cubic sequence excludes stable words $v_n$ collapsing $(1-o(1))an$ states of $B$ into a single fibre (where $\sum_{b\in B}\deg_{E_{l_n}}(b)\ge a^2 n^2-o(n^2)$ forces $\min(\tau_*,T)=0$).*
2. *Under the additional hypothesis $D_n(n-1)=o(n)$, passing to a subsequence yields a common limit $f_Q(t)=\lim M_{\lfloor tn^2\rfloor}(Q)/n=\lim d_{\lfloor tn^2\rfloor}(Q)/n\ge 2t>0$ at continuity points $t\in(0,T)$. For every continuity point $t\in(0,\min(\tau_*,T))$ and $G=E_{\lfloor tn^2\rfloor}$,*
   $$
   e_G(A,B)=(1-a)f_Q(t)n^2+o(n^2),\qquad 2e_G(B)=(2a-1)f_Q(t)n^2+o(n^2).
   $$
   *Consequently $a\ge 1/2$ (forcing $|A|\le n/2+o(n)$), and at $a=1/2$ the graph $G$ is almost-regular bipartite on $A\sqcup B$ with $e_G(A)=o(n^2)$ and $e_G(B)=o(n^2)$.*

*Proof.*
1. Fix $t\in(0,\min(\tau_*,T))$ and put $G=E_{\lfloor tn^2\rfloor-(n-1)}$ and $G_0=E_{L_n}\subseteq G$ (eventually). Because $d_A^{G}(b)\ge d_A^{G_0}(b)$ and $d_B^{G}(b)\ge d_B^{G_0}(b)$, each $b\in B$ contributes $(d_A^{G}(b)-d_A^{G_0}(b))+\frac12(d_B^{G}(b)-d_B^{G_0}(b))\le\deg_G(b)-\deg_{G_0}(b)\le an-\deg_{G_0}(b)+o(n)$ to $|E(G)\setminus E(G_0)|$ by Theorem 2(2). Summing over $b\in B$ alongside $e_{G\setminus G_0}(A)\le e_G(A)=o(n^2)$ gives $|E(G)\setminus E(G_0)|\le a^2n^2-\sum_{b\in B}\deg_{G_0}(b)+o(n^2)$. Meanwhile, a shortest word merging a pair of $S_n$ realizes every exact merge distance in $(L_n,\lfloor tn^2\rfloor-(n-1)]$, giving $|E(G)\setminus E(G_0)|\ge \lfloor tn^2\rfloor-(n-1)-L_n$. Dividing by $n^2$ and letting $t\uparrow\min(\tau_*,T)$ establishes (1).
2. Under $D_n(n-1)=o(n)$, degree transport $M_s(Q)\le d_{s+n-1}(Q)+D_n(n-1)$ and diagonal selection yield the common limit $f_Q(t)\ge 2t>0$ at continuity points $t\in(0,T)$. For $t\in(0,\min(\tau_*,T))$ and $G=E_{\lfloor tn^2\rfloor}$, $e_G(A)=o(n^2)$ yields $e_G(A,B)=\sum_{x\in A}\deg_G(x)-2e_G(A)=(1-a)f_Q(t)n^2+o(n^2)$, while $\sum_{b\in B}\deg_G(b)=e_G(A,B)+2e_G(B)=af_Q(t)n^2+o(n^2)$. Subtracting gives $2e_G(B)=(2a-1)f_Q(t)n^2+o(n^2)\ge 0$. Since $f_Q(t)\ge 2t>0$, we obtain $a\ge 1/2$, with $e_G(B)=o(n^2)$ at $a=1/2$. $\square$
