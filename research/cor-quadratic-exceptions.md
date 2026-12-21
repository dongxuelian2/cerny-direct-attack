---
id: R-QUADRATIC-EXCEPTIONS
status: proved
statement: "Under (AG1) and (AG8) with fixed |Ft|≤j, h=max(1,|E|) cannot satisfy h²(n+|v|)+h|t|=o(B). Thus B=n^(2−o(1)), |v|≤n^(2−ξ), t empty and fixed 0<ξ≤1 require ≥n^(ξ/2−o(1)) exceptions."
requires: [T-PRESCRIBED-COORDINATE, T-MANY-EXCEPTIONS]
---

# A quadratic budget in the number of companions

[Route](main-pair-orbits.md) · Uses [T-PRESCRIBED-COORDINATE](thm-prescribed-coordinate.md), [T-MANY-EXCEPTIONS](thm-many-exceptions.md)

**Consequence for [Theorem LXX](thm-many-exceptions.md).** For fixed $j$ one may replace
[(AG9)](thm-many-exceptions.md) by
$$
                  h^2(n+|v|)+h|t|=o(B).                            \tag{AG13}
$$
Keep the routing of $E$ and the extra point in the proof of
[Theorem LXX](thm-many-exceptions.md). Each time [(AG6)](thm-select-one.md) was used to select one point,
apply [(AG12)](thm-prescribed-coordinate.md) to it with any $q\in F$ and the other points as
$C$. Their separation through $\lfloor B/4\rfloor$ suffices
by (AG13). The cost of constructing $X$ has already been
accounted for in [(AG8)](thm-many-exceptions.md). In particular when $B=n^{2-o(1)}$,
$|v|\le n^{2-\xi}$, $t$ empty and $0<\xi\le1$, a row as in
[(AG8)](thm-many-exceptions.md) requires at least $n^{\xi/2-o(1)}$ exceptions.
