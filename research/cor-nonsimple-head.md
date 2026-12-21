---
id: R-NONSIMPLE-HEAD
status: proved
statement: "For simple strongly connected synchronizing DFAs with nonsimple core head the limiting cubic coefficient is at most 1/80−2√2/(3·80^(3/2))."
requires: [T-SIMPLE-HYBRID, T-CYCLIC-PACKING]
---

# Eliminating the simple cubic term from RV26 Corollary 6.4

[Route](main-rv26.md) · Uses [T-SIMPLE-HYBRID](thm-simple-hybrid.md), [T-CYCLIC-PACKING](thm-cyclic-packing.md)

*Elimination of `C_3` from RV26 Corollary 6.4.* For any simple strongly
connected DFA whose core head `R_K` is non-simple, RV26 Theorem 5.2 and
Lemma 5.5 imply either `r >= 5` or `G_e = C_3`. By `(CP1)`, the `C_3` branch has
exponent `2 + log_3 2 = 2.6309... < 3`, while the `r >= 5` branch obeys
`(SH1)` at `q >= 80`, giving the uniform asymptotic cubic bound for all
simple DFAs with non-simple core head:
```text
limsup rt(A)/n^3 <= 1/80 - 2*sqrt(2)/(3 * 80^{3/2}) = 0.011182384...
```
and `rt(A) <= (n-1)^2` holds unconditionally for all such DFAs with `n <= 28`
(the `C_3` hybrid first exceeds `(n-1)^2` at `n = 29`).
