---
id: L-MINIMIZING-COMPOSITION
status: proved
statement: "For minimizing words u,v in the least-size obstruction and any subcubic t, utv is minimizing, Qutv differs from Qv on o(n) states and ker(utv) agrees with ker(u) on the covered set C after o(n) deletions."
requires: [L-MINIMAL-PACKING]
---

# Composition on the minimizing images

[Route](main-inverse.md) · Uses [L-MINIMAL-PACKING](lem-minimal-packing.md)

The [return-monoid argument](cor-balanced-cuts.md#direct-attack-rv26-vertical-radical--return-monoid-bridge)
uses an exact group on a minimal image. Here a related description is
available on the original time scale, with a quantified type of error.

Let $u,v$ be minimizing, and $t$ any subcubic word. Then $utv$ is
minimizing. Its image agrees with $Qv$ except on $o(n)$ points.
Its kernel on $C$ agrees with that of $u$ after deleting $o(n)$
inputs. Indeed $tv$ identifies at most $o(n)$ excess points of $Qu$,
so one can discard $o(n)$ points of $Qu$ and obtain an injection.
Their inverse image under $u$ in $C$ has size $o(n)$ by the second
property of $C$. This last step is sensitive to large fibres outside
the covered set.

For an explicit multiplication rule fix $A=Qa$. For each minimizing
$u$ choose a bijection $\iota_u$ between subsets of $A$ and $Qu$
missing $o(n)$ points on each side. For a transition between two
such images write
$$
  P_{u,t,v}=\iota_u\, (tv)|_{Qu}\,\iota_v^{-1}
$$
where restrictions and inverses are partial maps acting from the right.
Discard $o(n)$ arguments so that this is injective and complete it
arbitrarily to a permutation of $A$. For a fixed finite chain the
product of these permutations agrees, on all but $o(n)$ arguments,
with the original chain in the endpoint coordinates. Indeed each
permutation pulls the exceptional set at the next step back to a set
of the same size, so a union bound suffices. This controls fixed
products. It gives neither a word realizing each completed permutation
nor a bound for a growing number of factors.
