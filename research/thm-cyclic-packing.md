---
id: T-CYCLIC-PACKING
status: proved
statement: "For a strongly connected synchronizing DFA with residual core local group C_p, p≥3 prime, |Λ|≤(n^(1+log_p 2)−n)/p, with the sum of the same bounds over class sizes in the vertical case."
requires: [L-CYCLIC-ENTROPY]
---

# Sharp polynomial packing and super-polynomial state floors

[Route](main-rv26.md) · Uses [L-CYCLIC-ENTROPY](lem-cyclic-entropy.md)

<a id="direct-attack-rv26-cyclic-entropy-packing--sharp-packing"></a>

**Theorem (Sharp cyclic-core packing bound).** For every strongly connected
synchronizing automaton `A` with residual core `K` having local group `G_e = C_p`
(`p >= 3` prime), whether `A` is simple or vertical (quasi-simple or radical),
```text
simple:    |Lambda| <= P_p(n) := (n^{1 + log_p 2} - n) / p,
vertical:  |Lambda| <= sum_{j=1}^s P_p(c_j) <= P_p(n).              (CP1)
```
Equality holds at every `n = p^k` via the copying affine family on `(Z/p)^k`
(simple) and via equal `(Z/p)^k`-fibre lifts (quasi-simple vertical).

*Proof.* By Gibbs' variational identity (`log Z = H(I,V) + alpha sum_r E[log x_{r,I+rV}]`)
and `(ENT2)`, any positive weights `x_{r,i}` yield the one-coordinate Loomis--Whitney
inequality; induction on dimension gives `T_p(A_0,...,A_{p-1}) <= prod_r |A_r|^{alpha}`,
where `T_p` counts arithmetic progressions `(x_0 + j*v)` with `v in {0,1}^t`.
Choosing `A_r = S subset (Z/p)^t`, separating `v=0` (`|S|` tuples) from `v!=0`
(`p` cyclic shifts per oriented `p`-cycle, with unique `{0,1}` increment direction
because `p >= 3`), yields at most `(|S|^{alpha} - |S|)/p = P_p(|S|)`
oriented `p`-cycles in any subset `S`.

In the simple case, RV26's rational core head is `M_d(E)` (`E = Q(zeta_p)`),
and indexing coordinates by **all nonzero core idempotents** `f in K \ {0}`
via `E`-affine retractions onto `mu_p` (sharing the global central generator
`c_{zeta_p} in Z(R_{K,Q})`) embeds `Phi: Q -> (Z/p)^t` injectively (every
core kernel arises from an idempotent in its `R`-class, and cut duality
separates every pair). On any core image `x_j = mu + v c_{zeta_p}^j`, centrality
forces `Phi_f(x_j)` to be constant (`0`-increment) or cycle through all `p`
roots with increment `+1` (`1`-increment, by rational affine independence of
`mu_p` from cyclotomic irreducibility of `sum zeta_p^j = 0`). Thus `Lambda`
bijects into a collection of `{0,1}`-oriented `p`-cycles in `Phi(Q) subset (Z/p)^t`,
proving `(CP1)`. In the vertical case, `H_{sigma,Q}` factors through `M_{d_sigma}(E)`,
class differences remain separated within each `sigma`-class, and applying
`P_p` class by class yields `sum_j P_p(c_j)`.

*Metric consequences and exact state floors.* Substituting `L = min{D(2,p,n), floor(P_p(n)), |Lambda|}`
into `(SH1)` with `r=p` gives
```text
rt(A) <= ((n-1-h)/(p(p-1))) (n^{1 + log_p 2} - n) < n^{2 + log_p 2} / [p(p-1)].
```
In a minimum-state counterexample, both the simple bound `n^{log_p 2} > 1 + (1-1/n)p(p-1)`
and the vertical bound with `c(s) = s(s-1)` (quasi-simple) or `(2s-1)(s-1)` (radical,
by `(RP1)`),
```text
n^{log_p 2} > 1 + s*p*(p-1) ( (n-1)^2/n^2 - c(s)/n^2 ),
```
force the super-polynomial floor `n > p^{(2-o(1)) log_2 p}` (eliminating RV26's
tower-type digraph-removal dependence and raising RV26's `Omega(p^4)` floor).
Exact integer/80-digit-Decimal thresholds at which the simple bounds first
exceed `(n-1)^2`:

| `p` | Unfloored pure | Pure `rt` first `n` | Pure bound there | Hybrid first `n` | Hybrid bound there | Optimal `k` |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 21 | 23 | 517 | 29 | 794 | 22 |
| 5 | 1,173 | 1,177 | 1,385,034 | 1,252 | 1,565,500 | 1,204 |
| 7 | 38,521 | 38,527 | 1,484,336,149 | 39,042 | 1,524,200,248 | 38,760 |
| 11 | 11,902,957 | 11,902,961 | 141,680,471,045,152 | 11,914,139 | 141,946,685,240,245 | 11,909,260 |
