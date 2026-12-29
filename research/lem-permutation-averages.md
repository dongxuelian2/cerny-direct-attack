---
id: L-PERMUTATION-AVERAGES
status: proved
statement: "For permutation letters on n points let P be an orbit of size m≥2 and J the projection averaging within each orbit. Suppose for every centered row y on P some permutation word g with 1≤|g|≤n has ‖yM_g−y‖²≥λ|g|‖y‖² on P, λ>0. Put A=1/λ+∑sᵢ²≤1/λ+(n−m)² with sᵢ the other orbit sizes. For any two rows u,v on Q of norm ≤B (B≥1) and 0<τ<1, a convex combination R of permutation words through length n+⌈8A ln(2B²/τ²)⌉ satisfies ‖uR−uJ‖,‖vR−vJ‖≤τ."
requires: [D-ACTIONS]
---

# Averaging two rows within permutation orbits

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md)

Here $J$ has entry $1/|C|$ at any two indices in the same orbit
$C$, and zero between different orbits. It commutes with all the
given permutations, with $JM_g=M_gJ=J$. The same short convex
combination must work for both given rows. It may depend on them.

On another orbit $C$ of size $s\ge2$, take any row $a$ of mean
zero on $C$. If nonzero, its range has length at least
$\|a\|/\sqrt{s}$. A permutation word taking a minimum to a maximum
has length at most $s-1$ and changes the terminal coordinate by
that range. Hence on this orbit we may use rate $1/s^2$. Singleton
orbits have zero variance. The sum of the reciprocal rates over
the nonsingleton orbits is at most $A$.

Start with the rows $u,v$. At any step let $E$ be the sum of their
squared distances from their respective orbit averages. If $E>0$,
some row and some orbit have squared distance on that orbit times
its rate at least $E/(2A)$. This follows by summing the contrary
inequalities with reciprocal rates. Choose the word $g$ for that
row on that orbit. Multiplying both rows by $(I+M_g)/2$ subtracts
one quarter of their total squared displacement from $E$, since
the average rows are fixed. Hence

$$
 E'\le E(1-|g|/(8A))\le E\exp(-|g|/(8A)).
$$

Every word costs at most $n$. Starting from $E\le2B^2$, stop
when $E\le\tau^2$. Before the last step the total cost is less than
$8A\ln(2B^2/\tau^2)$. Expanding the product of the averaging
operators gives $R$ of the claimed cost.

One may use zero for the second row. The need for two arises in
[removing exceptional states](lem-permutation-clearing.md), where
one test measures growth and the other counts states outside $P$
entering the current set.
