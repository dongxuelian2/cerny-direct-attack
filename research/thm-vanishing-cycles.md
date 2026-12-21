---
id: T-VANISHING-CYCLES
status: proved
statement: "Under positive cubic delay in a strongly connected sequence with a bounded-length word of fixed cycle count, at least two cycle densities of the (N1) row vanish on every convergent subsequence. The union of vanishing-density cycles cannot have bounded total mass."
requires: [T-MOVING-LEVELS, L-BOUNDED-REMAINDER]
---

# Positive cubic delay requires two vanishing densities

[Route](main-cancellation.md) · Uses [T-MOVING-LEVELS](thm-moving-levels.md), [L-BOUNDED-REMAINDER](lem-bounded-remainder.md)

<a id="global-two-vanishing"></a>

**Theorem XXVII.** Suppose a strongly connected sequence has
$\operatorname{rt}\ge\delta n^3$ with fixed $\delta>0$ and a word
of bounded length with a fixed number of cycles. Use the row of
[Theorem XXVI](thm-moving-levels.md) for those cycles. On every subsequence on which the
densities converge, **at least two cycle densities tend to zero**.
The other cycle lengths may be arbitrary. More generally, the
following two conditions cannot hold together for the row in
[(N1)](thm-moving-levels.md), with $D=O(n)$, for the averaging by powers of that word.

* The cycles split into $H$ with densities bounded below and
  $L$ with densities tending to zero.
* The total mass $y(L)$ is bounded.

Here $H,L$ denote unions of cycles. A union may be empty.
The second conclusion is useful also with several exceptional
cycles.

## One vanishing density has bounded total mass

*Proof.* Choose one target $U_F$ in [(N1)](thm-moving-levels.md), and denote it by $U$.
It is nonempty and proper since $|C|=\Omega(n)$ and
$0<|C\cap U|\le K$. The densities are bounded by routing any
input to $U$ in fewer than $n$ letters. Each test
$w^{-1}U$ through a given short budget $o(n^2)$ has at most
$K'$ hits on $H$ for a fixed $K'$.

Suppose first that $L$ consists of one cycle with density
$\beta\to0$. Apply the count-difference argument of [(L4)](lem-light-reading.md) to
these cycles and $U$ through length $n$. For clarity, let $A$
be the matrix of differences on $H$ and $B$ the one remaining
row of differences. The span of the full differences contains
the size vector of all cycles. If $B$ belongs to the row span
of $A$, a basis of the $A$ columns lifts to a basis of the full
differences. The size vector is then a combination of these
columns with coefficients $O(n)$ by bounded integral minors
of $A$. Its pairing with the density row would be $O(1)$
by [(N1)](thm-moving-levels.md), a contradiction to total mass $n$. Thus there is an
integral combination of bounded coefficient norm killing $A$
and giving a nonzero integer on $B$, by the same minors.
Pairing again gives $\beta=O(1/n)$, hence $y(L)=O(1)$.

## Concentrating the remaining mass

Apply the following general observation with $x=y$, $U=p^{-1}F$
and $z$ the part of $y$ on $L$. The finite set of positive
limiting heavy densities supplies the other part of the row.
It excludes bounded $y(L)$, proving both assertions. $\square$
