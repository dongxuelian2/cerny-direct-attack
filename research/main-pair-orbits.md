# Separated pair orbits and individual selection

[All topics](../main.md)

## Target

Can positive cubic delay coexist with the separated pair orbits forced by a protected output? For $p\in Qv$ assume $pw\notin(Qv\setminus\{p\})w$ through $B$ (AG1). Put $\ell=2n+|v|$.

## Current Result

For up to three outputs, [separating signatures](lem-separate-signature.md) and [limiting the possible single hits](thm-singleton-partners.md) give a [residue bound](thm-three-residues.md) of order $h\log^2(2h)\ell$ for $h$ exceptions and error $o(1/\log(2h))$. With only a compulsory hit and protection of all three outputs, [half-integral covers](thm-two-remaining-outputs.md) give a cost of order $h^{5/3}(2n+|t|)$.

When $|Ft\setminus\{qt\}|\le1$, [two prefixes](thm-one-remaining-output.md) take one input to $q$ while $h$ separated companions miss $F$ in $O((1+h)\ell)$ letters with $|t|$ added to the separation budget. [A weighted version](thm-weighted-one-output.md) permits arbitrarily many small charges. For calibrated rows [residue selection](thm-residue-selection.md) can use a shorter protection interval than the test interval. For $j$ bounded outputs [Theorem LXXIII](thm-prescribed-coordinate.md) gives the general quadratic budget.

## Proof Routes

- **Three outputs.** [Switch across an interval](lem-switch-interval.md) → [one separated signature](lem-separate-signature.md) → [three residues](thm-three-residues.md), using [a second branch for each possible single hit](thm-singleton-partners.md). For ordinary hitting, [align two sets](lem-align-tests.md) and [round a half-integral cover](lem-half-cover-cost.md). See the [finite checks](calc-half-cover.md).
- **Common input.** [Polynomial-scale protection](thm-polynomial-relation.md) supplies (AG1). [Pair orbits](thm-pair-fans.md) grow one independent neighbourhood.
- **One remaining output.** [Prefix switching](thm-one-remaining-output.md) → [linear cost for two outputs](cor-linear-two-outputs.md) → [exclusion without initial protection](thm-two-output-exclusion.md). The [weighted law](thm-weighted-one-output.md) also gives a [lattice bound for signed rows](thm-lattice-error.md).
- **Different time budgets.** [Compulsory sums force mergers](lem-residue-mergers.md) → [a narrow interval of residues](thm-residue-selection.md) → [the improved exponent](thm-residue-windows.md). See the [finite controls](calc-capacity-selection.md).
- **Arbitrary output count.** [Minimal transversals](lem-transversal-union.md) → [selection](thm-select-one.md) → [growing forbidden sets](cor-prescribed-point.md). Alternatively [average with a prescribed coordinate](thm-prescribed-coordinate.md) → [quadratic cost](cor-quadratic-exceptions.md).

## Obstructions

With two available companion outputs a hit from the alternate prefix can coexist with the hit at the protected position. Existing bounds permit an early interval with three unavoidable outputs.

## Next Steps

The [two-fibre test](../drafts/pr-persistent-images.md#20-testing-two-fibres-through-one-protected-point)
in the new draft needs only one protected point for the
$O(h^{5/3}\ell)$ selection bound. Each of the two possible
parts can be sent to that point with a different word.
The two inverse tests are added with multiplicity.

For [three outputs with a common reading](../drafts/pr-persistent-images.md#22-three-outputs-with-an-arbitrary-common-reading)
the draft gives $O(h\log(2h)\ell)$ at error
$o(1/\log(2h))$ and $O_\zeta(h^{1+\zeta}\ell)$ for
any fixed $\zeta>0$ at error $o(1)$. It suffices that
no four target points stay mutually separate through
the reserved terminal budget.
At [four outputs](../drafts/pr-persistent-images.md#23-keeping-two-of-the-three-other-parts)
the factor becomes $O_\zeta(h^{5/3+\zeta})$ for error
$o(1)$. Use two of the three other parts after forcing
two companion hits.

For a forbidden set of bounded pairwise merger time and
a prescribed output outside it, a [draft extension](../drafts/pr-persistent-images.md#10-disjoint-inverse-sets-on-a-single-word)
of the two-prefix argument drops the separation assumption
on all inputs. It gives $h$ disjoint inverse sets at successive
cuts with cost at most $h^2(2n+|v|)$.

With a moving root and separate suffixes,
[disjoint inverse sets](../drafts/pr-persistent-images.md#11-linear-cost-for-disjoint-sets)
cost $(2h-1)(2n+|v|)$. For a protected required point,
[independent predecessors](../drafts/pr-persistent-images.md#12-independent-predecessors-of-a-prescribed-pair)
give polynomially many incoming partners under cubic delay.
The forward and backward lists may differ.

See [the first remaining rank profile](note-orbit-gap.md). At four outputs a pair of other signatures can supply a prescribed sum. Control those pairs while retaining the common first image and a bound on the total word length.
