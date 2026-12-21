---
id: T-RYSTSOV-LIFT
status: proved
statement: "For m=n−4≥2 the reducible E₂ Rystsov path lift with h=1 has reset threshold m(m+1)/2+2."
requires: [L-CORE-ALGEBRA]
---

# Exact quadratic h=1 growth and dense Boolean-cube d^2 bound

[Route](main-e2.md) · Uses [L-CORE-ALGEBRA](lem-core-algebra.md)

<a id="direct-attack-rv26-open-problem-81--rystsov-and-pointer"></a>

**Theorem (Rystsov path lift in reducible `E_2`).** For `m = n-4 >= 2`,
partition `Q = S cup O` with `S={0,1,2,3}` and `O={o_1,...,o_m}`. Take the
generators: 4-cycle `(0 1 2 3)`, involution `(0 1)(2 3)`, the `m-1` adjacent
transpositions `(o_i o_{i+1})`, and the defect-2 map `b`: `{0,1} -> 0`,
`{2,3} -> o_1`, `o_1 -> 1`, fixing `o_i` (`i>1`). Then `A` is simple, belongs to
`E_2` with `h=1` (`T = C(delta_0 - delta_1 + delta_2 - delta_3)`), has
`|Lambda| = binom(n,2)-2`, `k_min = 1`, and exact reset threshold
```text
rt(A) = m(m+1)/2 + 2 = (n-4)(n-3)/2 + 2.                           (RL1)
```
*Proof.* Independent transitive actions on `S,O` connected by `b` give strong
connectivity; simplicity follows because any identification in `O` collapses
`O` and crosses to `S` via `b`, while any pair in `S` rotates to cross the
two balanced pairs `{0,1},{2,3}` of `b`. The potential `sum_{o_i in X} i`
decreases by at most `1` per letter, starts with `0` decrease on the first `b`,
and must reach `{0,1}` or `{2,3}` (no outside states) before the final `b`,
giving lower bound `1 + m(m+1)/2 + 1`. Resetting `o_1,...,o_m` sequentially via
`(o_i ... o_1) b` matches equality. The leading coefficient `1/2` holds relative
to both `n^2` and `d^2`; exceeding `d^2` or `(n-1)^2` for general reducible
`E_2` remains **OPEN**.
