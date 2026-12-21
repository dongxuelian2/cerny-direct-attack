---
id: C-CAPACITY-SELECTION
status: computer-assisted
statement: "The finite local identities for thinning on three points, absorption on two to five points, labelled switches and mergers with up to four labels modulo four, signed rounding on the specified grid, weighted potential and reference images pass the exhaustive finite controls in check_capacity_selection.py."
requires: []
---

# Finite checks of the local selection steps

[Route](main-selectors.md) · [Source](../scripts/direct_attack/check_capacity_selection.py)

From the repository root with assertions enabled, run

```sh
python3 run.py script scripts/direct_attack/check_capacity_selection.py
```

The expected result is

```text
660222 15174 7020 conditional tests, strict union bounds, positive residual cases
28820 6710 absorption maps, nonempty third layers
804852 48540 labelled switches, uses of the second branch
471324 merger inequalities
16420 signed threshold roundings
2800 weighted potential comparisons
4041 reference image comparisons
```

All calculations use integers or exact fractions.

* [Thinning](thm-simultaneous-thinning.md) uses every map $a$
  on three points and every unordered pair of maps with
  repetition as an equiprobable suffix law. At each of four
  steps the program keeps the exact distribution of composite
  maps. It tests every nonempty subset of $Qa$ and every
  nonempty block inside it. It then groups tests by the largest
  conditional expected count encountered so far, checking the
  union bound for thresholds $k=1,\ldots,|Qa|$ and mean
  cutoffs $i/2$ with $1\le i<2k$. Only nonempty lists of
  blocks count in the last two totals. Some strict bounds
  still allow positive probability of a surviving block.
* [Absorption](lem-triple-necessity.md) uses $2\le n\le5$,
  all disjoint nonempty $P,E$ and all $g$ taking both into $P$.
  It checks disjointness of the third layer and containment
  after two steps, including empty third layers.
* [Switching](lem-residue-mergers.md) uses $1\le h\le4$,
  all labels in $\mathbb Z/4$ and nonempty subsets of the
  nonzero labels. Fix the common first output at zero and
  number the first branch's companion outputs $1,\ldots,h$
  with protected point one. The other branch ranges over
  injections into $1,\ldots,h+1$. Keep precisely the choices
  where the protected point carries a selected label on the
  first branch and none on the second. The hit set is either
  the protected singleton or any subset of the other points.
  The separate merger check uses every map on the $h$ labels,
  including constant maps, with the same label and subset ranges.
* [Threshold rounding](thm-residue-selection.md) uses unordered
  pairs with repetition of signed numerators from $-192$ to
  $192$ over $128$ and thresholds $16/128$ through $25/128$.
  Test sums within $1/128$ of an integer when both distances
  avoid the closed interval of radius $1/128$ at the threshold.
* The [weighted potential](thm-weighted-one-output.md) uses all
  ordered lists of length one through four from $0,1/4,\ldots,6/4$
  merged to one point. The [reference comparison](thm-linear-discrepancy.md)
  uses every nonempty image subset and every map at sizes two
  through four.

These checks test local algebra and the order of composition.
They do not certify optimization over infinite sequences,
existence of the protected point, or any asymptotic bound.
