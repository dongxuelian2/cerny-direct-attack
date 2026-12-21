---
id: T-UNIFORM-PREFIX
status: computer-assisted
statement: "Every synchronizing n-state DFA satisfies rt≤0.1643 n³+O(n²), by a short-prefix dichotomy and rational certificates."
requires: [T-CONDITIONED-SHITOV, L-PREFIX-RELAXATION]
---

# Uniform sub-Shitov theorem ($\operatorname{rt}(A)\le 0.1643\,n^3+O(n^2)$)

[Route](main-prefix.md) · Uses [T-CONDITIONED-SHITOV](thm-conditioned-shitov.md), [L-PREFIX-RELAXATION](lem-prefix-relaxation.md)

<a id="direct-attack-e2-corank-prefix--uniform-sub-shitov"></a>

**Theorem.** *Every synchronizing DFA on $n$ states satisfies $\operatorname{rt}(A)\le 0.1643\,n^3+O(n^2)$.*

*Proof sketch.* First enter the unique closed strongly connected component $C$ in at most $\binom{n-|C|+1}{2}=O(n^2)$ letters; apply the strongly connected bound on $C$. For a strongly connected $n$-state DFA, set $D=\max_{|w|\le n-1}(n-|Qw|)$ and split at $\kappa=3/50=0.06$.

- **Case 1 ($D\ge 0.06\,n$).** Put $K=\lceil 3n/50\rceil$. Gaps below $K$ contribute weight at most $n-1+K=O(n)$ and add at most $O(n^2)$ total cost; for $\rho<\lfloor n/2\rfloor$, ordinary mass over $j\in[\rho,\lfloor n/2\rfloor]$ is at most $\rho-K$. Any optimal discrete LP solution on integers $\rho,\ldots,N=\lfloor n/2\rfloor$ with active support $[b,c]$ either satisfies $c-b\le 1$ (contributing at most $n^3/216+O(n^2)$) or saturates every interior cap $b+1\le j<c$: indeed, if cap $j$ were last slack, $s_{j+1}>0$ and shifting $(\Delta s_b,\Delta s_j,\Delta s_{j+1})=(-\epsilon,\epsilon(j-b+1),-\epsilon(j-b))$ preserves mass and strictly raises the sum. Saturation forces $c\le (5/2)b-2K+O(\log n)$, yielding leading coefficient at most
  $$
  \frac{7}{48}+2\max\left\{\frac{1}{216},\;\max_{\substack{0\le x\le y\le 1/2\\ y\le \frac{5}{2}x-\frac{3}{25}}}\frac{-2x^3-4y^3+3y^2}{24}\right\}.
  $$
  With $x(y)=\frac{2}{5}(y+2\kappa)$ on $[4\kappa/3,1/2]$, rational bisection locates the unique critical point in $[0.4761164343357,0.4761164468527]$ and certifies upper bound $\le 0.164269055 < 0.1643$, while $\frac{7}{48}+\frac{2}{216}<0.1551$.

- **Case 2 ($D<0.06\,n$).** Let $E_t$ be the graph of pairs mergeable in length $\le t$, with degrees $M_t=\Delta(E_t)$, $m_t=\delta(E_t)$, and $h_0=n-1$. Choosing path $|z|\le h_0$ with $pz=q$ for a maximum-degree vertex $q\in E_t$ leaves at most $D$ neighbors of $q$ outside $Qz$, proving Hong's degree-transport inequality $M_t\le m_{t+h_0}+D$. For any $Y\subseteq Q$ of size $n-r>n/2$ and minimum compression length $L>Jh_0+1$ ($J=\lceil\sqrt{n}\rceil$), pigeonhole one of $J$ disjoint $h_0$-intervals ending at $L-1$ to obtain $t<L$ with $L-t\le Jh_0+1$ and $m_{t+h_0}-m_t\le n/J$. Since $Y$ is independent in $E_t$, its $r$ complement vertices cover every edge: $(n-r)m_t\le rM_t$ implies $|E_t|\le rM_t\le\frac{r(n-r)}{n-2r}(D+n/J)$, while the first merger of $Y$ realizes distances $1,\ldots,L$ so $|E_t|\ge t$. Thus
  $$
  L \le \frac{r(n-r)}{n-2r}(D+n/J)+Jh_0+1.
  $$
  Taking the minimum against Frankl on $r/n\in[0.15,0.41]$ with $D/n<0.06$ saves $\int_{0.15}^{0.41}\bigl(\frac{t^2}{2}-0.06\frac{t(1-t)}{1-2t}\bigr)\,dt$, bounded below by a 260-bin rational Riemann sum $\ge 61/25000$, giving $\le 1/6-61/25000=12317/75000=0.164226666\ldots < 0.1643$. When $D=o(n)$, every fixed $r/n<1/2$ compresses in $o(n^2)$, yielding $\limsup\operatorname{rt}/n^3\le 7/48$.

This self-contained $0.1643$ bound closes the Stage 1–2 $0<h=o(n)$ cubic regime relative to [Shitov (2019)](https://arxiv.org/abs/1901.06542). In global DFA asymptotics, Hong proves degree transport in [2611.00172v1](https://hexagonmath.org/2611.00172v1) and uniform $7/48$ in Lean 4 in [2611.00506v1](https://hexagonmath.org/2611.00506v1), and Borisov improves below $7/48$ via Bernstein polynomials in [2611.00932v1](https://hexagonmath.org/2611.00932v1). Distinct structural outputs here remain the RV26 $\mathcal E_2$ collapse curve ($\Delta_{\mathrm{Sh}}(\gamma)$, $\delta_*\approx 0.344407$, $k_{\min}=o(n)$), path/cycle prefix characterizations, exact $\alpha_{\mathrm{crit}}(\kappa)$, and radical-support avoidance below.

**Related checks.** [check_open_problem_81.py](../scripts/direct_attack/check_open_problem_81.py)
