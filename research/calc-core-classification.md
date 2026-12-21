---
id: C-CORE-CLASSIFICATION
status: computer-assisted
statement: "The retained C_n, transposition-fold, fixed ternary and direct binary obstructions occur in irreducible E₂, while the tested selector-coded examples lie outside E₂."
requires: [L-CORE-ALGEBRA]
---

# Classification of repository obstructions in reduced classes

[Route](main-e2.md) · Uses [L-CORE-ALGEBRA](lem-core-algebra.md)

<a id="direct-attack-rv26-dense-e2-obstructions--obstruction-survival"></a>

| Obstruction family | Residual classification | Scope summary |
|---|---|---|
| Terminal-window Cerny barrier (`C_n`) | Irreducible `E_2` | All `n>=2`; distance spectrum `1..binom(n,2)` (`n=3..12`) |
| Quadratic bridge (`C_{6h}`) | Irreducible `E_2` | All `h>=1`; bridge costs `8,28,60` (`h=1,2,3`) |
| Transposition-fold image extension | Irreducible `E_2` | All `r>=2`; entry costs `5,9,14,20` (`r=2..5`) |
| Fixed ternary image extension | Irreducible `E_2` | All `p>=2` |
| Direct fixed binary image extension | Irreducible `E_2` | All `p>=2`; entry `5,8,13,18`, `rt=5,9,17,25` (`p=2..5`) |
| Permutation-averaging embedding | Irreducible `E_2` | Full symmetric group on embedded core |
| Augmented all-optimal log counter | Irreducible `E_2` | Base counter excluded; `Sym`-augmented `n=3,7,15` in `E_2` |
| Locally shortest log history | Irreducible `E_2` | All `d>=3`, `n=2^d-1` |
| Optimal phase dependence | Irreducible `E_2` | Two 5-state witnesses (`rt=15,14`) |
| Unique shortest binary dependence | Irreducible `E_2` | 5-state witness (`rt=4`, `abaa`) |
| Kari 6-state inverse shrink | Irreducible `E_2` | `rt=25`, `\|Lambda\|=15`, 1 shrink |
| Antipodal corank slack | Irreducible `E_2` | Odd `m>=3`; `11` singular letters at `m=5` |
| Completed Figure 3 controls | Irreducible `E_2` | Sizes `9, 12`, `rt=38, 63` |
| Selector-coded fixed binary extension | Quasi-simple | Outside `E_2`; all `p>=2` |
| Balanced-cuts (`A_{b,s}`, RV26 Ex. 6.5) | Quasi-simple | Outside `E_2`; eliminated by bijective-return lift |
| Bijective-edge sharp return family | Quasi-simple | Outside `E_2`; all `h,s>=2` (`cutoff=2s-1`) |
| Kari coordinate products (`d>=2`) | Outside residual classes | Boolean congruence lattice (`rt=50` at `n=36`) |
| Nonbijective uniform cutoff family | Outside residual classes | All odd `h>=3`; two pair atoms (`cutoff=h+1`) |
| Nonuniform odd-tail short-return cutoff | Outside residual classes | All odd `t>=3`; cross-fibre twin atom |

**Related checks.** [check_rv26_structural_reductions.py](../scripts/direct_attack/check_rv26_structural_reductions.py)
