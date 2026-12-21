# Local entrance flags and alphabet tests

[All topics](../main.md) · [Node index](index-binary-flags.md)

## Target

Understand which local preimage flags at $(13,9,1)$ could realize equality twelve. Keep the binary, bounded-alphabet and unrestricted statements separate.

## Current Result

[The all-entrance audit](thm-eleven-audit.md) settles the extremum at eleven over arbitrary finite alphabets. The local calculations here retain reusable constraints and controls. For example, [C-INVERSE-UNION](calc-inverse-union.md) excludes 24 specified inverse-union geometries and [C-B3-LAST](calc-b3-last.md) closes the mixed B3 case.

## Proof Routes

- **B0 and C14.** [Initial constraint](calc-b0-c14.md) → [fourth direction](calc-c14-fourth.md). Select [D125](calc-c14-d125.md), [D12 or D24](calc-c14-d12-d24.md), [D15 or D25](calc-c14-d15-d25.md) or [D5](calc-c14-d5.md). The E26 and E6 branches begin at [C-E26-SEVENTH](calc-e26-seventh.md) and [C-E6](calc-e6.md) respectively.
- **Disjoint or mixed.** [Disjoint fourth direction](lem-disjoint-fourth.md) fixes the shape of the images through depth eight. [Mixed fourth](calc-mixed-four.md) and [mixed third](calc-mixed-three.md) use separate tests. Compare [D5](lem-d5-fourth.md) and [sixth-layer intersections](calc-d5-sixth.md).
- **Overlap.** [One-point overlap](lem-overlap-one.md), [covered second entrance](lem-covered-second.md) and [three-way overlap](lem-overlap-three.md) feed the corresponding tests. [C3 types](lem-c3-types.md), [C4](calc-c4-d125.md) and [C7](lem-c7-symbolic.md) use local labels. [L-ORDINARY-LABELS](lem-ordinary-labels.md) restores ordinary labels.

## Obstructions

The provisional audit [N-INVERSE-PENDING](note-inverse-pending.md) is superseded within its scope by [C-INVERSE-UNION](calc-inverse-union.md). In [N-TERNARY-SEARCH](note-ternary-search.md) the D25/E6 search samples triples from 936,000 labelled rows. Missing a witness in that sample proves nothing about untested triples.

## Next Steps

For a new parameter, retain the exact row identities used by [C-C7-ROWS](calc-c7-rows.md) and the forced column incidences in [C-D5-SIXTH](calc-d5-sixth.md). Check the new alphabet quantifier before reusing a local obstruction. Return to [The eleven-step boundary and protected entrances](main-entrances.md) for the complete proof.
