---
id: T-CONDITIONED-SHITOV
status: proved
statement: "If synchronizing DFAs attain corank ≥κn in O(n) letters for fixed 0<κ≤1/2, their cubic limsup is ≤7/48+2 max{1/216, max(−2x³−4y³+3y²)/24}, the inner domain 0≤x≤y≤1/2, y≤5x/2−2κ."
requires: [D-ACTIONS]
---

# Conditioned Shitov bound for positive cut fraction

[Route](main-prefix.md) · Uses [D-ACTIONS](def-actions.md)

**Theorem (Conditioned Shitov bound for positive cut fraction).** Whenever an
automaton reaches corank `>= c_n >= kappa*n` in length `O(n)` (for instance via
the avoiding cut prefix `c_n >= k_min` in `E_2` within `d <= n`),
```text
limsup_{n->infty} rt(A)/n^3 <= 7/48 + 2 max{ 1/216, max_{0<=x<=y<=1/2, y <= (5/2)x - 2*kappa} (-2x^3 - 4y^3 + 3y^2)/24 }.
```
For every fixed `kappa > 0`, this upper bound lies strictly below Shitov's
exact constant `7/48 + 15625/798768 = 0.165394707850...` (`0.1652385899...` at
`kappa=0.01`, `0.1644895077...` at `kappa=0.05`, `0.1632426007...` at
`kappa=0.10`).

*Proof.* Letting `lambda_i` be the minimum word length to corank `i`, any early
gaps below `c_n` lie inside `lambda_{c_n} = O(n)`, contributing `O(n)` to
Shitov's weighted sum `2 sum_{j<=r} j s_j` for `r in [rho, floor(n/2))` and
absorbing into `O(n^2)`. The remaining gap multiplicity budget becomes
`sum s_j <= rho - c_n`, tightening Shitov's LP constraint from
`y <= (5/2)x` to `y <= (5/2)x - 2*kappa` after mass shifting and saturation
perturbation `Delta s_beta = -eps`, `Delta s_j = eps(j-beta+1)`,
`Delta s_{j+1} = -eps(j-beta)`. Because Shitov's unique unconstrained optimizer
`(x,y) = (25/129, 125/258)` satisfies `y = (5/2)x`, compactness separates it
for every `kappa > 0`.

**Terminal-filtration barrier.** Combining the rank-conditioned count bound
`C(k) <= P - max(k-1, binom(k,2)-M) + 1` with the independent terminal wedge
bound `binom(a,2) + min_{L>=1} (L - tau_a(T_L))` (`a = n-k+2`) satisfies
`(binom(n,2) - binom(k,2) + 1) - binom(n-k+2,2) = (k-2)(n-k) >= 0` on `C_n`,
where `kappa = 1/n = o(1)` also collapses the Conditioned Shitov gain. Hence
any further cubic improvement below Shitov must couple actual prefix images to
multi-rank pair compatibility inside the sole remaining bottleneck: dense
irreducible `E_2` with `gamma > 0.90019465...`, `delta > 0.3308/gamma`, and
`k_min = o(n)`.
