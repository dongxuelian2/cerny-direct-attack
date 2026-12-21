---
id: L-HEAD-TRANSFER
status: computer-assisted
statement: "Under D(n−1)=o(n) the recorded rational certificates give limsup rt/n³≤37664413/259200000 in the E₂ setting."
requires: [L-PROJECTIVE-DESCENT, T-SUPPORT-ESCAPE]
---

# Hong–Borisov transfers and sharpened $\mathcal E_2$ frontier

[Route](main-e2.md) · Uses [L-PROJECTIVE-DESCENT](lem-projective-descent.md), [T-SUPPORT-ESCAPE](thm-support-escape.md)

**Hong–Borisov transfers and sharpened $\mathcal E_2$ frontier.**
1. *One-letter minimum-support saving (arbitrary $h$).* Because some original letter is singular on $T$, $D(1)\ge\lceil u_{\min}/2\rceil$ holds directly from that single letter, independently of $\ell_T$; hence $u_{\min}\ge\alpha n$ ($0<\alpha\le 1$) yields $\limsup\operatorname{rt}(A)/n^3\le \frac{7}{48}-\alpha/3000$ (improving to $\frac{7}{48}-1/5000$ for $1/5\le\alpha\le 3/5$) unconditionally by Borisov Lemmas 3.4–3.5 and Proposition 3.6. The same bound holds whenever $|U_T|\ge\alpha n$ and $\ell_T=o(n^2)$ (e.g., $h2^h=o(n^2)$), improving to $\frac{7}{48}-1/1600$ at $U_T=Q$.
2. *Linear proper support ($0<\kappa\le 1/2$).* When $U_T\subsetneq Q$ and $K=\max(h,\lceil s/2\rceil)\ge\kappa n-o(n)$, starting Borisov's Case C direct compression cap at corank $K$ via Support Escape ($\lambda_K\le K^2=O(n^2)$) gives net saving $f_\kappa(c)=\frac{c}{16}+(\kappa-\frac7{16})c^2-\frac{23c^3}{48}\ge f_\kappa(c_0)>0$ ($c_0=(50\cdot 10^{14}2^{10^8})^{-1}$), yielding an explicit uniform bound below $7/48$ (and $(1-\kappa^3)/6$ for $\kappa>1/2$; at $h=1$ with $s\ge\sigma n$, saving is at least $\sigma/3000$).
3. *Sharpened $7/48$ $\mathcal E_2$ frontier.* Truncating Borisov's improved prefix sums at $a_0=301/400$ and appending projective-direction head descent gives leading coefficient at most $\frac7{48}-\varepsilon_{\rm sc}-\bigl(\frac{1-A^3}{6}-\frac{\gamma_\ell(1-A)}{2}\bigr)$ where $\gamma_\ell=P_\ell/\binom n2$, $A=\max(a_0,\sqrt{\gamma_\ell})$, and $\varepsilon_{\rm sc}=(2000\cdot 50\cdot 10^{14}2^{10^8})^{-1}$ (giving $\le 0.1445616773$ at $\gamma_\ell\le 0.9$ and $\le 0.1406527491$ at $\gamma_\ell\le 0.8$). Any $\mathcal E_2$ sequence approaching $7/48$ must satisfy $\gamma_\ell\to 1$ (hence $\gamma\to 1$), $k_{\min}=o(n)$, and $\liminf d/n\ge 0.300732777897\ldots$ solving $\delta/2-\delta^3/6=7/48$.
4. *Conditional $D(n-1)=o(n)$ bound.* When $D(n-1)=o(n)$, degree transport eliminates the half-corank prefix at cubic order; three exact rational Bernstein certificates certifying $S_{\rm rat}(c)\ge 55/82944$ on $[0.1,6/17]$ and $[6/17,0.5]$ and $(c^3-1/8)/6+S_{\rm rat}(c)\ge 55/82944$ on $[0.5,0.505]$ (with direct Pin–Frankl $(1-0.505^3)/6<0.145203$ above $0.505$), together with Case B's $35937/250000=0.143748$, establish
   $$
   \limsup_{n\to\infty}\frac{\operatorname{rt}(A)}{n^3}\le \frac{7}{48}-\frac{55}{82944}+\frac{14}{10^5}=\frac{37664413}{259200000}=0.1453102353395\ldots < 0.145310235340.
   $$

**Related checks.** [check_open_problem_81.py](../scripts/direct_attack/check_open_problem_81.py)
