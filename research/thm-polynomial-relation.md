---
id: T-POLYNOMIAL-RELATION
status: proved
statement: "Under strongly connected cubic delay, along a subsequence there are ξ>0, B=n^(2−o(1)), |v|≤n^(2−ξ) and p satisfying (AA13) through B. Over every field, any relation of ≤n^(ξ/2) inverse columns of v⁻¹{p} on Qz with |z|+max|w_i|≤B/4 has coefficient sum zero."
requires: [R-QUADRATIC-PROTECTION, T-UNIVERSAL-RECORDS, P-COLUMN-ELIMINATION]
---

# A polynomial lower bound for the size of a relation over every field

[Route](main-selectors.md) · Uses [R-QUADRATIC-PROTECTION](cor-quadratic-protection.md), [T-UNIVERSAL-RECORDS](thm-universal-records.md), [P-COLUMN-ELIMINATION](prop-column-elimination.md)

<a id="global-polynomial-circuit"></a>

**Theorem XLIX.** On a subsequence of every strongly connected
sequence with $\operatorname{rt}\ge\delta n^3$ there are
$\xi>0$, $B=n^{2-o(1)}$, a word $v$ of length at most
$n^{2-\xi}$ and an output $p\in Qv$ satisfying [(AA13)](cor-quadratic-protection.md) with
$B$ in place of $\sigma n^2$. For $P=v^{-1}\{p\}$, every
relation over any field
$$
 \sum_{i=1}^s a_i\, b_{w_i^{-1}P}|_X=0,\qquad
 X=Qz,\quad |z|+\max_i|w_i|\le B/4,\quad
                          s\le n^{\xi/2}                           \tag{AA15}
$$
has $\sum_i a_i=0$. On all these windows each inverse
$w_i^{-1}P$ lies in a single fibre of a word of length
$|w_i|+|v|$. There is also a choice of $X$ with $|z|\le B/8$
and $|X|=\Omega_\delta(n)$ on which every inverse through
$B/8$ has size $n^{o(1)}$ or less.

*Proof.* As in [Corollary XLVIII](cor-quadratic-protection.md) choose a bounded size at which
the maximum avoidance time is $\Omega(n^2)$. For each $i$ up
to this size, let $A_i$ be the maximum for size $i$, with $A_0=0$.
Pass to limits of
$$
         \frac{\log(\max\{n,\min(A_i,n^2)\})}{\log n}.
$$
Choose the first $j$ at which the limit equals two. Fix $\xi>0$
small enough that $\max(n,A_{j-1})\le n^{2-\xi}$. Choose a set
attaining $A_j$, a point $p$ in it, and a word $v$ avoiding the
other points as above. Apply [Lemma XLVI](lem-unavoidable-mass.md) with $H$ the smaller
of its available quadratic mass window and
$\lfloor\min(A_j,n^2)/2\rfloor$. Thus $P$ is hit throughout
$H=n^{2-o(1)}$, $D\ge H/2$ and $G=n^{o(1)}$. Inequality [(AA12)](thm-protected-output.md)
gives separation through $B=\lfloor D/(2G)\rfloor$, since
$|v|+2G(|v|+n)=o(D)$.

Use [(AA14)](cor-quadratic-protection.md) with this budget. The selector for $P$ there
has length at most $|v|+n-1$. Apply the elimination proof of
[(I4)](prop-column-elimination.md), which uses addition and restriction over the given field.
At least $\Omega(B/(|v|+n))\ge n^{\xi-o(1)}$ eliminations
are available with the indicated slack. This proves (AA15).
Each inverse is the full fibre of $w_i v$ at $p$. Apply
[Theorem XLIV](thm-universal-records.md) with the singleton targets, the original mass
bound from [(K1)](lem-quantitative-fibre.md) and
$T=\lfloor B/(8n\lceil\log_2(n+1)\rceil)\rfloor$. Then [(AA3)](thm-universal-records.md)
applies to $w_i v$ for $|w_i|\le B/8$ and has right hand
side $n^{o(1)}$. The rank lower bound follows from the pair
bound for finishing a reset. $\square$

The choices of $j$ in the two constructions serve different
purposes. The first keeps a fixed positive fraction of $n^2$.
The second gives a polynomial number of uses of the selector.
Its lifting rule is independent of the sizes of the coefficients
and of the characteristic of the field.

## Two orders of protection

[Theorems XLVI–XLIX](lem-unavoidable-mass.md#global-fibre-protection) give a
general reduction to the selector problem with length parameters.
Here $P=v^{-1}\{p\}$, $p\in Qv$. Both conclusions
$$
      Qwv\ni p,\qquad pw\notin(Qv\setminus\{p\})w
                                  \qquad (|w|\le B)
$$
hold on a subsequence of every strongly connected cubic sequence.
There are two choices of scale.

| Length of $v$ | Common window $B$ | Construction |
|---|---|---|
| $o(n^2)$ | $\Omega(n^2)$ | First bounded set size with positive normalized avoidance time |
| $\le n^{2-\xi}$ for fixed $\xi>0$ | $n^{2-o(1)}$ | First bounded set size with limiting avoidance exponent two |

Take a worst set of the indicated size. Use $v$ avoiding all
but one of its points. The first conclusion then holds on a long
window. For the second, use [(Q1)](lem-suffix-domination.md) with the uniform row. A single
averaged row assigns mass at least $T/(2n)$ to **every** short
inverse of every unavoidable set, and has bounded mass per fibre
by [(K1)](lem-quantitative-fibre.md). A short merger of $p$ with a second output would yield
a word $g=vsvtr$ in [(AA12)](thm-protected-output.md) mapping both $P$ and a disjoint inverse
$E$ into $P$. The disjoint sets $P,E,g^{-1}E,\ldots$ inside one
fibre violate the mass bound. This is the step that turns
unavoidability into separation.

Apply the two orders of word extension separately.

* Prepending a route isolates a selected point inside the tests
  containing it, after restriction to a smaller image. By [(I4)](prop-column-elimination.md)
  and (AA15), every relation among at most $n^{\xi/2}$ tests
  on $X=Qz$, $|z|+\max|w|\le B/4$, has coefficient sum zero,
  over every field. On an image of size $\Omega(n)$ the tests
  through $B/8$ also have size at most $n^{o(1)}$ by [(AA3)](thm-universal-records.md).
* Appending routes to $z$ gives
  [Theorem LII](thm-forward-erasure.md#global-forward-erasure).
  Prescribe any $E\subseteq X$ satisfying [(AC1)](thm-forward-erasure.md). There is still
  an inconsistent certificate over every field on the original
  $X$ using exclusively tests disjoint from $E$. Send each of
  those inputs to $p$ at its own cut ending in $v$. Every test
  meeting their final positions is a singleton there and drops
  out of any relation on distinct sets. Pull back the remaining
  relation. Thus for **each** row the tests on which it fails
  need more than the allowed number of points to hit them all.
  With $|v|=O(n)$ and $B=\Omega(n^2)$ both lower bounds are
  linear. Rounding outside $o(n)$ exceptional inputs now suffices
  whenever the other positive weights approach a fixed finite
  list of positive values.
