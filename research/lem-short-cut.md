---
id: L-SHORT-CUT
status: proved
statement: "In simple E₂ with head dimension d and minimum core fiber size k_min, some word of length ≤d has rank ≤n−k_min."
requires: [L-CORE-ALGEBRA]
---

# Dense irreducible rank two, Conditioned Shitov bound, and obstructions

[Route](main-e2.md) · Uses [L-CORE-ALGEBRA](lem-core-algebra.md)

<a id="direct-attack-rv26-dense-e2-obstructions"></a>

<a id="direct-attack-rv26-dense-e2-obstructions--cut-prefixes-and-shitov"></a>
### 5.1 Short cut prefixes and Conditioned Shitov strict improvement

Let `A in E_2` be simple with `d = n-1-h`, stationary distribution `pi > 0`
for the uniform random letter walk, core cuts `C_i` (`k_min = min_i |C_i|`),
`gamma = |Lambda|/binom(n,2)`, `delta = d/n`, `kappa = k_min/n`, and `t = 1-kappa`.
Because the core-fibre indicator space `W_F` (`dim(W_F/C 1_Q) = d`) is closed
under pullback and reset words end both inside and outside any nontrivial cut
`C`, layer stabilization of `span{pi M_w - pi : |w|<=j}` on `W_F` proves the
existence of words of length `<= d` increasing `pi(A_max)` (`s <= A_max`, rank
`<= |A_max|`) and decreasing `pi(A_min)` (`s cap A_min = empty`, rank
`<= n - k_min`). Pairing this avoiding prefix with Pin--Frankl + core descent
gives
```text
rt(A) <= min_{2<=k<=n-k_min} [ d + binom(n-k+2,3) - binom(k_min+2,3) + |Lambda| min(k-1, d) ].
```
Relative to the rounded `0.1654` Shitov benchmark, any violation of `0.1654 n^3`
inside `E_2` requires:
```text
gamma > gamma_* = 0.900194650360...,    delta > 0.3308/gamma,    kappa^3 < 3*gamma - 2*gamma^{3/2} - 0.9924,
```
in particular `kappa < 0.196609514498...` (and `0.3308/gamma` below `1` leaves
`h` unconstrained above zero only when `gamma -> 1`).
