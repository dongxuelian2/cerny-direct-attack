---
id: T-RELAXED-TRANSIT
status: proved
statement: "For strongly connected synchronizing sequences, if all ordered pairs admit routes of length O(n^λ), corank O(n^γ), λ∈[1,2), γ∈[0,1), and L edges have witnesses of length ≤L and corank ≤L^(1/2+o(1)) uniformly on each fixed subquadratic power range with |E_L|≥L and L≥n−1, then rt=o(n³)."
requires: [T-FILTERED-DOUBLING]
---

# A weaker multiscale criterion (unexhausted route)

[Route](main-subcubic.md) · Uses [T-FILTERED-DOUBLING](thm-filtered-doubling.md)

The proof of Theorem 9 uses a low-corank edge *supply*, not the corank of every edge or every suffix of a particular shortest word. Define
$$
H_n(L):=\min\{c:|E_{L,c}|\ge L\},
$$
with $H_n(L)=+\infty$ if the set is empty. In the quadratic-compression obstruction $c(S_n)\ge Tn^2$, it is finite at every subquadratic $L$, and
$$
H_n(L)\le \min(D_n^{\mathrm{mg}}(L),\kappa_w(L)).
$$
The inequalities follow from the two edge-count arguments in Theorem 9(1); no ordering between the two right-hand budgets is required.

Also let $P_n(h)$ be the maximum over ordered pairs $x,z$ of the minimum corank of a transit word $x\to z$ of length at most $h$. The restriction $h=n-1$ in $D_n^{\mathrm{tr}}$ is a choice of time budget, not a requirement of the lifting inequality.

**Proposition (edge-supply and relaxed-transit reduction).** Suppose there exist fixed $\lambda\in[1,2)$, $\gamma\in[0,1)$ and $C\ge1$ such that $P_n(\lceil Cn^\lambda\rceil)\le Cn^\gamma$. Fix $r\ge1$ and $\beta\in(0,1)$, put
$$
s_1=\max(\lambda,1+\gamma),\qquad s_{j+1}=\max(s_j,1+\beta s_j).
$$
If $s_r<2$ and, on a putative obstruction $c(S_n)\ge Tn^2$, $H_n(L)\le C L^\beta$ uniformly for $n-1\le L\le n^{s_r+\delta}$ for some $\delta>0$ (restricted to $L\le c(S_n)$), then $|S_n|\le 2^{-r}n+o(n)$. Consequently, if the edge-supply bound holds with exponent $1/2+o(1)$ uniformly on each fixed subquadratic power range where $|E_L|\ge L$, the relaxed-transit hypothesis implies $\operatorname{rt}=o(n^3)$.

*Proof.* The transport inequality in Theorem 9(1) becomes $M_{t,c}\le d_{t+h,c+P_n(h)}+P_n(h)$; common-neighbor lifting is unchanged. In the grid selection of Theorem 9(2), use $L_j=\lfloor\omega_n^{2j}n^{s_j}\rfloor$ and replace each occurrence of the transit time $n-1$ by $h=\lceil Cn^\lambda\rceil$ and of the transit corank by $P_n(h)$. Seed each grid with corank budget $\lceil C(2L_j)^\beta\rceil$ (and the previous budget where applicable). At its first point $M_{L_j,c}\ge2L_j/n$ by the definition of $H_n$. Because $s_1\ge\lambda,1+\gamma$, the first grid fits in $[L_1,2L_1]$ and the additive transit-corank loss is $o(M)$. Inductively $s_j\ge s_{j-1}$ and $s_{j+1}-1=\max(s_j-1,\beta s_j)$ bound the later grid budgets by $O(\omega_n^{2j}n^{s_{j+1}-1})$ and the previous budget plus transit loss by $o(M)$, exactly as in Theorem 9(2). The multiplicative pigeonhole, common-neighbor estimate, and defect-Hall doubling therefore apply unchanged. They contradict $2^r|S_n|>n+\Omega(n)$. For $\beta=1/2$ every finite iterate starting from $s_1<2$ is strictly below $2$; choose a slightly larger fixed $\beta$ for each finite $r$, then let $r$ grow and use Frankl–Pin completion as in Theorem 9(3). $\square$

Thus the original suffix burst and minimum-merge-budget burst are weaker necessary consequences of a more relevant obstruction: either no fixed subquadratic transit-time / power-saving-corank tradeoff exists, or the cheap-edge supply is insufficient at some fixed subquadratic power scale. A burst in one suffix, or even one exceptionally expensive pair, does not show this stronger obstruction.
