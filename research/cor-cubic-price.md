---
id: R-CUBIC-PRICE
status: proved
statement: "On an extracted strongly connected synchronizing sequence with rt/n³→τ>0 let A,α be the cubic rank profile and its right limit at zero. For any fixed P>sup_{t>0}(α−A(t))/t, every minimizer u of rank(u)+P|u|/n² has |u|=o(n³) and rank(u)/n→α. At each n every w misses at most P|w|/n² fibres of u and loses at most P|w|/n² points on Qu. In particular I(⌊cn²⌋)≥(α−o(1))n for every 0<c<1/P."
requires: [T-CUBIC-SLOPE, L-FIBRE-CAPACITY]
---

# A fixed price at the minimum subcubic density

[Route](main-inverse.md) · Uses [T-CUBIC-SLOPE](thm-cubic-slope.md) and [L-FIBRE-CAPACITY](lem-fibre-capacity.md)

The [packing argument](thm-packing.md) gives a positive
density at fixed price. The [finite slope](thm-cubic-slope.md)
allows us to attain the full density $\alpha$ with a fixed
price. This makes the entire partition available without
any exceptional cells.

*Proof.* The stated supremum is finite. Compare the minimum
divided by $n$ with a subcubic word attaining $\alpha$,
obtaining the upper bound $\alpha+o(1)$. The lengths divided
by $n^3$ are bounded. If they tend to a positive $t$ along
a subsequence, the lower limit of the rank density is at
least $A(t)$ by comparison with continuity times decreasing
to $t$ from above. The lower limit of the normalized price
is then at least $A(t)+Pt>\alpha$, a contradiction.
Consequently $|u|=o(n^3)$ and the rank density tends to
$\alpha$ by its defining minimum.

For $Z=Qu$ and the partition $\mathcal P_u$ into nonempty
fibres, comparison with $wu$ and $uw$ gives
$$
 \#\{F\in\mathcal P_u:Qw\cap F=\varnothing\}
       = |Z|-|Qwu|\le P|w|/n^2,\qquad
   |Z|-|Zw|\le P|w|/n^2.                                        \tag{4}
$$
For $|w|<n^2/P$ both integers vanish. The second inequality
gives the assertion for the [independence number](lem-fibre-capacity.md).
$\square$

## Counting on every short image

Let $X=Qa$ and take a horizon $h$ with $|a|+h<n^2/P$.
All $|Z|$ fibres of $u$ meet $X$, and at least $2|Z|-|X|$
meet it in singletons. If $X\cap F=\{q\}$ for one such
fibre, then $q\in Qwa$ for every $|w|\le h$, by applying
(4) to $wa$. This conclusion requires no upper bound on the
length of $u$ in terms of $h$.

If $|a|=o(n^2)$ and $|X|/n\to\alpha$, then for every
$c<1/P$ with $c>0$ the [integer and fractional capacities](lem-fibre-capacity.md)
at $\lfloor cn^2\rfloor$ both have density tending to
$\alpha$, by (4) and the upper bound $r(\lfloor cn^2\rfloor)$.
Moreover $Za$ is an independent subset of $X$ through that
horizon, missing $o(n)$ points. Both conclusions use the same price, independently of the
choice of $a$.

See [the capacity gap](thm-capacity-gap.md) for a version
using a single unavoidable set, and [linear and subquadratic
ranks](cor-separated-densities.md) for the implications of
the simultaneous comparisons in (4).
