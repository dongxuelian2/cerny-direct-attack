---
id: T-HEAD-TRANSVERSALS
status: proved
statement: "For a simple strongly connected synchronizing DFA and u of corank 1≤r≤n−2, g_r≤|u|+r−dim ker(u|T)+1. In particular Tu=0 saves h in the kernel bridge."
requires: [D-RADICAL-HEAD]
---

# Quotient transversals, projective root directions, and Hong–Borisov transfer

[Route](main-e2.md) · Uses [D-RADICAL-HEAD](def-radical-head.md)

<a id="direct-attack-open-problem-81--quotient-transversals-directions-and-hb"></a>

**Theorem (Radical-quotient exact-transversal inequality).** *Let $A$ be a strongly connected simple synchronizing $n$-state DFA with radical $T$ ($\dim T=h$) and $\pi:V\to V/T$. For any word $u$ of corank $r$ ($1\le r\le n-2$), $S=Qu$ ($m=|S|=n-r\ge 2$), $K_u=\ker\Phi_u\subseteq V$, and $k_T(u)=\dim(K_u\cap T)=h-\operatorname{rank}_T(u)$, we have $\dim\pi K_u=r-k_T(u)$. For every $Y\subseteq Q$ of size $m$, some word $p$ of length $|p|\le r-k_T(u)+1$ satisfies $|Ypu|<m$. Hence for every exact-corank-$r$ target $u$ ($r\ge 1$),*
$$
g_r = \lambda_{r+1}-\lambda_r \le |u| + r - k_T(u) + 1 \qquad (\text{giving } |u|+r-h+1 \text{ whenever } Tu=0).
$$
*More generally, for equal-rank targets $\{u_i\}$ the window is $1+\dim\pi(\bigcap_i K_{u_i})$, and for $\max_i|Qu_i|<|Y|<n$ with $A_*=\bigcup_i\{x:\{x\}\text{ a fibre of }u_i\}$, $B_*=Q\setminus A_*\ne\emptyset$, and $W_*=|B_*|-\dim(T\cap\operatorname{Aug}(B_*))\le d$, some $|p|\le W_*$ compresses $Y$ or makes some $Ypu_i$ miss an output.*

*Proof.* Since $P_u:V\to\operatorname{Aug}(S)$ is surjective, $K_u\cap T=\ker(P_u|_T)$ gives $\dim\pi K_u=r-k_T(u)$. If $|Ypu|=m$ for all $|p|\le r-k_T(u)+1$, every $Yp$ is a transversal of $u$, so $\pi(P_p\mathbf 1_Y-\mathbf 1_Y)\in\pi K_u$. Because $f_{wa}=P_af_w+f_a$ and $T$ is invariant, ascending spans stabilize inside $\pi K_u$ by step $r-k_T(u)+1$, confining all $\pi f_w$ to $\pi K_u$. Subtracting two resets to $q_1,q_2$ with $q_1u\ne q_2u$ and applying $P_u$ yields $m(\delta_{q_1u}-\delta_{q_2u})\in Tu\subseteq T$, contradicting root exclusion by simplicity. The pooled and unequal-rank extensions follow identically in $V/T$. $\square$
