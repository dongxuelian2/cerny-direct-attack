---
id: L-RANK-TWO-FRONTIER
status: proved
statement: "For an E₂ sequence approaching Shitov's relaxed coefficient the core pair density must tend to one and the smallest core cut must be o(n)."
requires: [T-PREFIX-EXTREMIZER, L-SHORT-CUT]
---

# Rank-two cores and the sublinear head regime

[Route](main-prefix.md) · Uses [T-PREFIX-EXTREMIZER](thm-prefix-extremizer.md), [L-SHORT-CUT](lem-short-cut.md)

3. **Rank-two $\gamma<1$ collapse and $0<h=o(n)$ bridge.** Retaining rank-two core descent from rank $xn$ ($0\le x\le 1/2$) replaces Frankl's tail $\frac{7}{48}n^3$ with $(1-x)^3/6-1/48+\gamma x/2$, minimized at $x=\min(1-\sqrt\gamma,1/2)$ and yielding the exact Shitov tail saving
   $$
   \Delta_{\mathrm{Sh}}(\gamma)=
   \begin{cases}
   (1-\sqrt\gamma)^2(1+2\sqrt\gamma)/6,&1/4\le\gamma\le 1,\\
   7/48-\gamma/4,&0\le\gamma<1/4.
   \end{cases}
   $$
   Combined with Stage 1–2 cuts, any $\mathcal E_2$ sequence approaching $S$ must satisfy $\gamma=1-o(1)$, $k_{\min}=o(n)$ (by Stage 2's length-$\le d$ cut-avoiding prefix and $\alpha_{\mathrm{crit}}$), pure head floor $\liminf d/n\ge 2S=0.330789415700178\ldots$, and the stronger Stage 2 active-edge floor $\liminf d/n\ge \delta_*=0.344406807262841\ldots$ solving $\delta_*/2-\delta_*^3/6=S$ (so $0\le h<(1-\delta_*)n$). Meanwhile, the $h=1$ lift satisfies every scalar frontier parameter while admitting a quadratic reset word.
