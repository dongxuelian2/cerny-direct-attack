---
id: T-JOINT-DIMENSION
status: proved
statement: "For the priced Y and quotient V in (J2), the matrix with suffix columns t, |t|≤h, stacking [e_{Y∩(st)⁻¹P}] over all prefixes |s|≤h and the full b_{t⁻¹P}, has rank O(n) independently of field and alphabet."
requires: [L-ERASURE-RELATIONS, L-SPARSE-COORDINATES]
---

# A linear dimension bound for simultaneous readings

[Route](main-joint.md) · Uses [L-ERASURE-RELATIONS](lem-erasure-relations.md), [L-SPARSE-COORDINATES](lem-sparse-coordinates.md)

<a id="global-joint-rank"></a>

For $|s|,|t|\le h$ form the three-index array
$$
               \mathcal T(s,t)=[e_{Y\cap(st)^{-1}P}]\in V .         \tag{J3}
$$
The third index is a coordinate in any basis of $V$. Its
projection $\pi$ recovers the entire inverse set. The contraction
by $\theta$ gives one everywhere. Equation [(J2)](lem-erasure-relations.md) rules out computing
this last contraction from the incidence entries by a single
linear functional, even on the column with empty prefix and
suffix lengths through $n$.

**Theorem XX.** The flattening of (J3) with columns indexed by
$t$ and rows by $s$ together with a coordinate of $V$ has rank
$O(n)$. The constant is independent of the field and of the
alphabet. One may include the additional rows
$b_{t^{-1}P}\in\mathbb K^Q$ in the same bound.

*Proof.* Choose a constant $\xi>0$ so small that
$(D+1)\xi n\le J$ for large $n$. Select at most
$1+1/\xi$ sets $Ys_i$ with $|s_i|\le h$, starting with $Y$,
adding one whenever it contributes more than $\xi n$ new
vertices. Write $C$ for their union. Every $Ys$ in the window
has at most $\xi n$ points outside $C$. Each such point has
at most $D+1$ preimages in $Y$. Thus
$$
                 W_s=\{y\in Y:ys\notin C\},\qquad |W_s|\le J .
$$
Every $t^{-1}P$ has at most $d=(D+1)\lceil1+1/\xi\rceil$ points
in $C$, by lifting through each selected $s_i$.

Work first with the free vector space on suffix words $t$ of
length at most $h$. Let $L$ be the span of relations among
$b_{t^{-1}P\cap C}$ supported on at most $J$ words. We claim
that the quotient by $L$ has dimension $O(n)$. Choose a basis
of the quotient from the words. Take a uniformly random subset
$S$ of $C$ of size $\min(|C|,\lfloor J/2\rfloor)$. Every chosen
basis word has probability at least a fixed positive constant of
having its entire restricted support in $S$, by the bound $d$.
There are at most $|S|$ basis words with support inside $S$.
Otherwise some $|S|+1\le J$ of them are dependent on $C$,
contradicting their independence modulo $L$. Taking expectations
proves the claim.

Now intersect $L$ with the kernel of the full incidence map on
$Q$, at a further cost of at most $n$ dimensions. For an element
of this intersection write it as a sum of defining relations
of $L$ and fix any prefix $s$. Send each word $t$ to
$e_{Y\cap(st)^{-1}P}$. Each summand has incidence supported in
$W_s$, since it vanished on $C$. The sum has zero incidence
by the full condition on $Q$. Thus this sum maps to $N$, for
**every** $s$. This proves the joint rank bound. $\square$
