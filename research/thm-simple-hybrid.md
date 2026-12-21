---
id: T-SIMPLE-HYBRID
status: proved
statement: "For simple strongly connected synchronizing DFAs of former rank r≥3 the hybrid bound has cubic coefficient ≤1/q−2√2/(3q^(3/2)), q=r(r−1)². The unrestricted asymptotic coefficient is at most max(c_E₂,1/12−√6/108)."
requires: [T-FIBER-ENVELOPE]
---

# Simple core-compression hybrid and sharpened Theorem D

[Route](main-rv26.md) · Uses [T-FIBER-ENVELOPE](thm-fiber-envelope.md)

<a id="direct-attack-rv26-cubic-reduction--simple-core-hybrid"></a>

For a simple strongly connected synchronizing DFA with residual core `K`
(`K \ {0} = {y : rk(y)=r}`, where `r` is the former rank), set
`J = Jac(R(A))`, `T = VJ`, `H = V/T`, `h = dim T`, `d = n-1-h`, and decompose
`H = oplus_i (C^{m_i})^{t_i}` under the core head `R_K = (langle K rangle + J)/J`.
Writing `psi_i` for the factor action and `d_i` for its rank on a core
idempotent gives `sum_i t_i d_i = r-1`. Any word `y` with `rk(y) <= k` satisfies
`sum_i t_i rank(psi_i(y)) <= min(k-1, d)`, so for `y` non-reset some factor has
`rank(psi_i(y))/d_i <= min(k-1, d)/(r-1)`. Selecting `x = k*y != 0` with `k in K`
(since core images span the simple matrix factor) ensures the `d_i`-dimensional
row space of `psi_i(x)` lies in that of `psi_i(y)`. A shortest killing word
for `x` decreases `rank(psi_i(y))` by at least `d_i` in at most
`L = min{D(2,r,n), |Lambda|}` letters, where `Lambda = {Qe : e^2=e in K \ {0}}`.
Combining Pin--Frankl compression down to rank `<= k` with core descent yields
```text
rt(A) <= min_{2<=k<=n} [ binom(n-k+2,3) + floor(min(k-1,d)/(r-1)) L ]. (SH1)
```

For `r >= 3`, putting `q = r(r-1)^2` and optimizing `k = alpha*n` in
`(1-alpha)^3/6 + alpha/q` at `alpha = 1 - sqrt(2/q)` yields the asymptotic cubic
coefficient
```text
c_simple(r) = 1/q - 2*sqrt(2)/(3*q^{3/2}).
```
At `r=3` (`q=12`), this equals
```text
1/12 - sqrt(6)/108 = 0.060652872752...
```
(a 27.2% reduction below RV26's `1/12`). Incorporating Section 1.1 for
non-simple minimal violations, RV26 Theorem 5.9 for trivial local groups in
rank two, the sink reduction `rt(A) <= rt(A_0) + n(n-1)`, and the definition of
`c_{E_2}` gives the sharpened global reduction (replacing RV26 Theorem D's
constant `1/8 = 0.125` by `< 0.060653`, a `>2.06x` reduction):
```text
c_all <= max{ c_{E_2}, 1/12 - sqrt(6)/108 }.                        (TD')
```

Finite packing floors from `(SH1)` raise RV26's simple `r=3,4,5` first
possible square-violation sizes `(13, 37, 81)` to **(18, 46, 93)**:
- `r=3`: `D(2,3,18) = 48` (critical packing `47`; at `n=17` the leave-degree
  cap gives `44` triples and hybrid cost `255 <= 256`).
- `r=4`: `D(2,4,46) = 171` (critical packing `165`).
- `r=5`: `423 <= D(2,5,93) <= 426` (critical packing `422`; a `5`-GDD of
  type `4^20 12^1` with one added point yields `423` blocks, certifying the
  exact threshold `93` independently of the exact packing number at `93`).
