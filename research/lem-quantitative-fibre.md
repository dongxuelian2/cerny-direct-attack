---
id: L-QUANTITATIVE-FIBRE
status: proved
statement: "For strongly connected synchronizing rt=n³/S, S≥1, there is a mass-n nonnegative row x and nonempty F with |F|,x(F)≤8S and |xw(F)−x(F)|≤γ√|w| for |w|≤⌊γ⁻²⌋, γ=200S^(3/2)/n."
requires: [P-INVERSE-MASS, L-FIBRE-PRICE]
---

# A quantitative form of the extraction in Proposition I

[Route](main-cancellation.md) · Uses [P-INVERSE-MASS](prop-inverse-mass.md), [L-FIBRE-PRICE](lem-fibre-price.md)

Suppose a strongly connected automaton has reset threshold
$n^3/S$ with $S\ge1$. There is a nonnegative row $x$ of mass $n$
and a nonempty set $F$ with $|F|,x(F)\le8S$ such that
$$
 |xw(F)-x(F)|\le\gamma\sqrt{|w|},\qquad
       \gamma=200 S^{3/2}/n,\qquad |w|\le H_0=\lfloor\gamma^{-2}\rfloor .
                                                                    \tag{K1}
$$
We use this when $8S<n$ and $H_0\ge n$. This version follows the
[fibre rank lemma](lem-fibre-price.md#cycle-rank).

Indeed use $\psi(t)=St/(S+t)$ and $\lambda=4S/n^2$ in the proof
of [Proposition I](prop-inverse-mass.md). Each active word has length at most $n^3/(4S)$
and rank at least $n/S$, by the pair bound for finishing a reset.
The tangent remainder for a fibre of masses $m,t$ now equals
$(t-m)^2/((1+m/S)^2(S+t))$. Use the same design on words through
$H_0$, writing $D_F$ for the maximum discrepancy divided by
the square root of the length. For a fibre with $m\le8S$ and
$D_F\ge\gamma$ the contribution to the averaged tangent inequality
after division by the word length is at least
$$
        \frac{D_F^2}{81n(9S+\sqrt{H_0}D_F)}
                 \ge\frac{\gamma^2}{810nS}.
$$
Thus the expected number of these fibres is at most
$810nS\lambda/\gamma^2<n/(4S)$. The mass and size cutoffs discard
at most another $n/(4S)$ fibres, proving (K1).
