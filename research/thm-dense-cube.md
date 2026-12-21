---
id: T-DENSE-CUBE
status: proved
statement: "For E₂ with an affine cut realization X⊆{0,1}^d and |X|>3·2^(d−2), each letter coordinate uses at most one input coordinate and rt≤d(d+1)/2."
requires: [L-CORE-ALGEBRA]
---

# Head dimension and rank in the dense E₂ regime

[Route](main-e2.md) · Uses [L-CORE-ALGEBRA](lem-core-algebra.md)

A **dimension-sensitive head-rank refinement** holds in every `E_2` DFA: with
`P = |Lambda|`, `M = binom(n,2)-P`, any word `y` with `j = rank_H(y) > 0`
induces at least `A(j) = max{j, binom(j+1,2)-M}` distinct active core pairs
(since active core roots span `Aug(Qy)`, and non-active image pairs charge
distinct missing pairs), giving suffix cost at most
`sum_{j=1}^{d_0} (P + 1 - A(j))`. Furthermore, when a cut basis realizes `Q`
affinely as `X subset {0,1}^d` with `|X| > 3 * 2^{d-2}`, every letter coordinate
depends on at most one input coordinate (multi-variable affine dependence on
`{0,1}` values misses at least one vertex per square, forcing `>= 2^{d-2}`
missing vertices), so coordinate pointer descent proves `rt(A) <= d(d+1)/2 < d^2`,
attained with equality on full `{0,1}^d` (`h = 2^d - 1 - d`).
