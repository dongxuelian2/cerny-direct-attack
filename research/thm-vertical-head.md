---
id: T-VERTICAL-HEAD
status: proved
statement: "In the strongly connected quasi-simple or radical case with monolith σ and quotient size s, vertical head descent with radical pre-multiplication gives rt≤2rt(A/σ)+s−1+F(A,σ)."
requires: [T-FIBER-ENVELOPE]
---

# Vertical core head, radical pre-multiplication, and bijective returns

[Route](main-rv26.md) · Uses [T-FIBER-ENVELOPE](thm-fiber-envelope.md)

<a id="direct-attack-rv26-vertical-radical"></a>

Let `A` be strongly connected and quasi-simple or radical with monolith `sigma`,
quotient size `s=|Q/sigma|`, minimum class size `b=min_j c_j`, `N=Rad(A) subset I(sigma)`,
`S = M(A)/N`, fibre ideal `J_sigma = Syn(A/sigma)/N`, and vertical module
`U = U_sigma = span{delta_p - delta_q : p sigma q}` (`dim U = n-s`). Write
`B = <K>`, `J = Jac(R_sigma)`, `T = UJ`, `H_sigma = U/T`, and `d_sigma = n-s-dim T`.

<a id="direct-attack-rv26-vertical-radical--zero-detection-and-premultiplication"></a>
### 2.1 Vertical core head and exact radical pre-multiplication

For every nonzero `y in J_sigma`, its generated ideal contains the completely
`0`-simple vertical core `K`; picking a core idempotent `f = uk in K` gives
`Uf = Aug_C(Qf) != 0`, so `Uy != 0`. Thus `Uy = 0` iff `y = 0` in `S`, even
though distinct core idempotents can induce the same action on `U` (witnessed
on RV26's 4-state radical DFA by adjoining `v=(0,3,0,3)`, giving `av=a`,
`va=v`, and identical action on `delta_0 - delta_3`). Moreover, for any
distinct `p,q in Qe`, `(delta_p - delta_q)B` defines an atomic sub-congruence
of `sigma`, yielding `UB = U`, semisimple corner `e R_sigma e = C G_e`,
`T = {u in U : uB = 0}`, in-class injectivity of `q |-> (delta_q - delta_{q_C}) + T`,
rational module decomposition, and the factor rank identities
`sum t_i m_i = d_sigma` and `sum t_i d_i = r-1`.

With `L_sigma = min{|Lambda|, sum_j D(2,r,c_j)}` (zero terms for `c_j < r`),
annihilating `u_0 r` in `S` (where `u_0 in Syn(A/sigma)` has length
`rt(A/sigma)` and `r` is a quotient route of length `<= s-1` to a minimum
`sigma`-class) costs at most
```text
F(A,sigma) <= min_{2<=k<=b} [ sum_j(J_b(c_j) - J_k(c_j)) + floor(min(k-1,d_sigma)/(r-1)) L_sigma ],
```
and `0` if `b < r`. Set `w := u_0 r z in N subset I(sigma)`.
- **Quasi-simple:** `N = Syn(A)`, so `w in Syn(A)` gives
  `rt(A) <= rt(A/sigma) + (s-1) + F(A,sigma)`.
- **Radical pre-multiplication:** Since `u_0 in Syn(A/sigma)` maps `Q` into a
  single `sigma`-class and `w in I(sigma)` is constant on every `sigma`-class,
  `u_0 w = u_0^2 r z in Syn(A/sigma) I(sigma) subset Syn(A)` resets `A`, giving
```text
rt(A) <= 2*rt(A/sigma) + (s-1) + F(A,sigma).                        (RP1)
```
This removes RV26's `(1/2) n^{5/2}` radical pair-merging suffix (RV26 Lemma 7.4)
and avoids doubling `F(A,sigma)` or `s-1`. When the residual rank is `r >= 3`,
splitting at `beta = b/n <= 0.49` versus `beta > 0.49` (after `0.01n` rank
compression across two classes) strictly lowers the fibre cubic coefficient
below `1/48 - 1/3600`.
