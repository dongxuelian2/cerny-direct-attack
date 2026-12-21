# Inverse incidence, selectors and fast communication

[All topics](../main.md) · [Node index](index-incidence.md)

## Target

Can a family of inverse sets force all fast-pair density to appear at a single time, or give subcubic reset directly? Use [the three rank scales](def-reset-scales.md) and the [incidence equations](lem-incidence.md).

## Current Result

In a strongly connected synchronizing sequence, suppose the distinct inverse sets of a proper nonempty target through $\tau n^2$ are nonempty and form an antichain, with a selector $v$ of length $O(n)$ meeting the target in one output. Then [Theorem IV](thm-single-jump.md) gives $f(t)\in\{0,m\}$ at positive regular times and $\limsup\operatorname{rt}/n^3\le mc^2/2\le2/27$. [Persistent fibre mass](thm-persistent-mass.md) is an alternative hypothesis. Neither conclusion forces the jump time $\kappa$ to vanish.

## Proof Routes

1. [Proposition I](prop-inverse-mass.md) gives almost $\alpha n$ small targets with a common mass estimate and antichain. A short selector is an additional requirement.
2. [Eliminate intersecting tests](prop-column-elimination.md) → [survival after deletions](prop-fibre-separators.md) → [single jump](thm-single-jump.md).
3. Under the single-jump hypotheses, [short communication](lem-short-communication.md) → [almost all ordered pairs](thm-pair-communication.md) → [all fixed powers](thm-fixed-powers.md). An independent approach uses [the priced image](prop-priced-incidence.md) and [adding a point](prop-add-passing-point.md).

## Obstructions

A [shortest merger](note-external-pairs.md) may spend almost all its time outside the large communicating set. [Several surviving representatives](note-multiple-hits.md) prevent direct use of a linear selector. The higher rank needed for many hits is quantified in [Rank densities, integer ratios and selector lengths](main-rank-ratios.md).

## Next Steps

On one shortest merger, bound the number of pairs far from the communicating set with substantial merge time left. Alternatively seek a [small separator](note-incidence-separator.md) using actual prefix restrictions, or study [common tests across images](main-joint.md).
