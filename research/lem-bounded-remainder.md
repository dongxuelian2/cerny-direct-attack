---
id: L-BOUNDED-REMAINDER
status: proved
statement: "On a strongly connected synchronizing sequence, let ∅≠U⊊Q, |Up|≤K for |p|=O(n), K fixed, and x≥0 have xw(U)=c+o(1), c>0 fixed, uniformly for subquadratic words. Then x cannot split into a bounded-mass nonnegative remainder and a nonnegative row with positive entries uniformly o(1) from a fixed finite positive set."
requires: [L-INCIDENCE, L-LIGHT-READING]
---

# Bounded residual mass and finite positive levels

[Route](main-cancellation.md) · Uses [L-INCIDENCE](lem-incidence.md), [L-LIGHT-READING](lem-light-reading.md)

<a id="global-bounded-remainder"></a>
**Lemma XXVIII.** On a strongly connected synchronizing sequence
let $\varnothing\ne U\subsetneq Q$, and suppose a word $p$ of
length $O(n)$ has $|Up|\le K$ for a fixed $K$. Suppose for some
nonnegative row $x$ and fixed $c>0$ that
$$
                        xw(U)=c+o(1)                                \tag{N6}
$$
uniformly through every specified budget $o(n^2)$. Then $x$
admits no decomposition $a+z$ into nonnegative rows with
$|z|=O(1)$ and all positive entries of $a$ within uniform
$o(1)$ of a fixed finite set of strictly positive numbers.

*Proof.* Suppose such a decomposition exists. Choose $v$ maximizing
$$
                       \|zv\|_2^2-|v|/n^{3/2}
$$
over words. The mass bound implies $|v|=O(n^{3/2})$. Write
$Z=zv$. For every $|w|\le n$,
$$
          0\le\|Zwp\|_2^2-\|Z\|_2^2
                \le (n+|p|)/n^{3/2}=o(1).                           \tag{N7}
$$
The increase is a sum of twice the products of distinct entries
in the same fibre of $wp$. In a fibre of total mass $s$ with
largest entry $t$ the increase is at least $s(s-t)$.
Consequently, on $w^{-1}U$ one can retain at most $K$ entries
of $Z$ and lose $o(1)$ mass uniformly, taking a largest entry
of the intersection with each fibre. This uses the same
product estimate on those intersections. Any specified entry
bounded below by a positive constant there is retained for
large $n$.

Each such sum of at most $K$ entries is within $o(1)$ of a
fixed finite set, by (N6) applied to $vw$ and the bounded
number of positive entries of $a$ counted by that test.
Sort $Z$ in decreasing order and pass to coordinatewise
limits. The uniform tail bound is $O(1/j)$ at position $j$.
Each positive limiting entry occurs in an exact sum of at most
$K$ limiting entries from the list with a target in that
fixed finite set. Indeed route its current point into $U$
within $n-1$ letters and pass to a subsequence of the other
retained indices, each fixed or tending to infinity. As in
[Lemma XXIV](lem-light-reading.md) only finitely many positive entries can occur in
such sums, by induction on $K$ using nonnegativity.

Replace these finitely many entries of $Z$ by their limits
and all others by zero. On every test through length $n$ this
costs $o(1)$ by (N7) and the uniform tail bound. Replace the
positive entries of $a$ by their nearest permitted values
before pushing them through $v$. The sum of the two new rows
has test values in a fixed finite set and all are within $o(1)$
of $c$. They must equal $c$ exactly, contradicting the
[incidence lemma](lem-incidence.md). $\square$
