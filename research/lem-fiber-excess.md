---
id: L-FIBER-EXCESS
status: proved
statement: "For a word u of corank r, if Δ(u)=Σ_{|f|≥2}(|f|−2) over its fibers, then the singleton inputs number n−2r+Δ(u)."
requires: [D-ACTIONS]
---

# Fibre excess, radical-support avoidance, and open targets

[Route](main-prefix.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-e2-corank-prefix--fibre-excess-and-open-targets"></a>

For any word $u$ of exact corank $r$, kernel excess $\Delta(u)=\sum_{|f|\ge 2}(|f|-2)$ satisfies $|A|=n-2r+\Delta(u)$ on singleton inputs $A$, putting $B_0=Q\setminus A$. For a simple rank-two automaton with radical $T$ ($h=\dim T$, $d=n-1-h$) and $T_{B_0}=T\cap\mathbb C^{B_0}$, whenever $|A|>h-\dim T_{B_0}$ the affine plateau argument works in $V/T$: differences supported on $B_0$ span dimension at most $|B_0|-1-\dim T_{B_0}=W-1<d$, shrinking the stable avoidance window in the discrete compression bound to
$$
W = 2r - \Delta(u) - \dim T_{B_0}.
$$
Hence forcing a zero gap or certified window $W\le 2r-\zeta n$ across a fixed subinterval of $(x_0,y_0)$ gives an unconditional strict cubic improvement over $S$, even rank by rank without word compatibility. Equal-rank witnesses $Y=Qu$ yield the stronger window $r+1$ via per-fibre augmentation differences, matching Borisov's Theorem 1.4. While $\mathcal C_n$ shows full $\gamma=1$, $d=n-1$, and $k_{\min}=1$ still allow $\Delta(u)=0$ on shortest prefixes up to $\lfloor n/2\rfloor$, Černý simultaneously supplies a linear prefix; resolving whether general bounded-alphabet automata satisfy $\lambda_k=O(k^2)$ through a positive fraction, whether reducible $\mathcal E_2$ with $0<h=o(n)$ obeys a uniform quadratic reset bound, and whether the continuous measure $\mu_*$ is realized by any finite DFA family remain open.

Exact reproducible checks (`py run.py script scripts/direct_attack/check_e2_corank_prefix.py`):

| Check | Coverage | Verified outcome |
| --- | --- | --- |
| Path, `averaging/n`, and Černý profiles | $3\le n\le 12$, every corank | Exact $\lambda_k$ formulas and Černý fibre excess $\Delta\in\{0,1\}$ |
| Rystsov $h=1$ and 4-letter cyclic lifts | $6\le n\le 14$, `audit` up to $n=9$ | Exact $2+\binom{k-2}{2}$ and $\le 2k-5$; $(h,P,k_{\min})=(1,\binom{n}{2}-2,1)$ |
| Circular sweeps and bounded controls | $780$ sweeps, $566$ defect-1 DFAs, Kari, Dżyga (`p=3..6`), double-cycle (`p=3..8`) | Terminal half-corank $\le n-1+k$; defect-1 $\le k^2$; Kari $(17,25)$; Dżyga $2p-1$ and $\mu(0)=4p$ |
| Exact LP and $\gamma$-tail frontier | Rational identities and bisection brackets | $S=8257/49923$, $\alpha_{\mathrm{crit}}(\kappa)$, $\Delta_{\mathrm{Sh}}(\gamma)$, $\delta_*\ge 0.344406807$ |
| Uniform sub-Shitov certificates & fibre excess | Rational LP + 260-bin Riemann sum; 4 DFAs; bounded prefix BFS | Large branch $\le 0.164269055$, small branch $\le 12317/75000$, degree transport and $\|A\|=n-2r+\Delta(u)$ |

## Verification sources

- [check_e2_corank_prefix.py](../scripts/direct_attack/check_e2_corank_prefix.py)
