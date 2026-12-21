---
id: L-SINGLE-REMAINDER
status: proved
statement: "Under the same positive test mass hypothesis, if |Up|=1 then a nonnegative remainder z in such a decomposition is impossible whenever (|z|+1)(n+|p|)=o(n²), in particular for sublinear mass and linear length."
requires: [L-BOUNDED-REMAINDER, T-MOVING-LEVELS]
---

# A sublinear remainder for a single output

[Route](main-cancellation.md) · Uses [L-BOUNDED-REMAINDER](lem-bounded-remainder.md), [T-MOVING-LEVELS](thm-moving-levels.md)

<a id="global-selector-remainder"></a>

**Lemma XXIX.** In [Lemma XXVIII](lem-bounded-remainder.md), if $|Up|=1$, one can replace
$|z|=O(1)$ by $|z|=o(n)$. More generally let
$(|z|+1)(n+|p|)=o(n^2)$ and $|Up|=1$. Then the same
decomposition is impossible.

*Proof.* Set $B=1+|z|$, $T=n+|p|$, and choose $\ell$ with
$BT=o(\ell)$ and $\ell=o(n^2)$. For every $|v|\le2\ell$,
$\|zv\|_\infty\le c+1$ for large $n$, by routing any atom to
$U$ and using [(N6)](lem-bounded-remainder.md). Among these words maximize
$$
                 \|zv\|_2^2-(c+1)B|v|/\ell .
$$
The maximum is nonnegative, so $|v|\le\ell$. Put $Z=zv$.
The increase in [(N7)](lem-bounded-remainder.md) is now at most $(c+1)BT/\ell=o(1)$.
Since $Up$ is a singleton, **one** largest entry accounts
for the whole $Z$ contribution to each test through length
$n$ up to $o(1)$. This contribution is within $o(1)$ of
a member of a fixed finite set by [(N6)](lem-bounded-remainder.md) and the finite set
of permitted weights of $a$. Adjoin zero and discard negative
members. Every individual $Z$ entry is uniformly close to
this set. Indeed any exceptional entry would be bounded
away from zero on a subsequence. Route it into $U$ to make
it the unique large entry of that test.

Round each $Z$ entry to the nearest member. The total error
on each test tends uniformly to zero since the entries
apart from a largest one have total $o(1)$ and round to zero.
Rounding $a$ before applying $v$ as in [Lemma XXVIII](lem-bounded-remainder.md) now gives
the same contradiction. $\square$

**Consequence.** For fixed $k$ and $D=O(n)$ in [Theorem XXVI](thm-moving-levels.md),
the sets $U_F$ themselves have no selectors of length $O(n)$
under positive cubic delay. Indeed pass to limits of the $k$
densities and let $z$ be the part of $y$ on classes of limiting
density zero. Then $|z|=o(n)$. If $Qv\cap U_F$ is a singleton,
apply Lemma XXIX to $v^{-1}U_F$ with the compressing word $v$,
using [(N1)](thm-moving-levels.md) with suffix $v$. The set is proper for large $n$
since $yv(U_F)=O(1)$ and $y$ has mass $n$.
In particular every $U_F$ meets $C$ at least twice.
